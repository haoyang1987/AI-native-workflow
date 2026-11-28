# 006 v1.3 desktop verify round 6 PLAY.
# Click canvas on the confirmed maximized 9:16 layout, then switch away by a real title-bar mouse click
# (or Alt+Tab if that click does not take focus) and click back on the game canvas.
# Do NOT use ShowWindow/SW_RESTORE to switch. Do not only SetForegroundWindow to a secondary window.
# Recompute pointer coords from the actual maximized window, then probe like a real player.
# CDP records hasFocus/hidden/ready and in-page blur/focus/visibility/pointer events.
# If no walking/swing after a valid on-canvas probe, stop immediately. Do not empty-run later stages.
# Abort means abort: never write MOTION_DETECTED or PLAY_RESULT=RAN on abort.
# If pointer goes outside the window or foreground is lost: release buttons, collect evidence, return. Do not steal focus back.
# Does not modify official zip or r1/r2/r3/r4/r5 capture. Does not delete files.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$cap = Join-Path $base 'capture_r6'
$runLog = Join-Path $cap 'play.log'
$fgLog = Join-Path $cap 'fg_trace.log'
$script:layout = $null
$script:abortReason = $null

# Dot-source CDP helpers at SCRIPT scope (not inside a function), so Save-CdpSnapshot stays visible.
. (Join-Path $base 'scripts_r6\cdp_r6.ps1')
$script:cdpOk = $false

function L([string]$msg) {
  $line = '[{0}] {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff'), $msg
  Add-Content -LiteralPath $runLog -Value $line -Encoding UTF8
  Write-Host $line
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
public class NativePlayR6 {
  [DllImport("user32.dll")] public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, UIntPtr dwExtraInfo);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr hWnd, StringBuilder text, int count);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint processId);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int X, int Y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint dwFlags, int dx, int dy, uint dwData, UIntPtr dwExtraInfo);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool BringWindowToTop(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
  [DllImport("user32.dll")] public static extern bool AttachThreadInput(uint idAttach, uint idAttachTo, bool fAttach);
  [DllImport("user32.dll")] public static extern bool IsZoomed(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr hWnd);
  [DllImport("kernel32.dll")] public static extern uint GetCurrentThreadId();
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }
}
"@

function Get-LogonUICount {
  return @(Get-CimInstance Win32_Process -Filter "Name='LogonUI.exe'" -ErrorAction SilentlyContinue).Count
}

function Get-FgInfo {
  $h = [NativePlayR6]::GetForegroundWindow()
  $sb = New-Object System.Text.StringBuilder 512
  [void][NativePlayR6]::GetWindowText($h, $sb, 512)
  $procId = [uint32]0
  [void][NativePlayR6]::GetWindowThreadProcessId($h, [ref]$procId)
  $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
  $r = New-Object NativePlayR6+RECT
  [void][NativePlayR6]::GetWindowRect($h, [ref]$r)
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
  if ($p -and $p.CommandLine -and $p.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r6*') { return $true }
  return $false
}

function Get-VerifyChromeHandle {
  $ids = @(Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r6*' } |
    ForEach-Object { $_.ProcessId })
  foreach ($id in $ids) {
    $proc = Get-Process -Id $id -ErrorAction SilentlyContinue
    if ($proc -and $proc.MainWindowHandle -ne [IntPtr]::Zero) { return $proc.MainWindowHandle }
  }
  return [IntPtr]::Zero
}

function Get-WindowLayout([IntPtr]$hwnd) {
  $r = New-Object NativePlayR6+RECT
  [void][NativePlayR6]::GetWindowRect($hwnd, [ref]$r)
  $zoomed = $false
  $iconic = $false
  if ($hwnd -ne [IntPtr]::Zero) {
    $zoomed = [NativePlayR6]::IsZoomed($hwnd)
    $iconic = [NativePlayR6]::IsIconic($hwnd)
  }
  return [pscustomobject]@{
    Handle = $hwnd
    Left = $r.Left; Top = $r.Top; Right = $r.Right; Bottom = $r.Bottom
    Width = ($r.Right - $r.Left)
    Height = ($r.Bottom - $r.Top)
    IsMaximized = [bool]$zoomed
    IsIconic = [bool]$iconic
  }
}

function Test-GameForeground {
  if ((Get-LogonUICount) -gt 0) { return $false }
  $fg = Get-FgInfo
  $ok = ($fg.Name -eq 'chrome' -and (Test-IsVerifyChromePid $fg.Pid))
  $midX = [int](($fg.Left + $fg.Right) / 2)
  if ($ok -and $midX -lt 0) { $ok = $false }
  $msg = 'fg name=' + $fg.Name + ' pid=' + $fg.Pid + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom + ' ok=' + $ok
  FL $msg
  return [bool]$ok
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
  if ($x -lt 0 -or $y -lt 0 -or $x -ge $bmp.Width -or $y -ge $bmp.Height) {
    $bmp.Dispose()
    return $null
  }
  $c = $bmp.GetPixel($x, $y)
  $bmp.Dispose()
  return $c
}

function Get-ScreenPixel([int]$x, [int]$y) {
  $bmp = New-Object System.Drawing.Bitmap 1, 1
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen($x, $y, 0, 0, (New-Object System.Drawing.Size 1, 1))
  $c = $bmp.GetPixel(0, 0)
  $g.Dispose(); $bmp.Dispose()
  return $c
}

function Get-ColorDist($c, [int]$r, [int]$g, [int]$b) {
  $dR = [Math]::Abs(([int]$c.R) - $r)
  $dG = [Math]::Abs(([int]$c.G) - $g)
  $deltaBlue = [Math]::Abs(([int]$c.B) - $b)
  $d = $dR
  if ($dG -gt $d) { $d = $dG }
  if ($deltaBlue -gt $d) { $d = $deltaBlue }
  return $d
}

function Test-IsBlackBar($c) {
  if ($null -eq $c) { return $true }
  $dist = Get-ColorDist $c 23 26 27
  if ($dist -le 18) { return $true }
  $mx = [Math]::Max([int]$c.R, [Math]::Max([int]$c.G, [int]$c.B))
  $mn = [Math]::Min([int]$c.R, [Math]::Min([int]$c.G, [int]$c.B))
  if ($mx -le 40 -and ($mx - $mn) -le 12) { return $true }
  return $false
}

function Test-PointInRect([int]$x, [int]$y, $rect, [int]$pad = 2) {
  if ($null -eq $rect) { return $false }
  return [bool]($x -ge ([int]$rect.Left + $pad) -and $x -le ([int]$rect.Right - 1 - $pad) -and $y -ge ([int]$rect.Top + $pad) -and $y -le ([int]$rect.Bottom - 1 - $pad))
}

function New-RectObj([int]$left, [int]$top, [int]$right, [int]$bottom) {
  return [pscustomobject]@{ Left = $left; Top = $top; Right = $right; Bottom = $bottom; Width = ($right - $left); Height = ($bottom - $top) }
}

function Get-CanvasFromShot([string]$path, $win) {
  $bmp = Open-BitmapUnlocked $path
  $clipL = [Math]::Max(0, [int]$win.Left)
  $clipT = [Math]::Max(0, [int]$win.Top)
  $clipR = [Math]::Min($bmp.Width - 1, [int]$win.Right - 1)
  $clipB = [Math]::Min($bmp.Height - 1, [int]$win.Bottom - 1)
  $contentT = [Math]::Max($clipT + 90, 80)
  $ys = @(
    [int]($contentT + 0.35 * ($clipB - $contentT)),
    [int]($contentT + 0.50 * ($clipB - $contentT)),
    [int]($contentT + 0.65 * ($clipB - $contentT))
  )
  $lefts = @()
  $rights = @()
  foreach ($y in $ys) {
    if ($y -lt 0 -or $y -ge $bmp.Height) { continue }
    $foundL = -1
    $foundR = -1
    for ($x = $clipL; $x -le $clipR; $x++) {
      if (-not (Test-IsBlackBar ($bmp.GetPixel($x, $y)))) { $foundL = $x; break }
    }
    for ($x = $clipR; $x -ge $clipL; $x--) {
      if (-not (Test-IsBlackBar ($bmp.GetPixel($x, $y)))) { $foundR = $x; break }
    }
    L ('canvas_scan_y=' + $y + ' left=' + $foundL + ' right=' + $foundR)
    if ($foundL -ge 0 -and $foundR -gt $foundL) {
      $lefts += $foundL
      $rights += $foundR
    }
  }
  $cL = $clipL
  $cR = $clipR
  if ($lefts.Count -gt 0) {
    $cL = [int](($lefts | Measure-Object -Minimum).Minimum)
    $cR = [int](($rights | Measure-Object -Maximum).Maximum)
  }
  $midX = [int](($cL + $cR) / 2)
  $foundT = $contentT
  for ($y = $contentT; $y -le $clipB; $y++) {
    if ($midX -ge 0 -and $midX -lt $bmp.Width -and -not (Test-IsBlackBar ($bmp.GetPixel($midX, $y)))) { $foundT = $y; break }
  }
  $foundB = $clipB
  for ($y = $clipB; $y -ge $contentT; $y--) {
    if ($midX -ge 0 -and $midX -lt $bmp.Width -and -not (Test-IsBlackBar ($bmp.GetPixel($midX, $y)))) { $foundB = $y; break }
  }
  $bmp.Dispose()
  $canvas = New-RectObj $cL $foundT ($cR + 1) ($foundB + 1)
  L ('canvas_detected left=' + $canvas.Left + ' top=' + $canvas.Top + ' right=' + $canvas.Right + ' bottom=' + $canvas.Bottom + ' w=' + $canvas.Width + ' h=' + $canvas.Height)
  return $canvas
}

function Get-LayoutFromShot([string]$path, $win) {
  $canvas = Get-CanvasFromShot $path $win
  $splitX = [int]($canvas.Left + [Math]::Round($canvas.Width * 0.57))
  return [pscustomobject]@{
    Win = $win
    Canvas = $canvas
    SwingSplitX = $splitX
    Path = $path
  }
}

function Get-PointFromCanvas($canvas, [double]$fx, [double]$fy) {
  $x = [int][Math]::Round($canvas.Left + $fx * $canvas.Width)
  $y = [int][Math]::Round($canvas.Top + $fy * $canvas.Height)
  return @{ X = $x; Y = $y }
}

function Find-SafePoint([int]$x, [int]$y, $win, $canvas, [string]$label) {
  $candidates = New-Object System.Collections.Generic.List[object]
  $candidates.Add(@{ X = $x; Y = $y }) | Out-Null
  foreach ($dx in 0, -20, 20, -40, 40, -60, 60, -80, 80) {
    foreach ($dy in 0, -20, 20, -40, 40, -60, 60) {
      if ($dx -eq 0 -and $dy -eq 0) { continue }
      $candidates.Add(@{ X = ($x + $dx); Y = ($y + $dy) }) | Out-Null
    }
  }
  foreach ($pt in $candidates) {
    $px = [int]$pt.X
    $py = [int]$pt.Y
    $inWin = Test-PointInRect $px $py $win 4
    $inCan = Test-PointInRect $px $py $canvas 8
    if (-not $inWin -or -not $inCan) {
      continue
    }
    $c = Get-ScreenPixel $px $py
    $distBlack = Get-ColorDist $c 23 26 27
    $notBlack = ($distBlack -ge 30)
    L ($label + ' sample=' + $px + ',' + $py + ' RGB=' + $c.R + ',' + $c.G + ',' + $c.B + ' in_window=True on_canvas=True dist_black=' + $distBlack + ' not_black_bar=' + $notBlack)
    if ($notBlack) {
      return [pscustomobject]@{ X = $px; Y = $py; R = [int]$c.R; G = [int]$c.G; B = [int]$c.B; Ok = $true }
    }
  }
  L ($label + ' no safe on-canvas non-black point found near ' + $x + ',' + $y)
  return [pscustomobject]@{ X = $x; Y = $y; Ok = $false }
}

function Get-CanvasMotion([string]$pathA, [string]$pathB, $canvas) {
  $bmpA = Open-BitmapUnlocked $pathA
  $bmpB = Open-BitmapUnlocked $pathB
  $x0 = 1369; $y0 = 130; $cw = 1102; $ch = 1310
  if ($null -ne $canvas -and $canvas.Width -gt 20 -and $canvas.Height -gt 20) {
    $x0 = [int]$canvas.Left
    $y0 = [int]$canvas.Top
    $cw = [int]$canvas.Width
    $ch = [int]$canvas.Height
  }
  if ($x0 -lt 0) { $cw = $cw + $x0; $x0 = 0 }
  if ($y0 -lt 0) { $ch = $ch + $y0; $y0 = 0 }
  if (($x0 + $cw) -gt $bmpA.Width) { $cw = $bmpA.Width - $x0 }
  if (($y0 + $ch) -gt $bmpA.Height) { $ch = $bmpA.Height - $y0 }
  if ($cw -lt 8 -or $ch -lt 8) {
    $bmpA.Dispose(); $bmpB.Dispose()
    return [pscustomobject]@{ maxd = 0; pct = 0; mean = 0; big = 0; n = 0 }
  }
  $sw = 110; $sh = 131
  $da = New-Object System.Drawing.Bitmap $sw, $sh
  $dbmp = New-Object System.Drawing.Bitmap $sw, $sh
  $ga = [System.Drawing.Graphics]::FromImage($da)
  $gb = [System.Drawing.Graphics]::FromImage($dbmp)
  $srcRect = New-Object System.Drawing.Rectangle $x0, $y0, $cw, $ch
  $dstRect = New-Object System.Drawing.Rectangle 0, 0, $sw, $sh
  $ga.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $gb.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $ga.DrawImage($bmpA, $dstRect, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)
  $gb.DrawImage($bmpB, $dstRect, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)
  $ga.Dispose(); $gb.Dispose()
  $bmpA.Dispose(); $bmpB.Dispose()
  $big = 0; $sum = 0; $maxd = 0; $n = $sw * $sh
  for ($y = 0; $y -lt $sh; $y++) {
    for ($x = 0; $x -lt $sw; $x++) {
      $c1 = $da.GetPixel($x, $y); $c2 = $dbmp.GetPixel($x, $y)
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
  $da.Dispose(); $dbmp.Dispose()
  $pct = [math]::Round((100.0 * $big / $n), 3)
  $mean = [math]::Round(($sum / $n), 3)
  return [pscustomobject]@{ maxd = $maxd; pct = $pct; mean = $mean; big = $big; n = $n }
}

function Write-Fail([string]$code) {
  $code | Set-Content -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt') -Encoding UTF8
}

function Stop-Recorder {
  $stop = Join-Path $cap 'STOP_RECORD_RUN2.txt'
  if (-not (Test-Path -LiteralPath $stop)) {
    'stop' | Set-Content -LiteralPath $stop -Encoding UTF8
  }
}

function Release-MouseButtons {
  try { [NativePlayR6]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero) } catch {}
  try { [NativePlayR6]::mouse_event(0x0010, 0, 0, 0, [UIntPtr]::Zero) } catch {}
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
  [NativePlayR6]::keybd_event($vk, $scan, 0, [UIntPtr]::Zero)
}
function Key-Up([byte]$vk) {
  $scan = Get-Scan $vk
  [NativePlayR6]::keybd_event($vk, $scan, 2, [UIntPtr]::Zero)
}
function Release-AllKeys {
  foreach ($vk in [byte[]](0x57,0x41,0x53,0x44,0x20,0x26,0x25,0x27,0x28)) { try { Key-Up $vk } catch {} }
}

function Get-SideWindowCandidate {
  $list = @()
  $procs = Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne [IntPtr]::Zero }
  foreach ($p in $procs) {
    if (Test-IsVerifyChromePid ([uint32]$p.Id)) { continue }
    $r = New-Object NativePlayR6+RECT
    [void][NativePlayR6]::GetWindowRect($p.MainWindowHandle, [ref]$r)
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
  # Focus only. Do not call ShowWindow here. Never SW_RESTORE / SW_SHOW.
  if ($hwnd -eq [IntPtr]::Zero) { return $false }
  $fg = [NativePlayR6]::GetForegroundWindow()
  $fgPid = [uint32]0
  $fgTid = [NativePlayR6]::GetWindowThreadProcessId($fg, [ref]$fgPid)
  $curTid = [NativePlayR6]::GetCurrentThreadId()
  $targetPid = [uint32]0
  $targetTid = [NativePlayR6]::GetWindowThreadProcessId($hwnd, [ref]$targetPid)
  $attachedFg = $false
  $attachedTarget = $false
  try {
    if ($fgTid -ne 0 -and $fgTid -ne $curTid) {
      $attachedFg = [NativePlayR6]::AttachThreadInput($curTid, $fgTid, $true)
    }
    if ($targetTid -ne 0 -and $targetTid -ne $curTid -and $targetTid -ne $fgTid) {
      $attachedTarget = [NativePlayR6]::AttachThreadInput($curTid, $targetTid, $true)
    }
    [void][NativePlayR6]::BringWindowToTop($hwnd)
    $ok = [NativePlayR6]::SetForegroundWindow($hwnd)
    return [bool]$ok
  } finally {
    if ($attachedTarget) { [void][NativePlayR6]::AttachThreadInput($curTid, $targetTid, $false) }
    if ($attachedFg) { [void][NativePlayR6]::AttachThreadInput($curTid, $fgTid, $false) }
  }
}

function Restore-MaximizeIfNeeded([IntPtr]$hwnd, [string]$label) {
  $win = Get-WindowLayout $hwnd
  L ($label + ' rect=' + $win.Left + ',' + $win.Top + ',' + $win.Right + ',' + $win.Bottom + ' w=' + $win.Width + ' h=' + $win.Height + ' is_maximized=' + $win.IsMaximized + ' is_iconic=' + $win.IsIconic)
  if ($win.IsMaximized) { return $true }
  L ($label + ' window not maximized; applying SW_MAXIMIZE=3 only (not SW_RESTORE)')
  [void][NativePlayR6]::ShowWindow($hwnd, 3)
  Start-Sleep -Milliseconds 700
  $win2 = Get-WindowLayout $hwnd
  L ($label + ' after_sw_maximize rect=' + $win2.Left + ',' + $win2.Top + ',' + $win2.Right + ',' + $win2.Bottom + ' w=' + $win2.Width + ' h=' + $win2.Height + ' is_maximized=' + $win2.IsMaximized)
  return [bool]$win2.IsMaximized
}

function Test-PointsInBounds([int]$x0, [int]$y0, [int]$x1, [int]$y1, $win, $canvas, [string]$label) {
  $aWin = Test-PointInRect $x0 $y0 $win 2
  $bWin = Test-PointInRect $x1 $y1 $win 2
  $aCan = Test-PointInRect $x0 $y0 $canvas 4
  $bCan = Test-PointInRect $x1 $y1 $canvas 4
  L ($label + ' from=' + $x0 + ',' + $y0 + ' to=' + $x1 + ',' + $y1 + ' from_in_window=' + $aWin + ' to_in_window=' + $bWin + ' from_on_canvas=' + $aCan + ' to_on_canvas=' + $bCan)
  if (-not $aWin -or -not $bWin) {
    L ($label + ' ABORT: point would land outside the actual window; not pressing')
    return $false
  }
  if (-not $aCan -or -not $bCan) {
    L ($label + ' ABORT: point not on the actual canvas; not pressing')
    return $false
  }
  return $true
}

function Hold-PointerSafe([int]$x0, [int]$y0, [int]$x1, [int]$y1, [int]$holdMs, [int]$button, [string]$shot) {
  $win = $null
  $canvas = $null
  if ($null -ne $script:layout) {
    $win = $script:layout.Win
    $canvas = $script:layout.Canvas
  }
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
  if (-not (Test-PointsInBounds $x0 $y0 $x1 $y1 $win $canvas 'pre_press')) {
    $script:abortReason = 'pointer_outside_window_or_canvas'
    L ('ABORT before pointer: ' + $script:abortReason + '; not pressing, not stealing focus')
    return $false
  }
  $down = 0x0002
  $up = 0x0004
  if ($button -eq 2) { $down = 0x0008; $up = 0x0010 }
  L ('pointer_down button=' + $button + ' from=' + $x0 + ',' + $y0 + ' to=' + $x1 + ',' + $y1 + ' hold_ms=' + $holdMs)
  [NativePlayR6]::SetCursorPos($x0, $y0) | Out-Null
  Start-Sleep -Milliseconds 40
  [NativePlayR6]::mouse_event($down, 0, 0, 0, [UIntPtr]::Zero)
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
    if (-not (Test-PointInRect $x $y $win 2)) {
      Release-MouseButtons
      $script:abortReason = 'pointer_left_window'
      L ('ABORT during pointer move: point ' + $x + ',' + $y + ' left the actual window; buttons released; not stealing focus')
      return $false
    }
    [NativePlayR6]::SetCursorPos($x, $y) | Out-Null
    Start-Sleep -Milliseconds 30
  }
  $swHold = [Diagnostics.Stopwatch]::StartNew()
  $shotDone = $false
  while ($swHold.Elapsed.TotalMilliseconds -lt $holdMs) {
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
    if ($shot -and -not $shotDone -and $swHold.Elapsed.TotalMilliseconds -ge ([Math]::Max(200, [int]($holdMs / 2)))) {
      $avg = Save-PrimaryShot $shot
      L ('shot=' + $shot + ' avg=' + $avg)
      $shotDone = $true
    }
    [NativePlayR6]::SetCursorPos($x1, $y1) | Out-Null
    Start-Sleep -Milliseconds 80
  }
  [NativePlayR6]::mouse_event($up, 0, 0, 0, [UIntPtr]::Zero)
  if ($ok -and $shot -and -not $shotDone) {
    $avg = Save-PrimaryShot $shot
    L ('shot=' + $shot + ' avg=' + $avg)
  }
  Start-Sleep -Milliseconds 80
  return [bool]$ok
}

function Hold-JoystickCircle([int]$cx, [int]$cy, [int]$radius, [int]$ms, [int]$turns, [string]$shot) {
  $win = $null
  $canvas = $null
  if ($null -ne $script:layout) {
    $win = $script:layout.Win
    $canvas = $script:layout.Canvas
  }
  if ((Get-LogonUICount) -gt 0) { $script:abortReason = 'LOCK'; L 'ABORT before circle: LogonUI'; return $false }
  if (-not (Test-GameForeground)) { $script:abortReason = 'lost_foreground_before_pointer'; L 'ABORT before circle: lost foreground'; return $false }
  $x0 = [int]($cx + $radius)
  $y0 = $cy
  if (-not (Test-PointsInBounds $cx $cy $x0 $y0 $win $canvas 'circle_pre_press')) {
    $script:abortReason = 'pointer_outside_window_or_canvas'
    L 'ABORT before circle: center or start point not on canvas'
    return $false
  }
  L ('joystick_circle center=' + $cx + ',' + $cy + ' r=' + $radius + ' ms=' + $ms + ' turns=' + $turns)
  [NativePlayR6]::SetCursorPos($x0, $y0) | Out-Null
  Start-Sleep -Milliseconds 40
  [NativePlayR6]::mouse_event(0x0002, 0, 0, 0, [UIntPtr]::Zero)
  $swCirc = [Diagnostics.Stopwatch]::StartNew()
  $shotDone = $false
  $ok = $true
  $clampL = [int]$canvas.Left + 8
  $clampR = [int]$canvas.Right - 9
  $clampT = [int]$canvas.Top + 8
  $clampB = [int]$canvas.Bottom - 9
  while ($swCirc.Elapsed.TotalMilliseconds -lt $ms) {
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
    $frac = $swCirc.Elapsed.TotalMilliseconds / $ms
    $ang = 2.0 * [Math]::PI * $turns * $frac
    $x = [int]([Math]::Round($cx + $radius * [Math]::Cos($ang)))
    $y = [int]([Math]::Round($cy + $radius * [Math]::Sin($ang)))
    if ($x -lt $clampL) { $x = $clampL }
    if ($x -gt $clampR) { $x = $clampR }
    if ($y -lt $clampT) { $y = $clampT }
    if ($y -gt $clampB) { $y = $clampB }
    if (-not (Test-PointInRect $x $y $win 2)) {
      Release-MouseButtons
      $script:abortReason = 'pointer_left_window'
      L ('ABORT during circle: point ' + $x + ',' + $y + ' left the actual window; buttons released')
      $ok = $false
      break
    }
    [NativePlayR6]::SetCursorPos($x, $y) | Out-Null
    if ($shot -and -not $shotDone -and $swCirc.Elapsed.TotalMilliseconds -ge ([Math]::Max(200, [int]($ms / 2)))) {
      $avg = Save-PrimaryShot $shot
      L ('shot=' + $shot + ' avg=' + $avg)
      $shotDone = $true
    }
    Start-Sleep -Milliseconds 30
  }
  [NativePlayR6]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero)
  if ($ok -and $shot -and -not $shotDone) {
    $avg = Save-PrimaryShot $shot
    L ('shot=' + $shot + ' avg=' + $avg)
  }
  Start-Sleep -Milliseconds 80
  return [bool]$ok
}

function Test-MotionResult($mot, [string]$label) {
  L ($label + ' maxd=' + $mot.maxd + ' pct_gt20=' + $mot.pct + ' mean=' + $mot.mean + ' big=' + $mot.big + ' n=' + $mot.n)
  $hit = $false
  if (($mot.mean -ge 4) -or ($mot.pct -ge 8)) { $hit = $true }
  return [bool]$hit
}


function Get-TitleBarClickPoint($win) {
  $w = ([int]$win.Right - [int]$win.Left)
  $x = [int]$win.Left + [Math]::Max(48, [int]($w * 0.40))
  $rightLimit = [int]$win.Right - 220
  if ($rightLimit -le ([int]$win.Left + 48)) { $rightLimit = [int]$win.Left + [Math]::Max(20, [int]($w / 2)) }
  if ($x -gt $rightLimit) { $x = $rightLimit }
  $y = [int]$win.Top + 18
  if ($y -lt ([int]$win.Top + 6)) { $y = [int]$win.Top + 10 }
  return [pscustomobject]@{ X = $x; Y = $y }
}

function Click-ScreenPoint([int]$x, [int]$y, [string]$label) {
  L ($label + ' click=' + $x + ',' + $y)
  [NativePlayR6]::SetCursorPos($x, $y) | Out-Null
  Start-Sleep -Milliseconds 60
  $c = Get-ScreenPixel $x $y
  if ($c) { L ($label + ' pre_click_sample RGB=' + $c.R + ',' + $c.G + ',' + $c.B) }
  [NativePlayR6]::mouse_event(0x0002, 0, 0, 0, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 50
  [NativePlayR6]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 80
}

function Send-AltTab {
  L 'sending Alt+Tab (no ShowWindow, no typing into the other window)'
  [NativePlayR6]::keybd_event(0x12, 0x38, 0, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 40
  [NativePlayR6]::keybd_event(0x09, 0x0F, 0, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 50
  [NativePlayR6]::keybd_event(0x09, 0x0F, 2, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 40
  [NativePlayR6]::keybd_event(0x12, 0x38, 2, [UIntPtr]::Zero)
}

function Initialize-CdpForPlay {
  $script:cdpOk = $false
  try {
    $dbg = 0
    $dbgFile = Join-Path $cap 'debug_port.txt'
    if (Test-Path -LiteralPath $dbgFile) {
      $dbg = [int]((Get-Content -LiteralPath $dbgFile -Raw -Encoding UTF8).Trim())
    }
    $gamePort = 18066
    $stFile = Join-Path $cap 'start_status.json'
    if (Test-Path -LiteralPath $stFile) {
      try {
        $st = Get-Content -LiteralPath $stFile -Raw -Encoding UTF8 | ConvertFrom-Json
        if ($st.port) { $gamePort = [int]$st.port }
        if ($st.debug_port) { $dbg = [int]$st.debug_port }
      } catch {}
    }
    L ('cdp_play_debug_port=' + $dbg + ' game_port=' + $gamePort)
    if ($dbg -le 0) { L 'WARN: no debug port recorded; cannot attach CDP'; return }
    $found = Find-CdpWsUrl $dbg $gamePort
    if (-not $found.WsUrl) { L 'WARN: no CDP tab at play start'; return }
    $found.WsUrl | Set-Content -LiteralPath (Join-Path $cap 'cdp_ws_url.txt') -Encoding UTF8
    Connect-CdpSession $found.WsUrl
    $hookRes = Install-CdpHook
    L ('cdp_play_hook=' + $hookRes.Value + ' error=' + $hookRes.Error)
    $script:cdpOk = $true
  } catch {
    L ('WARN: CDP connect at play start failed: ' + $_.Exception.Message)
    $script:cdpOk = $false
    try { Close-CdpSession } catch {}
  }
}

function Get-CdpSnapSafe([string]$label) {
  if ($script:cdpOk -ne $true) {
    L ('cdp_snapshot_skipped=' + $label + ' (cdp not connected)')
    return $null
  }
  try {
    return Save-CdpSnapshot $label
  } catch {
    L ('WARN: CDP snapshot failed at ' + $label + ': ' + $_.Exception.Message)
    return $null
  }
}

function Test-CdpHasFocusFlag($snap) {
  if ($null -eq $snap) { return $false }
  if ($snap.hasFocus -eq $true) { return $true }
  try {
    if ([string]$snap.hasFocus -eq 'True') { return $true }
  } catch {}
  return $false
}

function Test-CdpEventType($snap, [string]$typeName, [long]$afterTs = 0) {
  if ($null -eq $snap -or $null -eq $snap.events) { return $false }
  foreach ($ev in @($snap.events)) {
    $tp = [string]$ev.type
    $ts = 0
    try { if ($ev.t) { $ts = [int64]$ev.t } } catch {}
    if ($tp -eq $typeName -and ($afterTs -le 0 -or $ts -ge $afterTs)) { return $true }
  }
  return $false
}

# -------------------- main --------------------
L '==== desktop_verify_r6 play phase ===='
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

$gameHwnd = Get-VerifyChromeHandle
if ($gameHwnd -eq [IntPtr]::Zero) {
  L 'STOP: verify Chrome handle missing at play start'
  Write-Fail 'NO_GAME_HWND'
  exit 21
}

if (-not (Restore-MaximizeIfNeeded $gameHwnd 'play_start')) {
  L 'STOP: could not get maximized 9:16 layout at play start; not probing a restored window'
  Write-Fail 'NOT_MAXIMIZED_AT_START'
  exit 23
}

Initialize-CdpForPlay
Get-CdpSnapSafe 'play_start_before_click' | Out-Null

$preClick = Join-Path $cap '01b_before_click.png'
$avgPre = Save-PrimaryShot $preClick
L ('shot_before_click_avg=' + $avgPre)
$win0 = Get-WindowLayout $gameHwnd
$script:layout = Get-LayoutFromShot $preClick $win0
L ('layout_before_click window=' + $win0.Left + ',' + $win0.Top + ',' + $win0.Right + ',' + $win0.Bottom + ' maximized=' + $win0.IsMaximized)

# Courtyard empty ground: historically (1919,1000) on canvas ~1369-2470 / 130-1440, i.e. fx=0.50 fy=0.664. Avoid top HUD.
$ptClick0 = Get-PointFromCanvas $script:layout.Canvas 0.50 0.664
$safeClick = Find-SafePoint $ptClick0.X $ptClick0.Y $win0 $script:layout.Canvas 'click'
if ($safeClick.Ok -ne $true) {
  L 'STOP: computed click point is not on the actual canvas / not a non-black sample; not sending input'
  Write-Fail 'CLICK_POINT_NOT_ON_CANVAS'
  exit 22
}
$clickX = [int]$safeClick.X
$clickY = [int]$safeClick.Y
L ('click_target_physical=' + $clickX + ',' + $clickY + ' (recomputed courtyard empty ground; not a reused r4 point unless layout matches)')

[NativePlayR6]::SetCursorPos($clickX, $clickY) | Out-Null
Start-Sleep -Milliseconds 40
[NativePlayR6]::mouse_event(0x0002, 0, 0, 0, [UIntPtr]::Zero)
Start-Sleep -Milliseconds 40
[NativePlayR6]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero)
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
if ($null -eq $pix) {
  L 'STOP: click sample is outside the primary screenshot'
  Write-Fail 'CLICK_SAMPLE_OUT_OF_SHOT'
  exit 22
}
$distBlack = Get-ColorDist $pix 23 26 27
$onCanvasX = Test-PointInRect $clickX $clickY $script:layout.Canvas 4
$onCanvasColor = ($distBlack -ge 30)
$onCanvas = ($onCanvasX -and $onCanvasColor)
L ('click_pixel=' + $clickX + ',' + $clickY + ' RGB=' + $pix.R + ',' + $pix.G + ',' + $pix.B)
L ('click_on_canvas_geom=' + $onCanvasX + ' color_not_black_margin=' + $onCanvasColor + ' dist_from_margin=' + $distBlack + ' on_canvas=' + $onCanvas)

$fg = Get-FgInfo
L ('fg_after_click pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)
$titleOk = ([string]$fg.Title -match '裂巷救援|127\.0\.0\.1|18066|18067|18068|18069|18070')
L ('address_or_title_still_loopback_or_game=' + $titleOk + ' title=' + $fg.Title)
$winAfterClick = Get-WindowLayout $gameHwnd
L ('window_after_click rect=' + $winAfterClick.Left + ',' + $winAfterClick.Top + ',' + $winAfterClick.Right + ',' + $winAfterClick.Bottom + ' maximized=' + $winAfterClick.IsMaximized)
$snapAfterClick = Get-CdpSnapSafe 'after_click'

if (-not $onCanvas) {
  L 'STOP: click did not land on the 9:16 canvas; not sending more input'
  Write-Fail 'CLICK_NOT_ON_CANVAS'
  exit 22
}

$rec = Join-Path $base 'scripts_r6\record_frames_r6.ps1'
$recOut = Join-Path $cap 'record_frames-stdout.txt'
$recErr = Join-Path $cap 'record_frames-stderr.txt'
$frameDir = Join-Path $cap 'frames_run2'
New-Item -ItemType Directory -Force -Path $frameDir | Out-Null
$recProc = Start-Process -FilePath 'powershell.exe' -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-File', $rec) -PassThru -WindowStyle Hidden -RedirectStandardOutput $recOut -RedirectStandardError $recErr
L ('gdi_recorder_pid=' + $recProc.Id)
Start-Sleep -Milliseconds 800

$aborted = $false
$probeMotion = $false
$walkMotion = $false
$swingMotion = $false
$focusSwitchDone = $false
$switchbackMaximized = $false
$validPointerLanded = $false
$snapAfterClick = $null
$snapDuringSwitch = $null
$snapAfterSwitchImmediate = $null
$snapAfterSwitchMax = $null
$snapAfterProbe = $null
$script:switchMethod = 'none'
$script:switchAwayOk = $false
$script:pageFocusCondition = $false
$script:switchAwayTs = 0
# do not reset cdpOk here; Initialize-CdpForPlay already ran
try {
  $script:switchMethod = 'none'
  $script:switchAwayOk = $false
  $script:pageFocusCondition = $false
  $script:switchAwayTs = 0
  $side = Get-SideWindowCandidate
  $gameHwnd = Get-VerifyChromeHandle
  if ($null -eq $side -or $side.Handle -eq [IntPtr]::Zero) {
    L 'STOP: no already-open secondary window found for title-bar click switch; not creating one, not typing'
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
    $tb = Get-TitleBarClickPoint $side
    L ('titlebar_click_point=' + $tb.X + ',' + $tb.Y + ' (real mouse; not SetForegroundWindow)')
    $script:switchAwayTs = [int64]([DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds())
    Click-ScreenPoint ([int]$tb.X) ([int]$tb.Y) 'switch_away_titlebar'
    Start-Sleep -Milliseconds 450
    $fgOnSide = Get-FgInfo
    L ('fg_after_titlebar_click pid=' + $fgOnSide.Pid + ' name=' + $fgOnSide.Name + ' title=' + $fgOnSide.Title + ' rect=' + $fgOnSide.Left + ',' + $fgOnSide.Top + ',' + $fgOnSide.Right + ',' + $fgOnSide.Bottom)
    $awayOk = $false
    if (($fgOnSide.Handle -eq $side.Handle) -or ($fgOnSide.Pid -eq $side.Pid) -or (([string]$fgOnSide.Title) -eq ([string]$side.Title) -and $side.Title)) {
      $awayOk = $true
      $script:switchMethod = 'title_bar_click'
    }
    if (-not $awayOk) {
      L 'title-bar click did not take system foreground; trying Alt+Tab once (still no ShowWindow, no typing)'
      Send-AltTab
      Start-Sleep -Milliseconds 450
      $fgOnSide = Get-FgInfo
      L ('fg_after_alttab pid=' + $fgOnSide.Pid + ' name=' + $fgOnSide.Name + ' title=' + $fgOnSide.Title + ' rect=' + $fgOnSide.Left + ',' + $fgOnSide.Top + ',' + $fgOnSide.Right + ',' + $fgOnSide.Bottom)
      $stillGame = $false
      if (Test-IsVerifyChromePid ([uint32]$fgOnSide.Pid)) { $stillGame = $true }
      if (-not $stillGame -and $fgOnSide.Handle -ne $gameHwnd) {
        $awayOk = $true
        $script:switchMethod = 'alt_tab'
      } else {
        L 'Alt+Tab still left the game in foreground (or failed); not stealing focus with SetForegroundWindow'
      }
    }
    $script:switchAwayOk = $awayOk
    L ('switch_away_ok=' + $awayOk + ' switch_method=' + $script:switchMethod)
    Save-PrimaryShot (Join-Path $cap '02b_during_focus_switch.png') | Out-Null
    Save-AllScreens '02b_during_switch_screens'
    $snapDuringSwitch = Get-CdpSnapSafe 'during_switch'
    if ((Get-LogonUICount) -gt 0) {
      L 'STOP: lock screen during focus switch; not unlocking, not sending more input'
      $script:abortReason = 'LOCK'
      $aborted = $true
    } elseif (-not $awayOk) {
      L 'STOP: could not move focus off the game window by title-bar click or Alt+Tab; not stealing focus with SetForegroundWindow; not probing as if a blur/focus cycle happened'
      $script:abortReason = 'SWITCH_AWAY_FAILED'
      $aborted = $true
    } else {
      $winMid = Get-WindowLayout $gameHwnd
      L ('rect_before_clickback=' + $winMid.Left + ',' + $winMid.Top + ',' + $winMid.Right + ',' + $winMid.Bottom + ' maximized=' + $winMid.IsMaximized)
      $tmpShot = Join-Path $cap '02b2_before_clickback.png'
      Save-PrimaryShot $tmpShot | Out-Null
      $layoutMid = Get-LayoutFromShot $tmpShot $winMid
      $ptBack = Get-PointFromCanvas $layoutMid.Canvas 0.50 0.664
      $safeBack = Find-SafePoint $ptBack.X $ptBack.Y $winMid $layoutMid.Canvas 'clickback'
      if ($safeBack.Ok -ne $true) {
        L 'STOP: recomputed click-back point is not on the actual canvas; not pressing, not stealing focus'
        $script:abortReason = 'CLICKBACK_POINT_NOT_ON_CANVAS'
        $aborted = $true
      } else {
        L ('clickback_canvas_point=' + $safeBack.X + ',' + $safeBack.Y + ' (real mouse click on canvas; not SetForegroundWindow)')
        Click-ScreenPoint ([int]$safeBack.X) ([int]$safeBack.Y) 'switchback_canvas'
        Start-Sleep -Milliseconds 500
        if ((Get-LogonUICount) -gt 0) {
          L 'STOP: lock screen after click-back; not unlocking, not sending more input'
          $script:abortReason = 'LOCK'
          $aborted = $true
        } else {
          $winBack0 = Get-WindowLayout $gameHwnd
          L ('rect_immediately_after_switchback=' + $winBack0.Left + ',' + $winBack0.Top + ',' + $winBack0.Right + ',' + $winBack0.Bottom + ' maximized=' + $winBack0.IsMaximized)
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
          $snapAfterSwitchImmediate = Get-CdpSnapSafe 'after_switchback'
          if (-not (Test-GameForeground)) {
            L 'STOP: after canvas click-back, verify Chrome is not foreground; not sending pointer, not stealing focus again'
            $script:abortReason = 'LOST_FG_AFTER_SWITCHBACK'
            $aborted = $true
          } elseif ($midX -lt 0) {
            L 'STOP: after switchback, foreground midX is on secondary; not sending pointer'
            $script:abortReason = 'FG_ON_SECONDARY_AFTER_SWITCHBACK'
            $aborted = $true
          } else {
            $maxOk = Restore-MaximizeIfNeeded $gameHwnd 'after_switchback'
            if (-not $maxOk) {
              L 'STOP: after switchback the window is not maximized, and SW_MAXIMIZE=3 did not restore the maximized 9:16 layout; not probing a 1280x720 restored window'
              $script:abortReason = 'NOT_MAXIMIZED_AFTER_SWITCHBACK'
              $aborted = $true
              $afterMaxFail = Join-Path $cap '02d_not_maximized_after_switchback.png'
              Save-PrimaryShot $afterMaxFail | Out-Null
              Save-TopCrop $afterMaxFail (Join-Path $cap '02d_not_maximized_topbar.png') 140
            } else {
              $switchbackMaximized = $true
              Start-Sleep -Milliseconds 400
              $afterMax = Join-Path $cap '02d_after_switchback_maximized.png'
              $avgMax = Save-PrimaryShot $afterMax
              L ('shot_after_switchback_maximized_avg=' + $avgMax)
              Save-TopCrop $afterMax (Join-Path $cap '02d_after_switchback_maximized_topbar.png') 140
              $winBack = Get-WindowLayout $gameHwnd
              $script:layout = Get-LayoutFromShot $afterMax $winBack
              L ('layout_recomputed_after_switchback window=' + $winBack.Left + ',' + $winBack.Top + ',' + $winBack.Right + ',' + $winBack.Bottom + ' maximized=' + $winBack.IsMaximized + ' canvas=' + $script:layout.Canvas.Left + ',' + $script:layout.Canvas.Top + ',' + $script:layout.Canvas.Right + ',' + $script:layout.Canvas.Bottom + ' swing_split_x=' + $script:layout.SwingSplitX)
              $fgBack2 = Get-FgInfo
              L ('fg_after_maximize_confirm pid=' + $fgBack2.Pid + ' name=' + $fgBack2.Name + ' title=' + $fgBack2.Title)
              $snapAfterSwitchMax = Get-CdpSnapSafe 'after_switchback_maximized'
              if (-not (Test-GameForeground)) {
                L 'STOP: lost foreground after maximize confirm; not sending pointer, not stealing focus again'
                $script:abortReason = 'LOST_FG_AFTER_SWITCHBACK'
                $aborted = $true
              } else {
                $focusSwitchDone = $true
                L ('focus_switch_completed_verified_maximized_layout_recomputed method=' + $script:switchMethod)
              }
            }
          }
        }
      }
    }
  }

  $beforePointer = Join-Path $cap '03_before_pointer.png'
  if ($aborted -ne $true) {
    $avgB = Save-PrimaryShot $beforePointer
    L ('shot_before_pointer_avg=' + $avgB)
  }

  $walkFrom = $null
  $walkTo = $null
  $swingPt = $null
  $rbuttonPt = $null
  $circlePt = $null
  $circleR = 0

  if ($aborted -ne $true) {
    $cv = $script:layout.Canvas
    $wn = $script:layout.Win
    $pW0 = Get-PointFromCanvas $cv 0.50 0.740
    $pW1 = Get-PointFromCanvas $cv 0.50 0.511
    $safeW0 = Find-SafePoint $pW0.X $pW0.Y $wn $cv 'walk_from'
    $safeW1 = Find-SafePoint $pW1.X $pW1.Y $wn $cv 'walk_to'
    if ($safeW0.Ok -ne $true -or $safeW1.Ok -ne $true) {
      $script:abortReason = 'walk_points_not_on_canvas'
      L 'ABORT: recomputed walk points are not on the actual canvas; not pressing'
      $aborted = $true
    } else {
      $walkFrom = $safeW0
      $walkTo = $safeW1
      L ('walk_points_recomputed from=' + $walkFrom.X + ',' + $walkFrom.Y + ' to=' + $walkTo.X + ',' + $walkTo.Y + ' (not reused 1919,1100 / 1919,800 unless this layout coincides)')
    }
  }

  if ($aborted -ne $true) {
    L 'phase=walk_probe_joystick_drag'
    $heldWalk = Hold-PointerSafe ([int]$walkFrom.X) ([int]$walkFrom.Y) ([int]$walkTo.X) ([int]$walkTo.Y) 2500 1 (Join-Path $cap '03a_walk_probe_mid.png')
    if ($heldWalk -ne $true) {
      L 'walk probe aborted; stopping now, not empty-running later stages'
      $aborted = $true
    } else {
      $validPointerLanded = $true
      $walkEnd = Join-Path $cap '03b_walk_probe_end.png'
      $avgW = Save-PrimaryShot $walkEnd
      L ('shot_walk_probe_end_avg=' + $avgW)
      Save-ClickCrop $walkEnd (Join-Path $cap '03b_walk_probe_end_crop.png') ([int]$walkFrom.X) ([int](($walkFrom.Y + $walkTo.Y)/2)) 260
      $motW = Get-CanvasMotion $beforePointer $walkEnd $script:layout.Canvas
      $walkMotion = Test-MotionResult $motW 'walk_probe_motion'
      L ('walk_probe_motion=' + $walkMotion)
    }
  }

  $beforeSwing = Join-Path $cap '04_before_swing.png'
  if ($aborted -ne $true) {
    $avgS0 = Save-PrimaryShot $beforeSwing
    L ('shot_before_swing_avg=' + $avgS0)
    $cv = $script:layout.Canvas
    $wn = $script:layout.Win
    $pS = Get-PointFromCanvas $cv 0.755 0.588
    $safeS = Find-SafePoint $pS.X $pS.Y $wn $cv 'swing_right43'
    if ($safeS.Ok -ne $true) {
      $script:abortReason = 'swing_point_not_on_canvas'
      L 'ABORT: recomputed swing point is not on the actual canvas; not pressing'
      $aborted = $true
    } else {
      $swingPt = $safeS
      L ('swing_point_recomputed=' + $swingPt.X + ',' + $swingPt.Y + ' (right ~43% empty area; not reused 2200,900 unless this layout coincides)')
    }
  }

  if ($aborted -ne $true) {
    L 'phase=swing_probe_right43_hold'
    $heldSwing = Hold-PointerSafe ([int]$swingPt.X) ([int]$swingPt.Y) ([int]$swingPt.X) ([int]$swingPt.Y) 2500 1 (Join-Path $cap '04a_swing_probe_mid.png')
    if ($heldSwing -ne $true) {
      L 'swing probe aborted; stopping now, not empty-running later stages'
      $aborted = $true
    } else {
      $validPointerLanded = $true
      $swingEnd = Join-Path $cap '04b_swing_probe_end.png'
      $avgS = Save-PrimaryShot $swingEnd
      L ('shot_swing_probe_end_avg=' + $avgS)
      Save-ClickCrop $swingEnd (Join-Path $cap '04b_swing_probe_end_crop.png') ([int]$swingPt.X) ([int]$swingPt.Y) 260
      $motS = Get-CanvasMotion $beforeSwing $swingEnd $script:layout.Canvas
      $swingMotion = Test-MotionResult $motS 'swing_probe_right43_motion'
      L ('swing_probe_right43_motion=' + $swingMotion)
    }
  }

  if ($aborted -ne $true -and $swingMotion -ne $true) {
    L 'phase=swing_probe_rightbutton_hold'
    $cv = $script:layout.Canvas
    $wn = $script:layout.Win
    $pR = Get-PointFromCanvas $cv 0.664 0.626
    $safeR = Find-SafePoint $pR.X $pR.Y $wn $cv 'swing_rbutton'
    $beforeRB = Join-Path $cap '04c_before_rbutton.png'
    Save-PrimaryShot $beforeRB | Out-Null
    if ($safeR.Ok -ne $true) {
      L 'right-button swing point not safe; skipping this alternate probe only, not treating as motion'
    } else {
      $rbuttonPt = $safeR
      L ('rbutton_point_recomputed=' + $rbuttonPt.X + ',' + $rbuttonPt.Y)
      $heldRB = Hold-PointerSafe ([int]$rbuttonPt.X) ([int]$rbuttonPt.Y) ([int]$rbuttonPt.X) ([int]$rbuttonPt.Y) 2500 2 (Join-Path $cap '04d_swing_rbutton_mid.png')
      if ($heldRB -ne $true) {
        L 'right-button swing probe aborted; stopping now, not empty-running later stages'
        $aborted = $true
      } else {
        $validPointerLanded = $true
        $rbEnd = Join-Path $cap '04e_swing_rbutton_end.png'
        Save-PrimaryShot $rbEnd | Out-Null
        Save-ClickCrop $rbEnd (Join-Path $cap '04e_swing_rbutton_end_crop.png') ([int]$rbuttonPt.X) ([int]$rbuttonPt.Y) 260
        $motR = Get-CanvasMotion $beforeRB $rbEnd $script:layout.Canvas
        $rbMotion = Test-MotionResult $motR 'swing_probe_rbutton_motion'
        if ($rbMotion -eq $true) { $swingMotion = $true }
        L ('swing_probe_rbutton_motion=' + $rbMotion)
      }
    }
  }

  if ($aborted -ne $true) {
    $probeMotion = [bool]($walkMotion -eq $true -or $swingMotion -eq $true)
    $snapAfterProbe = Get-CdpSnapSafe 'after_pointer_probes'
    $hasFocusNow = Test-CdpHasFocusFlag $snapAfterProbe
    $hasFocusSwitch = (Test-CdpHasFocusFlag $snapAfterSwitchMax) -or (Test-CdpHasFocusFlag $snapAfterSwitchImmediate)
    $gotWindowFocus = (Test-CdpEventType $snapAfterProbe 'window.focus' $script:switchAwayTs) -or (Test-CdpEventType $snapAfterSwitchMax 'window.focus' $script:switchAwayTs) -or (Test-CdpEventType $snapAfterSwitchImmediate 'window.focus' $script:switchAwayTs)
    $gotWindowBlur = (Test-CdpEventType $snapAfterProbe 'window.blur' $script:switchAwayTs) -or (Test-CdpEventType $snapDuringSwitch 'window.blur' $script:switchAwayTs)
    $gotPointer = Test-CdpEventType $snapAfterProbe 'canvas.pointerdown' 0
    $script:pageFocusCondition = [bool]($switchbackMaximized -and $validPointerLanded -and $gotPointer -and ($hasFocusNow -or $hasFocusSwitch -or $gotWindowFocus))
    L ('cdp_after_probe hasFocus=' + $(if ($snapAfterProbe) { $snapAfterProbe.hasFocus } else { 'n/a' }) + ' hidden=' + $(if ($snapAfterProbe) { $snapAfterProbe.hidden } else { 'n/a' }) + ' ready=' + $(if ($snapAfterProbe) { $snapAfterProbe.ready } else { 'n/a' }))
    L ('page_focus_condition=' + $script:pageFocusCondition + ' hasFocusNow=' + $hasFocusNow + ' hasFocusAfterSwitch=' + $hasFocusSwitch + ' window.focus_seen=' + $gotWindowFocus + ' window.blur_seen=' + $gotWindowBlur + ' canvas.pointerdown_seen=' + $gotPointer)
    L ('probe_motion=' + $probeMotion + ' walk=' + $walkMotion + ' swing=' + $swingMotion + ' valid_pointer_landed=' + $validPointerLanded + ' switchback_maximized=' + $switchbackMaximized)
    if ($probeMotion -ne $true) {
      if ($script:pageFocusCondition -eq $true) {
        $script:abortReason = 'NO_RESPONSE_AFTER_POINTER_PROBE'
        L 'probe_result=NO_MOTION after maximized switch-back, in-page focus (hasFocus or window.focus) and canvas pointerdown; stopping now, not empty-running turn/walk-north/break-wall/enter-room'
      } else {
        $script:abortReason = 'NO_RESPONSE_PAGE_FOCUS_NOT_CONFIRMED'
        L 'probe_result=NO_MOTION, but in-page focus condition was not confirmed (hasFocus/window.focus missing or no canvas pointerdown or not maximized); stopping now, not empty-running later stages, not claiming the frozen-sim hypothesis was fully tested'
      }
      $aborted = $true
    } else {
      L 'probe_result=MOTION_DETECTED; continuing full four-point pointer sequence'
    }
  } else {
    L ('aborted_before_or_during_probe reason=' + $script:abortReason + ' valid_pointer_landed=' + $validPointerLanded + ' switchback_maximized=' + $switchbackMaximized)
    L 'not writing MOTION_DETECTED; not empty-running later stages'
  }

  if ($probeMotion -eq $true -and $aborted -ne $true) {
    $cv = $script:layout.Canvas
    $wn = $script:layout.Win
    $pC = Get-PointFromCanvas $cv 0.30 0.702
    $safeC = Find-SafePoint $pC.X $pC.Y $wn $cv 'circle_center'
    $circleR = [int][Math]::Round($cv.Width * 0.136)
    if ($circleR -lt 40) { $circleR = 40 }
    if ($safeC.Ok -eq $true) {
      $circlePt = $safeC
      L 'phase=spawn_spin_joystick_circle'
      $heldC = Hold-JoystickCircle ([int]$circlePt.X) ([int]$circlePt.Y) $circleR 8000 2 (Join-Path $cap '05_spawn_spin.png')
      if ($heldC -ne $true) { $aborted = $true }
    } else {
      L 'circle center not safe; skipping spawn spin but continuing walk/swing if still in foreground'
    }
    if ($aborted -ne $true) {
      $avg = Save-PrimaryShot (Join-Path $cap '05b_spawn_spin_end.png')
      L ('shot05b_avg=' + $avg)
    }
    if ($aborted -ne $true) {
      L 'phase=walk_north_to_afront'
      $heldN1 = Hold-PointerSafe ([int]$walkFrom.X) ([int]$walkFrom.Y) ([int]$walkTo.X) ([int]$walkTo.Y) 2800 1 (Join-Path $cap '06_walk_north.png')
      if ($heldN1 -ne $true) { $aborted = $true }
    }
    if ($aborted -ne $true) {
      $heldN2 = Hold-PointerSafe ([int]$walkFrom.X) ([int]$walkFrom.Y) ([int]$walkTo.X) ([int]$walkTo.Y) 2800 1 (Join-Path $cap '06b_walk_north_2.png')
      if ($heldN2 -ne $true) { $aborted = $true }
    }
    if ($aborted -ne $true) {
      $avg = Save-PrimaryShot (Join-Path $cap '07_at_afront.png')
      L ('shot07_avg=' + $avg)
    }
    if ($aborted -ne $true) {
      L 'phase=afront_swing_right43'
      $heldS2 = Hold-PointerSafe ([int]$swingPt.X) ([int]$swingPt.Y) ([int]$swingPt.X) ([int]$swingPt.Y) 8000 1 (Join-Path $cap '08_afront_swing.png')
      if ($heldS2 -ne $true) { $aborted = $true }
    }
    if ($aborted -ne $true) {
      L 'phase=afront_walk_and_swing'
      $pIn = Get-PointFromCanvas $script:layout.Canvas 0.50 0.496
      $safeIn = Find-SafePoint $pIn.X $pIn.Y $script:layout.Win $script:layout.Canvas 'walk_press_in'
      $toInX = [int]$walkTo.X
      $toInY = [int]$walkTo.Y
      if ($safeIn.Ok -eq $true) { $toInX = [int]$safeIn.X; $toInY = [int]$safeIn.Y }
      $heldIn = Hold-PointerSafe ([int]$walkFrom.X) ([int]$walkFrom.Y) $toInX $toInY 2000 1 (Join-Path $cap '08b_press_in.png')
      if ($heldIn -ne $true) { $aborted = $true }
    }
    if ($aborted -ne $true) {
      $heldS3 = Hold-PointerSafe ([int]$swingPt.X) ([int]$swingPt.Y) ([int]$swingPt.X) ([int]$swingPt.Y) 8000 1 (Join-Path $cap '09_after_hits.png')
      if ($heldS3 -ne $true) { $aborted = $true }
    }
    if ($aborted -ne $true) {
      L 'phase=walk_into_room'
      $pIn2 = Get-PointFromCanvas $script:layout.Canvas 0.50 0.496
      $safeIn2 = Find-SafePoint $pIn2.X $pIn2.Y $script:layout.Win $script:layout.Canvas 'walk_into_room'
      $to2X = [int]$walkTo.X
      $to2Y = [int]$walkTo.Y
      if ($safeIn2.Ok -eq $true) { $to2X = [int]$safeIn2.X; $to2Y = [int]$safeIn2.Y }
      $heldRoom = Hold-PointerSafe ([int]$walkFrom.X) ([int]$walkFrom.Y) $to2X $to2Y 4000 1 (Join-Path $cap '10_walk_into_room.png')
      if ($heldRoom -ne $true) { $aborted = $true }
    }
    if ($aborted -ne $true) {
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

if ($aborted -eq $true) {
  L ('aborted=' + $script:abortReason)
  $avgA = Save-PrimaryShot (Join-Path $cap '99_aborted.png')
  L ('shot_abort_avg=' + $avgA)
  Save-AllScreens '99_aborted_screens'
} else {
  L 'play_sequence_completed_without_focus_loss'
  Save-AllScreens '12_final_screens'
}

L ('focus_switch_done=' + $focusSwitchDone)
L ('switch_method=' + $script:switchMethod)
L ('switch_away_ok=' + $script:switchAwayOk)
L ('switchback_maximized=' + $switchbackMaximized)
L ('valid_pointer_landed=' + $validPointerLanded)
L ('walk_probe_motion=' + $walkMotion)
L ('swing_probe_motion=' + $swingMotion)
L ('probe_motion=' + $probeMotion)
L ('page_focus_condition=' + $script:pageFocusCondition)
Get-CdpSnapSafe 'final' | Out-Null
try { Close-CdpSession } catch {}

L 'waiting for GDI frame recorder to finish'
if ($recProc) {
  try { $recProc.WaitForExit(20000) | Out-Null } catch {}
  if (-not $recProc.HasExited) {
    L 'recorder still running after wait; leaving it (STOP_RECORD already written)'
    try { $recProc.WaitForExit(15000) | Out-Null } catch {}
  }
}
$n = 0
if (Test-Path -LiteralPath $frameDir) { $n = @(Get-ChildItem -LiteralPath $frameDir -File -Filter 'frame_*.jpg').Count }
L ('frame_count=' + $n)

L ('LogonUI_end=' + (Get-LogonUICount))
$fg = Get-FgInfo
L ('fg_end pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)
L ('probe_motion=' + $probeMotion)

try {
  $mine = @(Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r6*' })
  L ('verify_chrome_procs=' + $mine.Count)
  foreach ($p in $mine) {
    try { Stop-Process -Id $p.ProcessId -ErrorAction SilentlyContinue; L ('stopped_verify_chrome_pid=' + $p.ProcessId) } catch {}
  }
} catch { L ('chrome_stop_error=' + $_.Exception.Message) }
Start-Sleep -Milliseconds 400

try {
  $svcs = @(Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*serve_tmp_r6.ps1*' })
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
if ($aborted -eq $true) {
  $reasonText = $script:abortReason
  if ([string]::IsNullOrWhiteSpace($reasonText)) { $reasonText = 'UNKNOWN' }
  Write-Fail ('ABORTED:' + $reasonText)
  L ('PLAY_RESULT=ABORTED:' + $reasonText)
} else {
  Write-Fail 'RAN'
  L 'PLAY_RESULT=RAN'
}
L '==== desktop_verify_r6 play phase end ===='
