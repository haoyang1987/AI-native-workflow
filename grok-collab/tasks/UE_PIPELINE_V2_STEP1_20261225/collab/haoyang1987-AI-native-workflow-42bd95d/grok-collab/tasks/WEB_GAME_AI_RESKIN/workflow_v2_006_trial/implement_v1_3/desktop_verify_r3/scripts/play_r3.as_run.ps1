# 006 v1.3 desktop verify round 3 PLAY:
# Click the right-hand 9:16 canvas at physical (1919,1000), probe 2-3s, stop if no motion.
# If motion is visible, continue the full four-point sequence.
# Stops immediately if LogonUI appears or the verify Chrome window loses foreground.
# Does not steal focus back. Does not modify official zip or r1/r2 capture. Does not delete files.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$cap = Join-Path $base 'capture_r3'
$runLog = Join-Path $cap 'play.log'
$fgLog = Join-Path $cap 'fg_trace.log'
$clickX = 1919
$clickY = 1000
function L([string]$msg) {
  $line = '[{0}] {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff'), $msg
  Add-Content -LiteralPath $runLog -Value $line -Encoding UTF8
  Write-Output $line
}
function FL([string]$msg) {
  $line = '[{0}] {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff'), $msg
  Add-Content -LiteralPath $fgLog -Value $line -Encoding UTF8
}

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Text;
public class NativePlayR3 {
  [DllImport("user32.dll")] public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, UIntPtr dwExtraInfo);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr hWnd, StringBuilder text, int count);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint processId);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int X, int Y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint dwFlags, int dx, int dy, uint dwData, UIntPtr dwExtraInfo);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }
}
"@

function Get-LogonUICount {
  return @(Get-CimInstance Win32_Process -Filter "Name='LogonUI.exe'" -ErrorAction SilentlyContinue).Count
}

function Get-FgInfo {
  $h = [NativePlayR3]::GetForegroundWindow()
  $sb = New-Object System.Text.StringBuilder 512
  [void][NativePlayR3]::GetWindowText($h, $sb, 512)
  $procId = [uint32]0
  [void][NativePlayR3]::GetWindowThreadProcessId($h, [ref]$procId)
  $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
  $r = New-Object NativePlayR3+RECT
  [void][NativePlayR3]::GetWindowRect($h, [ref]$r)
  return [pscustomobject]@{
    Handle = $h
    Pid = $procId
    Name = $(if ($proc) { $proc.ProcessName } else { '' })
    Title = $sb.ToString()
    Left = $r.Left; Top = $r.Top; Right = $r.Right; Bottom = $r.Bottom
  }
}

function Test-IsVerifyChromePid([uint32]$procId) {
  $p = Get-CimInstance Win32_Process -Filter ("ProcessId=" + $procId) -ErrorAction SilentlyContinue
  if ($p -and $p.CommandLine -and $p.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r3*') { return $true }
  return $false
}

function Get-VerifyChromeHandle {
  $ids = @(Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r3*' } |
    ForEach-Object { $_.ProcessId })
  foreach ($id in $ids) {
    $proc = Get-Process -Id $id -ErrorAction SilentlyContinue
    if ($proc -and $proc.MainWindowHandle -ne [IntPtr]::Zero) { return $proc.MainWindowHandle }
  }
  return [IntPtr]::Zero
}

function Test-GameForeground {
  if ((Get-LogonUICount) -gt 0) { return $false }
  $fg = Get-FgInfo
  $ok = ($fg.Name -eq 'chrome' -and (Test-IsVerifyChromePid $fg.Pid))
  $midX = [int](($fg.Left + $fg.Right) / 2)
  if ($ok -and $midX -lt 0) { $ok = $false }
  $msg = 'fg name=' + $fg.Name + ' pid=' + $fg.Pid + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom + ' ok=' + $ok
  FL $msg
  return $ok
}

function Open-BitmapUnlocked([string]$path) {
  $bytes = [IO.File]::ReadAllBytes($path)
  $ms = New-Object System.IO.MemoryStream(,$bytes)
  $img = [System.Drawing.Image]::FromStream($ms, $false, $false)
  $bmp = New-Object System.Drawing.Bitmap $img
  $img.Dispose(); $ms.Dispose()
  return $bmp
}

function Save-PrimaryShot([string]$path) {
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
  $bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
  $sum = 0L
  $samples = 0
  $stepX = [Math]::Max(1, [int]($bmp.Width / 32))
  $stepY = [Math]::Max(1, [int]($bmp.Height / 18))
  for ($y = 0; $y -lt $bmp.Height; $y += $stepY) {
    for ($x = 0; $x -lt $bmp.Width; $x += $stepX) {
      $c = $bmp.GetPixel($x, $y)
      $sum += [int]$c.R + [int]$c.G + [int]$c.B
      $samples++
    }
  }
  $avg = 0
  if ($samples -gt 0) { $avg = [math]::Round($sum / ($samples * 3.0), 2) }
  $g.Dispose(); $bmp.Dispose()
  return $avg
}

function Save-AllScreens([string]$prefix) {
  $i = 0
  [System.Windows.Forms.Screen]::AllScreens | ForEach-Object {
    $b = $_.Bounds
    $name = ('{0}_{1}_x{2}_y{3}_{4}x{5}.png' -f $prefix, $i, $b.X, $b.Y, $b.Width, $b.Height)
    $path = Join-Path $cap $name
    $bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
    $bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
    $g.Dispose(); $bmp.Dispose()
    L ('saved=' + $path + ' primary=' + $_.Primary + ' device=' + $_.DeviceName)
    $i++
  }
}

function Save-TopCrop([string]$src, [string]$dst, [int]$h = 140) {
  $bmp = Open-BitmapUnlocked $src
  $w = $bmp.Width
  if ($h -gt $bmp.Height) { $h = $bmp.Height }
  $rect = New-Object System.Drawing.Rectangle 0, 0, $w, $h
  $crop = $bmp.Clone($rect, $bmp.PixelFormat)
  $crop.Save($dst, [System.Drawing.Imaging.ImageFormat]::Png)
  $crop.Dispose(); $bmp.Dispose()
}

function Save-ClickCrop([string]$src, [string]$dst, [int]$cx, [int]$cy, [int]$rad = 200) {
  $bmp = Open-BitmapUnlocked $src
  $x0 = [Math]::Max(0, $cx - $rad)
  $y0 = [Math]::Max(0, $cy - $rad)
  $x1 = [Math]::Min($bmp.Width - 1, $cx + $rad)
  $y1 = [Math]::Min($bmp.Height - 1, $cy + $rad)
  $rect = New-Object System.Drawing.Rectangle $x0, $y0, ($x1 - $x0 + 1), ($y1 - $y0 + 1)
  $crop = $bmp.Clone($rect, $bmp.PixelFormat)
  $crop.Save($dst, [System.Drawing.Imaging.ImageFormat]::Png)
  $crop.Dispose(); $bmp.Dispose()
}

function Get-ShotPixel([string]$path, [int]$x, [int]$y) {
  $bmp = Open-BitmapUnlocked $path
  $c = $bmp.GetPixel($x, $y)
  $bmp.Dispose()
  return $c
}

function Get-CanvasMotion([string]$pathA, [string]$pathB) {
  $a = Open-BitmapUnlocked $pathA
  $b = Open-BitmapUnlocked $pathB
  $x0 = 1369; $y0 = 130; $cw = 1102; $ch = 1310
  if (($x0 + $cw) -gt $a.Width) { $cw = $a.Width - $x0 }
  if (($y0 + $ch) -gt $a.Height) { $ch = $a.Height - $y0 }
  $sw = 110; $sh = 131
  $da = New-Object System.Drawing.Bitmap $sw, $sh
  $db = New-Object System.Drawing.Bitmap $sw, $sh
  $ga = [System.Drawing.Graphics]::FromImage($da)
  $gb = [System.Drawing.Graphics]::FromImage($db)
  $srcRect = New-Object System.Drawing.Rectangle $x0, $y0, $cw, $ch
  $dstRect = New-Object System.Drawing.Rectangle 0, 0, $sw, $sh
  $ga.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $gb.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $ga.DrawImage($a, $dstRect, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)
  $gb.DrawImage($b, $dstRect, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)
  $ga.Dispose(); $gb.Dispose()
  $a.Dispose(); $b.Dispose()
  $big = 0; $sum = 0; $maxd = 0; $n = $sw * $sh
  for ($y = 0; $y -lt $sh; $y++) {
    for ($x = 0; $x -lt $sw; $x++) {
      $c1 = $da.GetPixel($x, $y); $c2 = $db.GetPixel($x, $y)
      $dR = [Math]::Abs(([int]$c1.R) - ([int]$c2.R))
      $dG = [Math]::Abs(([int]$c1.G) - ([int]$c2.G))
      $dB = [Math]::Abs(([int]$c1.B) - ([int]$c2.B))
      $d = $dR
      if ($dG -gt $d) { $d = $dG }
      if ($dB -gt $d) { $d = $dB }
      if ($d -gt $maxd) { $maxd = $d }
      if ($d -gt 20) { $big++ }
      $sum += $d
    }
  }
  $da.Dispose(); $db.Dispose()
  $pct = [math]::Round((100.0 * $big / $n), 3)
  $mean = [math]::Round(($sum / $n), 3)
  return [pscustomobject]@{ maxd = $maxd; pct = $pct; mean = $mean; big = $big; n = $n }
}

function Key-Down([byte]$vk) { [NativePlayR3]::keybd_event($vk, 0, 0, [UIntPtr]::Zero) }
function Key-Up([byte]$vk) { [NativePlayR3]::keybd_event($vk, 0, 2, [UIntPtr]::Zero) }
function Release-AllKeys {
  foreach ($vk in [byte[]](0x57,0x41,0x53,0x44,0x20,0x26,0x25,0x27,0x28)) { try { Key-Up $vk } catch {} }
}

$script:abortReason = $null
function Hold-KeysSafe([byte[]]$vks, [int]$ms, [string]$shot) {
  if (-not (Test-GameForeground)) {
    $script:abortReason = 'lost_foreground_before_hold'
    L ('ABORT before hold: ' + $script:abortReason)
    return $false
  }
  foreach ($vk in $vks) { Key-Down $vk }
  $sw = [Diagnostics.Stopwatch]::StartNew()
  $shotDone = $false
  $ok = $true
  while ($sw.Elapsed.TotalMilliseconds -lt $ms) {
    if ((Get-LogonUICount) -gt 0) {
      Release-AllKeys
      $script:abortReason = 'LOCK'
      L 'ABORT: LogonUI appeared; keys released; not unlocking'
      $ok = $false
      break
    }
    if (-not (Test-GameForeground)) {
      Release-AllKeys
      $script:abortReason = 'lost_foreground'
      L 'ABORT: verify Chrome lost foreground; keys released; not stealing focus back'
      $ok = $false
      break
    }
    if ($shot -and -not $shotDone -and $sw.Elapsed.TotalMilliseconds -ge ([Math]::Max(200, [int]($ms / 2)))) {
      $avg = Save-PrimaryShot $shot
      L ('shot=' + $shot + ' avg=' + $avg)
      $shotDone = $true
    }
    Start-Sleep -Milliseconds 80
  }
  foreach ($vk in $vks) { try { Key-Up $vk } catch {} }
  if ($ok -and $shot -and -not $shotDone) {
    $avg = Save-PrimaryShot $shot
    L ('shot=' + $shot + ' avg=' + $avg)
  }
  Start-Sleep -Milliseconds 80
  return $ok
}

function Write-Fail([string]$code) {
  $code | Set-Content -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt') -Encoding UTF8
}

function Stop-Recorder {
  $stop = Join-Path $cap 'STOP_RECORD.txt'
  if (-not (Test-Path -LiteralPath $stop)) {
    'stop' | Set-Content -LiteralPath $stop -Encoding UTF8
  }
}

L '==== desktop_verify_r3 play phase ===='
L ('time=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
$logon = Get-LogonUICount
$fg = Get-FgInfo
L ('LogonUI_count=' + $logon)
L ('fg_pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)
FL ('play_start name=' + $fg.Name + ' pid=' + $fg.Pid + ' title=' + $fg.Title)

if ($logon -gt 0) {
  L 'STOP: lock screen at play start; not sending keys'
  $avg = Save-PrimaryShot (Join-Path $cap '02_locked_before_play.png')
  L ('shot_avg=' + $avg)
  Write-Fail 'LOCKED'
  exit 20
}

if (-not (Test-GameForeground)) {
  L 'STOP: verify Chrome is not the foreground window on the primary display; not sending keys, not stealing focus'
  $avg = Save-PrimaryShot (Join-Path $cap '02_not_foreground_before_play.png')
  L ('shot_avg=' + $avg)
  Save-AllScreens '02_not_fg_screens'
  Write-Fail 'NOT_FOREGROUND'
  exit 21
}

# Click the right-hand 9:16 canvas interior. Do NOT use primary-center 1280,720.
L ('click_target_physical=' + $clickX + ',' + $clickY + ' (canvas interior; not primary center)')
[NativePlayR3]::SetCursorPos($clickX, $clickY) | Out-Null
Start-Sleep -Milliseconds 40
[NativePlayR3]::mouse_event(0x0002, 0, 0, 0, [UIntPtr]::Zero)
Start-Sleep -Milliseconds 40
[NativePlayR3]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero)
L ('clicked_canvas=' + $clickX + ',' + $clickY)
Start-Sleep -Milliseconds 250

if ((Get-LogonUICount) -gt 0) {
  L 'STOP: lock screen after canvas click; not sending keys'
  Write-Fail 'LOCKED'
  exit 20
}
if (-not (Test-GameForeground)) {
  L 'STOP: lost foreground after canvas click; not sending keys, not stealing focus back'
  $avg = Save-PrimaryShot (Join-Path $cap '02_lost_fg_after_click.png')
  L ('shot_avg=' + $avg)
  Write-Fail 'LOST_FG_AFTER_CLICK'
  exit 21
}

$afterClick = Join-Path $cap '02a_after_click.png'
$avgClick = Save-PrimaryShot $afterClick
L ('shot_after_click_avg=' + $avgClick)
Save-TopCrop $afterClick (Join-Path $cap '02a_after_click_topbar.png') 140
Save-ClickCrop $afterClick (Join-Path $cap '02a_after_click_crop.png') $clickX $clickY 200

$pix = Get-ShotPixel $afterClick $clickX $clickY
L ('click_pixel=' + $clickX + ',' + $clickY + ' RGB=' + $pix.R + ',' + $pix.G + ',' + $pix.B)
$distBlack = [Math]::Max([Math]::Abs(([int]$pix.R) - 23), [Math]::Max([Math]::Abs(([int]$pix.G) - 26), [Math]::Abs(([int]$pix.B) - 27)))
$onCanvasX = ($clickX -ge 1369 -and $clickX -le 2470)
$onCanvasColor = ($distBlack -ge 30)
$onCanvas = ($onCanvasX -and $onCanvasColor)
L ('click_on_canvas_x=' + $onCanvasX + ' color_not_black_margin=' + $onCanvasColor + ' dist_from_margin=' + $distBlack + ' on_canvas=' + $onCanvas)

$fg = Get-FgInfo
L ('fg_after_click pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)
$titleOk = ([string]$fg.Title -match '裂巷救援|127\.0\.0\.1|18066|18067|18068|18069|18070')
L ('address_or_title_still_loopback_or_game=' + $titleOk + ' title=' + $fg.Title)

if (-not $onCanvas) {
  L 'STOP: click did not land on the 9:16 canvas; not sending keys'
  Write-Fail 'CLICK_NOT_ON_CANVAS'
  exit 22
}

$beforeKeys = Join-Path $cap '02_before_keys.png'
$avg2 = Save-PrimaryShot $beforeKeys
L ('shot02_avg=' + $avg2)

$rec = Join-Path $base 'record_frames_r3.ps1'
$recOut = Join-Path $cap 'record_frames-stdout.txt'
$recErr = Join-Path $cap 'record_frames-stderr.txt'
$frameDir = Join-Path $cap 'frames'
New-Item -ItemType Directory -Force -Path $frameDir | Out-Null
$recProc = Start-Process -FilePath 'powershell.exe' -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-File', $rec) -PassThru -WindowStyle Hidden -RedirectStandardOutput $recOut -RedirectStandardError $recErr
L ('gdi_recorder_pid=' + $recProc.Id)
Start-Sleep -Milliseconds 800

$aborted = $false
$probeMotion = $false
try {
  # Probe: short Space ~2.5s. If no walk/swing, stop immediately.
  L 'phase=probe_space_2_5s'
  if (-not (Hold-KeysSafe @([byte]0x20) 2500 (Join-Path $cap '02b_probe_mid.png'))) { $aborted = $true }
  $probeEnd = Join-Path $cap '02c_probe_end.png'
  if (-not $aborted) {
    $avgP = Save-PrimaryShot $probeEnd
    L ('shot_probe_end_avg=' + $avgP)
    Save-ClickCrop $probeEnd (Join-Path $cap '02c_probe_end_crop.png') $clickX $clickY 200
    $mot = Get-CanvasMotion $beforeKeys $probeEnd
    L ('probe_motion maxd=' + $mot.maxd + ' pct_gt20=' + $mot.pct + ' mean=' + $mot.mean + ' big=' + $mot.big + ' n=' + $mot.n)
    # Thresholds sit well above r2 idle noise (raw ~0.3% / mean 0.33; downscale even quieter).
    if (($mot.mean -ge 4) -or ($mot.pct -ge 8)) {
      $probeMotion = $true
      L 'probe_result=MOTION_DETECTED; continuing full four-point sequence'
    } else {
      $probeMotion = $false
      $script:abortReason = 'NO_RESPONSE_AFTER_PROBE'
      L 'probe_result=NO_MOTION; stopping now, not running the rest of the key sequence'
      $aborted = $true
    }
  }

  if ($probeMotion -and -not $aborted) {
    L 'phase=spawn_spin'
    if (-not (Hold-KeysSafe @([byte]0x20) 10000 (Join-Path $cap '03_spawn_spin.png'))) { $aborted = $true }
    if (-not $aborted) {
      $avg = Save-PrimaryShot (Join-Path $cap '03b_spawn_spin_end.png')
      L ('shot03b_avg=' + $avg)
    }
    if (-not $aborted) {
      L 'phase=walk_north_to_afront'
      if (-not (Hold-KeysSafe @([byte]0x57) 2300 (Join-Path $cap '04_walk_north.png'))) { $aborted = $true }
    }
    if (-not $aborted) {
      $avg = Save-PrimaryShot (Join-Path $cap '05_at_afront.png')
      L ('shot05_avg=' + $avg)
    }
    if (-not $aborted) {
      L 'phase=afront_swing_1'
      if (-not (Hold-KeysSafe @([byte]0x20) 8000 (Join-Path $cap '06_afront_swing.png'))) { $aborted = $true }
    }
    if (-not $aborted) {
      L 'phase=afront_swing_press'
      if (-not (Hold-KeysSafe @([byte]0x20, [byte]0x57) 4000 (Join-Path $cap '07_swing_press.png'))) { $aborted = $true }
    }
    if (-not $aborted) {
      L 'phase=afront_swing_2'
      if (-not (Hold-KeysSafe @([byte]0x20) 8000 (Join-Path $cap '08_after_hits.png'))) { $aborted = $true }
    }
    if (-not $aborted) {
      L 'phase=walk_into_room'
      if (-not (Hold-KeysSafe @([byte]0x57) 4000 (Join-Path $cap '09_walk_into_room.png'))) { $aborted = $true }
    }
    if (-not $aborted) {
      $avg = Save-PrimaryShot (Join-Path $cap '10_inside_room.png')
      L ('shot10_avg=' + $avg)
      L 'phase=inside_look'
      if (-not (Hold-KeysSafe @([byte]0x44) 800 (Join-Path $cap '10b_inside_look.png'))) { $aborted = $true }
    }
    if (-not $aborted) {
      $avg = Save-PrimaryShot (Join-Path $cap '11_final.png')
      L ('shot11_avg=' + $avg)
    }
  }
} finally {
  Release-AllKeys
  Stop-Recorder
}

if ($aborted) {
  L ('aborted=' + $script:abortReason)
  $avgA = Save-PrimaryShot (Join-Path $cap '99_aborted.png')
  L ('shot_abort_avg=' + $avgA)
  Save-AllScreens '99_aborted_screens'
} else {
  L 'play_sequence_completed_without_focus_loss'
  Save-AllScreens '11_final_screens'
}

L 'waiting for GDI frame recorder to finish'
if ($recProc) {
  $recProc.WaitForExit(20000) | Out-Null
  if (-not $recProc.HasExited) { L 'WARN: recorder still running at 20s after stop file; leaving process' }
  else { L ('recorder_exit=' + $recProc.ExitCode) }
  $n = @(Get-ChildItem -LiteralPath $frameDir -Filter 'frame_*.jpg' -ErrorAction SilentlyContinue).Count
  L ('frame_count=' + $n)
}

L ('LogonUI_end=' + (Get-LogonUICount))
$fg = Get-FgInfo
L ('fg_end pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)
L ('probe_motion=' + $probeMotion)

# Close only Chrome processes started with this r3 verify profile. Do not touch other Chrome windows.
try {
  $mine = @(Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r3*' })
  L ('verify_chrome_procs=' + $mine.Count)
  foreach ($p in $mine) {
    try { Stop-Process -Id $p.ProcessId -ErrorAction SilentlyContinue; L ('stopped_verify_chrome_pid=' + $p.ProcessId) } catch {}
  }
} catch { L ('chrome_stop_error=' + $_.Exception.Message) }
Start-Sleep -Milliseconds 400

# Stop only the r3 temp server.
try {
  $svcs = @(Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*serve_tmp_r3.ps1*' })
  L ('serve_procs=' + $svcs.Count)
  foreach ($p in $svcs) {
    try { Stop-Process -Id $p.ProcessId -ErrorAction SilentlyContinue; L ('stopped_server_pid=' + $p.ProcessId) } catch {}
  }
} catch { L ('server_stop_error=' + $_.Exception.Message) }

$hashFile = Join-Path $cap 'capture_sha256.txt'
Get-ChildItem -LiteralPath $cap -File | ForEach-Object {
  $h = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
  $row = '{0}  {1}  {2}' -f $h, $_.Length, $_.Name
  Add-Content -LiteralPath $hashFile -Value $row -Encoding UTF8
  L $row
}
if ($aborted) { Write-Fail ('ABORTED:' + $script:abortReason) } else { Write-Fail 'RAN' }
L '==== desktop_verify_r3 play phase end ===='
