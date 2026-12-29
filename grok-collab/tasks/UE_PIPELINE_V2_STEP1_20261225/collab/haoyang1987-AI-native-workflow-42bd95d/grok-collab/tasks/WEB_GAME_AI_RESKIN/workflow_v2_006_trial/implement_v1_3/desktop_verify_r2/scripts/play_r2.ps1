# 006 v1.3 desktop verify round 2 PLAY: record primary GDI frames and send WASD/Space.
# Stops immediately if LogonUI appears or the verify Chrome window loses foreground.
# Does not steal focus back. Does not modify official zip or first-round capture. Does not delete files.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$cap = Join-Path $base 'capture_r2'
$runLog = Join-Path $cap 'play.log'
$fgLog = Join-Path $cap 'fg_trace.log'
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
public class NativePlayR2 {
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
  $h = [NativePlayR2]::GetForegroundWindow()
  $sb = New-Object System.Text.StringBuilder 512
  [void][NativePlayR2]::GetWindowText($h, $sb, 512)
  $procId = [uint32]0
  [void][NativePlayR2]::GetWindowThreadProcessId($h, [ref]$procId)
  $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
  $r = New-Object NativePlayR2+RECT
  [void][NativePlayR2]::GetWindowRect($h, [ref]$r)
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
  if ($p -and $p.CommandLine -and $p.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r2*') { return $true }
  return $false
}

function Get-VerifyChromeHandle {
  $ids = @(Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r2*' } |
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

function Key-Down([byte]$vk) { [NativePlayR2]::keybd_event($vk, 0, 0, [UIntPtr]::Zero) }
function Key-Up([byte]$vk) { [NativePlayR2]::keybd_event($vk, 0, 2, [UIntPtr]::Zero) }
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

L '==== desktop_verify_r2 play phase ===='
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

# One canvas click only while our game window is already in the foreground.
$pb = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
$x = $pb.X + [int]($pb.Width / 2)
$y = $pb.Y + [int]($pb.Height / 2)
[NativePlayR2]::SetCursorPos($x, $y) | Out-Null
[NativePlayR2]::mouse_event(0x0002, 0, 0, 0, [UIntPtr]::Zero)
Start-Sleep -Milliseconds 40
[NativePlayR2]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero)
L ('clicked_canvas_while_already_fg=' + $x + ',' + $y)
Start-Sleep -Milliseconds 200
if (-not (Test-GameForeground)) {
  L 'STOP: lost foreground after canvas click; not sending keys'
  Write-Fail 'LOST_FG_AFTER_CLICK'
  exit 21
}

$avg2 = Save-PrimaryShot (Join-Path $cap '02_before_keys.png')
L ('shot02_avg=' + $avg2)

$rec = Join-Path $base 'record_frames_r2.ps1'
$recOut = Join-Path $cap 'record_frames-stdout.txt'
$recErr = Join-Path $cap 'record_frames-stderr.txt'
$frameDir = Join-Path $cap 'frames'
New-Item -ItemType Directory -Force -Path $frameDir | Out-Null
$recProc = Start-Process -FilePath 'powershell.exe' -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-File', $rec) -PassThru -WindowStyle Hidden -RedirectStandardOutput $recOut -RedirectStandardError $recErr
L ('gdi_recorder_pid=' + $recProc.Id)
Start-Sleep -Milliseconds 800

$aborted = $false
try {
  # 1) Spawn: hold Space long enough to see a full body+chain turn.
  L 'phase=spawn_spin'
  if (-not (Hold-KeysSafe @([byte]0x20) 10000 (Join-Path $cap '03_spawn_spin.png'))) { $aborted = $true }
  if (-not $aborted) {
    $avg = Save-PrimaryShot (Join-Path $cap '03b_spawn_spin_end.png')
    L ('shot03b_avg=' + $avg)
  }

  # 2) Walk north (W) to the south side of the paifang / A-front.
  if (-not $aborted) {
    L 'phase=walk_north_to_afront'
    if (-not (Hold-KeysSafe @([byte]0x57) 2300 (Join-Path $cap '04_walk_north.png'))) { $aborted = $true }
  }
  if (-not $aborted) {
    $avg = Save-PrimaryShot (Join-Path $cap '05_at_afront.png')
    L ('shot05_avg=' + $avg)
  }

  # 3) Strong swing at A-front (need two hard hits). Keep holding Space.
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

  # 4) Walk through the same breach into room A.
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
} finally {
  Release-AllKeys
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
  $recProc.WaitForExit(120000) | Out-Null
  if (-not $recProc.HasExited) { L 'WARN: recorder still running at 120s; leaving process' }
  else { L ('recorder_exit=' + $recProc.ExitCode) }
  $n = @(Get-ChildItem -LiteralPath $frameDir -Filter 'frame_*.jpg' -ErrorAction SilentlyContinue).Count
  L ('frame_count=' + $n)
}

L ('LogonUI_end=' + (Get-LogonUICount))
$fg = Get-FgInfo
L ('fg_end pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)

# Close only Chrome processes started with this r2 verify profile. Do not touch other Chrome windows.
try {
  $mine = @(Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r2*' })
  L ('verify_chrome_procs=' + $mine.Count)
  foreach ($p in $mine) {
    try { Stop-Process -Id $p.ProcessId -ErrorAction SilentlyContinue; L ('stopped_verify_chrome_pid=' + $p.ProcessId) } catch {}
  }
} catch { L ('chrome_stop_error=' + $_.Exception.Message) }
Start-Sleep -Milliseconds 400

# Stop only the r2 temp server (the hidden powershell running serve_tmp_r2.ps1).
try {
  $svcs = @(Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*serve_tmp_r2.ps1*' })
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
L '==== desktop_verify_r2 play phase end ===='
