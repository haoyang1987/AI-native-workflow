# 006 v1.3 desktop verify round 4 PLAY:
# Click canvas at physical (1919,1000), brief focus switch to a secondary window and back,
# then pointer walk/swing probes. If no motion after those probes, stop immediately.
# If motion is visible, continue the full four-point pointer sequence.
# Stops immediately if LogonUI appears or the verify Chrome window loses foreground
# (except during the intentional brief focus switch).
# Does not steal focus back after an unexpected loss. Does not modify official zip or r1/r2/r3 capture.
# Does not delete files.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$cap = Join-Path $base 'capture_r4'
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
public class NativePlayR4 {
  [DllImport("user32.dll")] public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, UIntPtr dwExtraInfo);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr hWnd, StringBuilder text, int count);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint processId);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int X, int Y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint dwFlags, int dx, int dy, uint dwData, UIntPtr dwExtraInfo);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }
}
"@

function Get-LogonUICount {
  return @(Get-CimInstance Win32_Process -Filter "Name='LogonUI.exe'" -ErrorAction SilentlyContinue).Count
}

function Get-FgInfo {
  $h = [NativePlayR4]::GetForegroundWindow()
  $sb = New-Object System.Text.StringBuilder 512
  [void][NativePlayR4]::GetWindowText($h, $sb, 512)
  $procId = [uint32]0
  [void][NativePlayR4]::GetWindowThreadProcessId($h, [ref]$procId)
  $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
  $r = New-Object NativePlayR4+RECT
  [void][NativePlayR4]::GetWindowRect($h, [ref]$r)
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
  if ($p -and $p.CommandLine -and $p.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r4*') { return $true }
  return $false
}

function Get-VerifyChromeHandle {
  $ids = @(Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r4*' } |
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
  $bmpB = New-Object System.Drawing.Bitmap $sw, $sh
  $ga = [System.Drawing.Graphics]::FromImage($da)
  $gb = [System.Drawing.Graphics]::FromImage($bmpB)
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
      $c1 = $da.GetPixel($x, $y); $c2 = $bmpB.GetPixel($x, $y)
      $dR = [Math]::Abs(([int]$c1.R) - ([int]$c2.R))
      $dG = [Math]::Abs(([int]$c1.G) - ([int]$c2.G))
      $deltaBlue = [Math]::Abs(([int]$c1.B) - ([int]$c2.B))
      $d = $dR
      if ($dG -gt $d) { $d = $dG }
      if ($deltaBlue -gt $d) { $d = $deltaBlue }
      if ($d -gt $maxd) { $maxd = $d }
      if ($d -gt 20) { $big++ }
      $sum += $d
    }
  }
  $da.Dispose(); $bmpB.Dispose()
  $pct = [math]::Round((100.0 * $big / $n), 3)
  $mean = [math]::Round(($sum / $n), 3)
  return [pscustomobject]@{ maxd = $maxd; pct = $pct; mean = $mean; big = $big; n = $n }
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

function Release-MouseButtons {
  try { [NativePlayR4]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero) } catch {}
  try { [NativePlayR4]::mouse_event(0x0010, 0, 0, 0, [UIntPtr]::Zero) } catch {}
}

function Get-Scan([byte]$vk) {
  switch ($vk) {
    0x20 { return [byte]0x39 }
    0x57 { return [byte]0x11 }
    0x41 { return [byte]0x1E }
    0x53 { return [byte]0x1F }
    0x44 { return [byte]0x20 }
    0x26 { return [byte]0x48 }
    0x25 { return [byte]0x4B }
    0x27 { return [byte]0x4D }
    0x28 { return [byte]0x50 }
    default { return [byte]0 }
  }
}

function Key-Down([byte]$vk) {
  $scan = Get-Scan $vk
  [NativePlayR4]::keybd_event($vk, $scan, 0, [UIntPtr]::Zero)
}
function Key-Up([byte]$vk) {
  $scan = Get-Scan $vk
  [NativePlayR4]::keybd_event($vk, $scan, 2, [UIntPtr]::Zero)
}
function Release-AllKeys {
  foreach ($vk in [byte[]](0x57,0x41,0x53,0x44,0x20,0x26,0x25,0x27,0x28)) { try { Key-Up $vk } catch {} }
}

function Get-SideWindowCandidate {
  $list = @()
  $procs = Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne [IntPtr]::Zero }
  foreach ($p in $procs) {
    if (Test-IsVerifyChromePid ([uint32]$p.Id)) { continue }
    $r = New-Object NativePlayR4+RECT
    [void][NativePlayR4]::GetWindowRect($p.MainWindowHandle, [ref]$r)
    $midX = [int](($r.Left + $r.Right) / 2)
    if ($midX -ge 0) { continue }
    $list += [pscustomobject]@{
      Handle = $p.MainWindowHandle
      Pid = $p.Id
      Name = $p.ProcessName
      Title = $p.MainWindowTitle
      Left = $r.Left; Top = $r.Top; Right = $r.Right; Bottom = $r.Bottom
      MidX = $midX
    }
  }
  $grok = @($list | Where-Object { $_.Name -eq 'Grok Bot' -or $_.Title -eq 'Grok Bot' })
  if ($grok.Count -gt 0) { return $grok[0] }
  $bili = @($list | Where-Object { $_.Name -eq 'chrome' -and ($_.Title -match '哔哩哔哩|bilibili|B站') })
  if ($bili.Count -gt 0) { return $bili[0] }
  if ($list.Count -gt 0) { return $list[0] }
  return $null
}

function Set-WindowFocus([IntPtr]$hwnd) {
  if ($hwnd -eq [IntPtr]::Zero) { return $false }
  [NativePlayR4]::ShowWindow($hwnd, 9) | Out-Null
  $ok = [NativePlayR4]::SetForegroundWindow($hwnd)
  return [bool]$ok
}

function Hold-PointerSafe([int]$x0, [int]$y0, [int]$x1, [int]$y1, [int]$holdMs, [int]$button, [string]$shot) {
  if ((Get-LogonUICount) -gt 0) {
    $script:abortReason = 'LOCK'
    L 'ABORT before pointer: LogonUI; not unlocking, not sending input'
    return $false
  }
  if (-not (Test-GameForeground)) {
    $script:abortReason = 'lost_foreground_before_pointer'
    L ('ABORT before pointer: ' + $script:abortReason)
    return $false
  }
  $down = 0x0002
  $up = 0x0004
  if ($button -eq 2) { $down = 0x0008; $up = 0x0010 }
  L ('pointer_down button=' + $button + ' from=' + $x0 + ',' + $y0 + ' to=' + $x1 + ',' + $y1 + ' hold_ms=' + $holdMs)
  [NativePlayR4]::SetCursorPos($x0, $y0) | Out-Null
  Start-Sleep -Milliseconds 40
  [NativePlayR4]::mouse_event($down, 0, 0, 0, [UIntPtr]::Zero)
  $steps = 12
  $ok = $true
  for ($i = 1; $i -le $steps; $i++) {
    if ((Get-LogonUICount) -gt 0) {
      Release-MouseButtons
      $script:abortReason = 'LOCK'
      L 'ABORT during pointer move: LogonUI; buttons released; not unlocking'
      return $false
    }
    if (-not (Test-GameForeground)) {
      Release-MouseButtons
      $script:abortReason = 'lost_foreground'
      L 'ABORT during pointer move: lost foreground; buttons released; not stealing focus back'
      return $false
    }
    $x = [int]($x0 + (($x1 - $x0) * $i / $steps))
    $y = [int]($y0 + (($y1 - $y0) * $i / $steps))
    [NativePlayR4]::SetCursorPos($x, $y) | Out-Null
    Start-Sleep -Milliseconds 30
  }
  $sw = [Diagnostics.Stopwatch]::StartNew()
  $shotDone = $false
  while ($sw.Elapsed.TotalMilliseconds -lt $holdMs) {
    if ((Get-LogonUICount) -gt 0) {
      Release-MouseButtons
      $script:abortReason = 'LOCK'
      L 'ABORT during pointer hold: LogonUI; buttons released; not unlocking'
      $ok = $false
      break
    }
    if (-not (Test-GameForeground)) {
      Release-MouseButtons
      $script:abortReason = 'lost_foreground'
      L 'ABORT during pointer hold: lost foreground; buttons released; not stealing focus back'
      $ok = $false
      break
    }
    if ($shot -and -not $shotDone -and $sw.Elapsed.TotalMilliseconds -ge ([Math]::Max(200, [int]($holdMs / 2)))) {
      $avg = Save-PrimaryShot $shot
      L ('shot=' + $shot + ' avg=' + $avg)
      $shotDone = $true
    }
    [NativePlayR4]::SetCursorPos($x1, $y1) | Out-Null
    Start-Sleep -Milliseconds 80
  }
  [NativePlayR4]::mouse_event($up, 0, 0, 0, [UIntPtr]::Zero)
  if ($ok -and $shot -and -not $shotDone) {
    $avg = Save-PrimaryShot $shot
    L ('shot=' + $shot + ' avg=' + $avg)
  }
  Start-Sleep -Milliseconds 80
  return $ok
}

function Hold-JoystickCircle([int]$cx, [int]$cy, [int]$radius, [int]$ms, [int]$turns, [string]$shot) {
  if ((Get-LogonUICount) -gt 0) { $script:abortReason = 'LOCK'; L 'ABORT before circle: LogonUI'; return $false }
  if (-not (Test-GameForeground)) { $script:abortReason = 'lost_foreground_before_pointer'; L 'ABORT before circle: lost foreground'; return $false }
  $x0 = [int]($cx + $radius)
  $y0 = $cy
  L ('joystick_circle center=' + $cx + ',' + $cy + ' r=' + $radius + ' ms=' + $ms + ' turns=' + $turns)
  [NativePlayR4]::SetCursorPos($x0, $y0) | Out-Null
  Start-Sleep -Milliseconds 40
  [NativePlayR4]::mouse_event(0x0002, 0, 0, 0, [UIntPtr]::Zero)
  $sw = [Diagnostics.Stopwatch]::StartNew()
  $shotDone = $false
  $ok = $true
  while ($sw.Elapsed.TotalMilliseconds -lt $ms) {
    if ((Get-LogonUICount) -gt 0) {
      Release-MouseButtons
      $script:abortReason = 'LOCK'
      L 'ABORT during circle: LogonUI; buttons released; not unlocking'
      $ok = $false
      break
    }
    if (-not (Test-GameForeground)) {
      Release-MouseButtons
      $script:abortReason = 'lost_foreground'
      L 'ABORT during circle: lost foreground; buttons released; not stealing focus back'
      $ok = $false
      break
    }
    $frac = $sw.Elapsed.TotalMilliseconds / $ms
    $ang = 2.0 * [Math]::PI * $turns * $frac
    $x = [int]([Math]::Round($cx + $radius * [Math]::Cos($ang)))
    $y = [int]([Math]::Round($cy + $radius * [Math]::Sin($ang)))
    if ($x -lt 1375) { $x = 1375 }
    if ($x -gt 1990) { $x = 1990 }
    if ($y -lt 200) { $y = 200 }
    if ($y -gt 1380) { $y = 1380 }
    [NativePlayR4]::SetCursorPos($x, $y) | Out-Null
    if ($shot -and -not $shotDone -and $sw.Elapsed.TotalMilliseconds -ge ([Math]::Max(200, [int]($ms / 2)))) {
      $avg = Save-PrimaryShot $shot
      L ('shot=' + $shot + ' avg=' + $avg)
      $shotDone = $true
    }
    Start-Sleep -Milliseconds 30
  }
  [NativePlayR4]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero)
  if ($ok -and $shot -and -not $shotDone) {
    $avg = Save-PrimaryShot $shot
    L ('shot=' + $shot + ' avg=' + $avg)
  }
  Start-Sleep -Milliseconds 80
  return $ok
}

function Test-MotionResult($mot, [string]$label) {
  L ($label + ' maxd=' + $mot.maxd + ' pct_gt20=' + $mot.pct + ' mean=' + $mot.mean + ' big=' + $mot.big + ' n=' + $mot.n)
  if (($mot.mean -ge 4) -or ($mot.pct -ge 8)) { return $true }
  return $false
}

$script:abortReason = $null

L '==== desktop_verify_r4 play phase ===='
L ('time=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
$logon = Get-LogonUICount
$fg = Get-FgInfo
L ('LogonUI_count=' + $logon)
L ('fg_pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)
FL ('play_start name=' + $fg.Name + ' pid=' + $fg.Pid + ' title=' + $fg.Title)

if ($logon -gt 0) {
  L 'STOP: lock screen at play start; not sending keys or pointer'
  $avg = Save-PrimaryShot (Join-Path $cap '02_locked_before_play.png')
  L ('shot_avg=' + $avg)
  Write-Fail 'LOCKED'
  exit 20
}

if (-not (Test-GameForeground)) {
  L 'STOP: verify Chrome is not the foreground window on the primary display; not sending input, not stealing focus'
  $avg = Save-PrimaryShot (Join-Path $cap '02_not_foreground_before_play.png')
  L ('shot_avg=' + $avg)
  Save-AllScreens '02_not_fg_screens'
  Write-Fail 'NOT_FOREGROUND'
  exit 21
}

# 1) Click the right-hand 9:16 canvas interior. Do NOT use primary-center 1280,720.
L ('click_target_physical=' + $clickX + ',' + $clickY + ' (canvas interior; not primary center)')
[NativePlayR4]::SetCursorPos($clickX, $clickY) | Out-Null
Start-Sleep -Milliseconds 40
[NativePlayR4]::mouse_event(0x0002, 0, 0, 0, [UIntPtr]::Zero)
Start-Sleep -Milliseconds 40
[NativePlayR4]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero)
L ('clicked_canvas=' + $clickX + ',' + $clickY)
Start-Sleep -Milliseconds 250

if ((Get-LogonUICount) -gt 0) {
  L 'STOP: lock screen after canvas click; not sending more input'
  Write-Fail 'LOCKED'
  exit 20
}
if (-not (Test-GameForeground)) {
  L 'STOP: lost foreground after canvas click; not sending more input, not stealing focus back'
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
  L 'STOP: click did not land on the 9:16 canvas; not sending more input'
  Write-Fail 'CLICK_NOT_ON_CANVAS'
  exit 22
}

# Start GDI recorder before the focus switch so the full operation is captured (primary only).
$rec = Join-Path $base 'record_frames_r4.ps1'
$recOut = Join-Path $cap 'record_frames-stdout.txt'
$recErr = Join-Path $cap 'record_frames-stderr.txt'
$frameDir = Join-Path $cap 'frames'
New-Item -ItemType Directory -Force -Path $frameDir | Out-Null
$recProc = Start-Process -FilePath 'powershell.exe' -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-File', $rec) -PassThru -WindowStyle Hidden -RedirectStandardOutput $recOut -RedirectStandardError $recErr
L ('gdi_recorder_pid=' + $recProc.Id)
Start-Sleep -Milliseconds 800

$aborted = $false
$probeMotion = $false
$walkMotion = $false
$swingMotion = $false
$focusSwitchDone = $false
try {
  # 2) Brief focus switch to an already-open secondary window, then immediately back.
  $side = Get-SideWindowCandidate
  $gameHwnd = Get-VerifyChromeHandle
  if ($null -eq $side -or $side.Handle -eq [IntPtr]::Zero) {
    L 'STOP: no already-open secondary window found for focus switch; not creating one, not typing'
    $script:abortReason = 'NO_SIDE_WINDOW'
    $aborted = $true
    Save-PrimaryShot (Join-Path $cap '02b_no_side_window.png') | Out-Null
  } elseif ($gameHwnd -eq [IntPtr]::Zero) {
    L 'STOP: verify Chrome handle missing before focus switch'
    $script:abortReason = 'NO_GAME_HWND'
    $aborted = $true
  } else {
    $fgBeforeSwitch = Get-FgInfo
    L ('focus_switch_target name=' + $side.Name + ' pid=' + $side.Pid + ' title=' + $side.Title + ' rect=' + $side.Left + ',' + $side.Top + ',' + $side.Right + ',' + $side.Bottom)
    L ('fg_before_switch pid=' + $fgBeforeSwitch.Pid + ' name=' + $fgBeforeSwitch.Name + ' title=' + $fgBeforeSwitch.Title + ' rect=' + $fgBeforeSwitch.Left + ',' + $fgBeforeSwitch.Top + ',' + $fgBeforeSwitch.Right + ',' + $fgBeforeSwitch.Bottom)
    $okSide = Set-WindowFocus ([IntPtr]$side.Handle)
    L ('set_focus_side=' + $okSide)
    Start-Sleep -Milliseconds 400
    $fgOnSide = Get-FgInfo
    L ('fg_on_side pid=' + $fgOnSide.Pid + ' name=' + $fgOnSide.Name + ' title=' + $fgOnSide.Title + ' rect=' + $fgOnSide.Left + ',' + $fgOnSide.Top + ',' + $fgOnSide.Right + ',' + $fgOnSide.Bottom)
    Save-PrimaryShot (Join-Path $cap '02b_during_focus_switch.png') | Out-Null
    Save-AllScreens '02b_during_switch_screens'
    # Immediately switch back. Do not type in the side window, do not close it.
    $okBack = Set-WindowFocus $gameHwnd
    L ('set_focus_back=' + $okBack)
    Start-Sleep -Milliseconds 400
    if ((Get-LogonUICount) -gt 0) {
      L 'STOP: lock screen after focus switch; not unlocking, not sending more input'
      $script:abortReason = 'LOCK'
      $aborted = $true
    } else {
      $fgBack = Get-FgInfo
      L ('fg_after_switchback pid=' + $fgBack.Pid + ' name=' + $fgBack.Name + ' title=' + $fgBack.Title + ' rect=' + $fgBack.Left + ',' + $fgBack.Top + ',' + $fgBack.Right + ',' + $fgBack.Bottom)
      $afterSwitch = Join-Path $cap '02c_after_switchback.png'
      $avgSw = Save-PrimaryShot $afterSwitch
      L ('shot_after_switchback_avg=' + $avgSw)
      Save-TopCrop $afterSwitch (Join-Path $cap '02c_after_switchback_topbar.png') 140
      $titleBack = ([string]$fgBack.Title -match '裂巷救援|127\.0\.0\.1|18066|18067|18068|18069|18070')
      L ('switchback_title_loopback_or_game=' + $titleBack + ' title=' + $fgBack.Title)
      $midX = [int](($fgBack.Left + $fgBack.Right) / 2)
      L ('switchback_fg_midX=' + $midX)
      if (-not (Test-GameForeground)) {
        L 'STOP: after switchback, verify Chrome is not foreground; not sending pointer, not stealing focus again'
        $script:abortReason = 'LOST_FG_AFTER_SWITCHBACK'
        $aborted = $true
      } elseif ($midX -lt 0) {
        L 'STOP: after switchback, foreground midX is on secondary; not sending pointer'
        $script:abortReason = 'FG_ON_SECONDARY_AFTER_SWITCHBACK'
        $aborted = $true
      } else {
        $focusSwitchDone = $true
        L 'focus_switch_completed_and_verified'
      }
    }
  }

  $beforePointer = Join-Path $cap '03_before_pointer.png'
  if (-not $aborted) {
    $avgB = Save-PrimaryShot $beforePointer
    L ('shot_before_pointer_avg=' + $avgB)
  }

  # 3) Pointer walk probe: hold in joystick zone from (1919,1100) toward the paifang to (1919,800), hold 2.5s.
  if (-not $aborted) {
    L 'phase=walk_probe_joystick_drag'
    if (-not (Hold-PointerSafe 1919 1100 1919 800 2500 1 (Join-Path $cap '03a_walk_probe_mid.png'))) {
      $aborted = $true
    } else {
      $walkEnd = Join-Path $cap '03b_walk_probe_end.png'
      $avgW = Save-PrimaryShot $walkEnd
      L ('shot_walk_probe_end_avg=' + $avgW)
      Save-ClickCrop $walkEnd (Join-Path $cap '03b_walk_probe_end_crop.png') 1919 900 260
      $motW = Get-CanvasMotion $beforePointer $walkEnd
      $walkMotion = Test-MotionResult $motW 'walk_probe_motion'
      L ('walk_probe_motion=' + $walkMotion)
    }
  }

  $beforeSwing = Join-Path $cap '04_before_swing.png'
  if (-not $aborted) {
    $avgS0 = Save-PrimaryShot $beforeSwing
    L ('shot_before_swing_avg=' + $avgS0)
  }

  # Swing probe: hold in the right 43% empty area (x=2200,y=900), away from a likely lower-right coin sticker.
  if (-not $aborted) {
    L 'phase=swing_probe_right43_hold'
    if (-not (Hold-PointerSafe 2200 900 2200 900 2500 1 (Join-Path $cap '04a_swing_probe_mid.png'))) {
      $aborted = $true
    } else {
      $swingEnd = Join-Path $cap '04b_swing_probe_end.png'
      $avgS = Save-PrimaryShot $swingEnd
      L ('shot_swing_probe_end_avg=' + $avgS)
      Save-ClickCrop $swingEnd (Join-Path $cap '04b_swing_probe_end_crop.png') 2200 900 260
      $motS = Get-CanvasMotion $beforeSwing $swingEnd
      $swingMotion = Test-MotionResult $motS 'swing_probe_right43_motion'
      L ('swing_probe_right43_motion=' + $swingMotion)
    }
  }

  # If left-hold in the right zone did not move the chain, try a right-button hold on the canvas (still a pointer probe).
  if (-not $aborted -and -not $swingMotion) {
    L 'phase=swing_probe_rightbutton_hold'
    $beforeRB = Join-Path $cap '04c_before_rbutton.png'
    Save-PrimaryShot $beforeRB | Out-Null
    if (-not (Hold-PointerSafe 2100 950 2100 950 2500 2 (Join-Path $cap '04d_swing_rbutton_mid.png'))) {
      $aborted = $true
    } else {
      $rbEnd = Join-Path $cap '04e_swing_rbutton_end.png'
      Save-PrimaryShot $rbEnd | Out-Null
      Save-ClickCrop $rbEnd (Join-Path $cap '04e_swing_rbutton_end_crop.png') 2100 950 260
      $motR = Get-CanvasMotion $beforeRB $rbEnd
      $rbMotion = Test-MotionResult $motR 'swing_probe_rbutton_motion'
      if ($rbMotion) { $swingMotion = $true }
      L ('swing_probe_rbutton_motion=' + $rbMotion)
    }
  }

  if (-not $aborted) {
    $probeMotion = ($walkMotion -or $swingMotion)
    L ('probe_motion=' + $probeMotion + ' walk=' + $walkMotion + ' swing=' + $swingMotion)
    if (-not $probeMotion) {
      $script:abortReason = 'NO_RESPONSE_AFTER_POINTER_PROBE'
      L 'probe_result=NO_MOTION after focus switch and pointer walk/swing; stopping now, not running a key sequence'
      $aborted = $true
    } else {
      L 'probe_result=MOTION_DETECTED; continuing full four-point pointer sequence'
    }
  }

  if ($probeMotion -and -not $aborted) {
    L 'phase=spawn_spin_joystick_circle'
    if (-not (Hold-JoystickCircle 1700 1050 150 8000 2 (Join-Path $cap '05_spawn_spin.png'))) { $aborted = $true }
    if (-not $aborted) {
      $avg = Save-PrimaryShot (Join-Path $cap '05b_spawn_spin_end.png')
      L ('shot05b_avg=' + $avg)
    }
    if (-not $aborted) {
      L 'phase=walk_north_to_afront'
      if (-not (Hold-PointerSafe 1919 1100 1919 800 2800 1 (Join-Path $cap '06_walk_north.png'))) { $aborted = $true }
    }
    if (-not $aborted) {
      if (-not (Hold-PointerSafe 1919 1100 1919 800 2800 1 (Join-Path $cap '06b_walk_north_2.png'))) { $aborted = $true }
    }
    if (-not $aborted) {
      $avg = Save-PrimaryShot (Join-Path $cap '07_at_afront.png')
      L ('shot07_avg=' + $avg)
    }
    if (-not $aborted) {
      L 'phase=afront_swing_right43'
      if (-not (Hold-PointerSafe 2200 900 2200 900 8000 1 (Join-Path $cap '08_afront_swing.png'))) { $aborted = $true }
    }
    if (-not $aborted) {
      L 'phase=afront_walk_and_swing'
      # Walk toward the paifang again, then a stronger right-zone hold.
      if (-not (Hold-PointerSafe 1919 1100 1919 780 2000 1 (Join-Path $cap '08b_press_in.png'))) { $aborted = $true }
    }
    if (-not $aborted) {
      if (-not (Hold-PointerSafe 2200 850 2200 850 8000 1 (Join-Path $cap '09_after_hits.png'))) { $aborted = $true }
    }
    if (-not $aborted) {
      L 'phase=walk_into_room'
      if (-not (Hold-PointerSafe 1919 1100 1919 780 4000 1 (Join-Path $cap '10_walk_into_room.png'))) { $aborted = $true }
    }
    if (-not $aborted) {
      $avg = Save-PrimaryShot (Join-Path $cap '11_inside_room.png')
      L ('shot11_avg=' + $avg)
      $avg = Save-PrimaryShot (Join-Path $cap '12_final.png')
      L ('shot12_avg=' + $avg)
    }
  }
} finally {
  Release-MouseButtons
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
  Save-AllScreens '12_final_screens'
}

L ('focus_switch_done=' + $focusSwitchDone)
L ('walk_probe_motion=' + $walkMotion)
L ('swing_probe_motion=' + $swingMotion)
L ('probe_motion=' + $probeMotion)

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

# Close only Chrome processes started with this r4 verify profile. Do not touch other Chrome windows.
try {
  $mine = @(Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r4*' })
  L ('verify_chrome_procs=' + $mine.Count)
  foreach ($p in $mine) {
    try { Stop-Process -Id $p.ProcessId -ErrorAction SilentlyContinue; L ('stopped_verify_chrome_pid=' + $p.ProcessId) } catch {}
  }
} catch { L ('chrome_stop_error=' + $_.Exception.Message) }
Start-Sleep -Milliseconds 400

try {
  $svcs = @(Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*serve_tmp_r4.ps1*' })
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
L '==== desktop_verify_r4 play phase end ===='
