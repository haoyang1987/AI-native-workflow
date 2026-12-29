# 006 v1.3 desktop verify round 8 shared play library (functions only).
# Window switch still uses a real title-bar mouse click then a real click back on the game canvas.
# Do NOT use ShowWindow/SW_RESTORE to switch. Do not only SetForegroundWindow to a secondary window.
# After switch-back, canvas walk/swing probes use CDP Input.dispatchMouseEvent with CSS coordinates
# from #game.getBoundingClientRect() (not physical pixels divided by 150%).
# Do not use user32 mouse_event as the main path for canvas walk/swing probes.
# Confirm in-page pointerdown inside the #game CSS rect before judging walk/swing from pictures.
# If dispatchMouseEvent does not deliver pointerdown, try Input.dispatchTouchEvent; then scancode keyboard.
# If pointerdown WAS delivered and there is still no walk/swing, stop; do not also run the keyboard fallback.
# Abort means abort: never write MOTION_DETECTED or PLAY_RESULT=RAN on abort.
# If pointer would go outside the window, or foreground is lost: release, collect evidence, return. Do not steal focus back.
# Does not modify official zip or r1-r7 capture. Does not delete files.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-30\006_v1.3_effect_3_desktop_verify_company_r1'
$cap = Join-Path $base 'capture_r1'
$runLog = Join-Path $cap 'play.log'
$fgLog = Join-Path $cap 'fg_trace.log'
$script:layout = $null
$script:abortReason = $null
$script:cssRect = $null
$script:cssGeo = $null
$script:fallbackUsed = 'none'
$script:inputPath = 'none'
$script:pointerDownConfirmed = $false
$script:pointerDownDetail = ''

# Dot-source CDP helpers at SCRIPT scope (not inside a function), so Save-CdpSnapshot stays visible.
. (Join-Path $base 'scripts_r1\cdp_r1.ps1')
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
public class NativePlayR8 {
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
  $h = [NativePlayR8]::GetForegroundWindow()
  $sb = New-Object System.Text.StringBuilder 512
  [void][NativePlayR8]::GetWindowText($h, $sb, 512)
  $procId = [uint32]0
  [void][NativePlayR8]::GetWindowThreadProcessId($h, [ref]$procId)
  $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
  $r = New-Object NativePlayR8+RECT
  [void][NativePlayR8]::GetWindowRect($h, [ref]$r)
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
  if ($p -and $p.CommandLine -and $p.CommandLine -like '*chrome_profile_company_r1*') { return $true }
  return $false
}

function Get-VerifyChromeHandle {
  $ids = @(Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*chrome_profile_company_r1*' } |
    ForEach-Object { $_.ProcessId })
  foreach ($id in $ids) {
    $proc = Get-Process -Id $id -ErrorAction SilentlyContinue
    if ($proc -and $proc.MainWindowHandle -ne [IntPtr]::Zero) { return $proc.MainWindowHandle }
  }
  return [IntPtr]::Zero
}

function Get-WindowLayout([IntPtr]$hwnd) {
  $r = New-Object NativePlayR8+RECT
  [void][NativePlayR8]::GetWindowRect($hwnd, [ref]$r)
  $zoomed = $false
  $iconic = $false
  if ($hwnd -ne [IntPtr]::Zero) {
    $zoomed = [NativePlayR8]::IsZoomed($hwnd)
    $iconic = [NativePlayR8]::IsIconic($hwnd)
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
  $hwnd = Get-VerifyChromeHandle
  if ($hwnd -eq [IntPtr]::Zero) {
    FL 'fg verify chrome hwnd missing'
    return $false
  }
  $lay = Get-WindowLayout $hwnd
  if ($lay.IsIconic) { FL 'fg iconic'; return $false }
  $midX = [int](($lay.Left + $lay.Right) / 2)
  if ($midX -lt 0) { FL 'fg midX off primary'; return $false }
  $fg = Get-FgInfo
  $ok = $false
  if ($fg.Name -eq 'chrome' -and (Test-IsVerifyChromePid $fg.Pid)) {
    $ok = $true
  } elseif ($fg.Handle -eq [IntPtr]::Zero -or [int64]$fg.Pid -eq 0) {
    $vis = $true
    if ($script:cdpOk -eq $true) {
      try {
        $ev = Invoke-CdpEvaluate 'JSON.stringify({hidden:document.hidden,vis:document.visibilityState,hasFocus:document.hasFocus(),ready:document.documentElement.dataset.ready||""})'
        $txt = [string]$ev.Value
        FL ('cdp_vis=' + $txt)
        if ($txt) {
          $j = $txt | ConvertFrom-Json
          if ($j.hidden -eq $true -or $j.hasFocus -eq $false) { $vis = $false }
        }
      } catch {
        FL ('cdp_vis_fail=' + $_.Exception.Message)
      }
    }
    $ok = [bool]$vis -and [bool]$lay.IsMaximized
  }
  FL ('fg name=' + $fg.Name + ' pid=' + $fg.Pid + ' hwnd=' + $hwnd + ' zoomed=' + $lay.IsMaximized + ' midX=' + $midX + ' ok=' + $ok)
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

function Save-CdpPagePng([string]$path) {
  if ($script:cdpOk -ne $true) { throw 'Save-CdpPagePng: cdp not connected' }
  $raw = Invoke-CdpRaw 'Page.captureScreenshot' @{ format = 'png'; fromSurface = $true } 20000
  $obj = $raw | ConvertFrom-Json
  if (-not $obj.result -or -not $obj.result.data) { throw 'captureScreenshot empty' }
  $bytes = [Convert]::FromBase64String($obj.result.data)
  $dir = Split-Path -Parent $path
  if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
  [IO.File]::WriteAllBytes($path, $bytes)
  return $bytes.Length
}

function Save-PrimaryShot([string]$path) {
  $len = Save-CdpPagePng $path
  $bmp = Open-BitmapUnlocked $path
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
  $bmp.Dispose()
  L ('cdp_shot=' + $path + ' bytes=' + $len + ' avg=' + $avg)
  return $avg
}

function Save-AllScreens([string]$prefix) {
  $path = Join-Path $cap ($prefix + '_0_viewport.png')
  [void](Save-PrimaryShot $path)
  L ('saved_viewport=' + $path)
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
  $stop = Join-Path $cap 'STOP_RECORD_R1.txt'
  if (-not (Test-Path -LiteralPath $stop)) {
    'stop' | Set-Content -LiteralPath $stop -Encoding UTF8
  }
}

function Release-MouseButtons {
  try { [NativePlayR8]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero) } catch {}
  try { [NativePlayR8]::mouse_event(0x0010, 0, 0, 0, [UIntPtr]::Zero) } catch {}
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
  [NativePlayR8]::keybd_event($vk, $scan, 0, [UIntPtr]::Zero)
}
function Key-Up([byte]$vk) {
  $scan = Get-Scan $vk
  [NativePlayR8]::keybd_event($vk, $scan, 2, [UIntPtr]::Zero)
}
function Release-AllKeys {
  foreach ($vk in [byte[]](0x57,0x41,0x53,0x44,0x20,0x26,0x25,0x27,0x28)) { try { Key-Up $vk } catch {} }
}

function Get-SideWindowCandidate {
  $list = @()
  $procs = Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne [IntPtr]::Zero }
  foreach ($p in $procs) {
    if (Test-IsVerifyChromePid ([uint32]$p.Id)) { continue }
    $r = New-Object NativePlayR8+RECT
    [void][NativePlayR8]::GetWindowRect($p.MainWindowHandle, [ref]$r)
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
  $fg = [NativePlayR8]::GetForegroundWindow()
  $fgPid = [uint32]0
  $fgTid = [NativePlayR8]::GetWindowThreadProcessId($fg, [ref]$fgPid)
  $curTid = [NativePlayR8]::GetCurrentThreadId()
  $targetPid = [uint32]0
  $targetTid = [NativePlayR8]::GetWindowThreadProcessId($hwnd, [ref]$targetPid)
  $attachedFg = $false
  $attachedTarget = $false
  try {
    if ($fgTid -ne 0 -and $fgTid -ne $curTid) {
      $attachedFg = [NativePlayR8]::AttachThreadInput($curTid, $fgTid, $true)
    }
    if ($targetTid -ne 0 -and $targetTid -ne $curTid -and $targetTid -ne $fgTid) {
      $attachedTarget = [NativePlayR8]::AttachThreadInput($curTid, $targetTid, $true)
    }
    [void][NativePlayR8]::BringWindowToTop($hwnd)
    $ok = [NativePlayR8]::SetForegroundWindow($hwnd)
    return [bool]$ok
  } finally {
    if ($attachedTarget) { [void][NativePlayR8]::AttachThreadInput($curTid, $targetTid, $false) }
    if ($attachedFg) { [void][NativePlayR8]::AttachThreadInput($curTid, $fgTid, $false) }
  }
}

function Restore-MaximizeIfNeeded([IntPtr]$hwnd, [string]$label) {
  $win = Get-WindowLayout $hwnd
  L ($label + ' rect=' + $win.Left + ',' + $win.Top + ',' + $win.Right + ',' + $win.Bottom + ' w=' + $win.Width + ' h=' + $win.Height + ' is_maximized=' + $win.IsMaximized + ' is_iconic=' + $win.IsIconic)
  if ($win.IsMaximized) { return $true }
  L ($label + ' window not maximized; applying SW_MAXIMIZE=3 only (not SW_RESTORE)')
  [void][NativePlayR8]::ShowWindow($hwnd, 3)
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
  [NativePlayR8]::SetCursorPos($x0, $y0) | Out-Null
  Start-Sleep -Milliseconds 40
  [NativePlayR8]::mouse_event($down, 0, 0, 0, [UIntPtr]::Zero)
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
    [NativePlayR8]::SetCursorPos($x, $y) | Out-Null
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
    [NativePlayR8]::SetCursorPos($x1, $y1) | Out-Null
    Start-Sleep -Milliseconds 80
  }
  [NativePlayR8]::mouse_event($up, 0, 0, 0, [UIntPtr]::Zero)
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
  [NativePlayR8]::SetCursorPos($x0, $y0) | Out-Null
  Start-Sleep -Milliseconds 40
  [NativePlayR8]::mouse_event(0x0002, 0, 0, 0, [UIntPtr]::Zero)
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
    [NativePlayR8]::SetCursorPos($x, $y) | Out-Null
    if ($shot -and -not $shotDone -and $swCirc.Elapsed.TotalMilliseconds -ge ([Math]::Max(200, [int]($ms / 2)))) {
      $avg = Save-PrimaryShot $shot
      L ('shot=' + $shot + ' avg=' + $avg)
      $shotDone = $true
    }
    Start-Sleep -Milliseconds 30
  }
  [NativePlayR8]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero)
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
  [NativePlayR8]::SetCursorPos($x, $y) | Out-Null
  Start-Sleep -Milliseconds 60
  $c = Get-ScreenPixel $x $y
  if ($c) { L ($label + ' pre_click_sample RGB=' + $c.R + ',' + $c.G + ',' + $c.B) }
  [NativePlayR8]::mouse_event(0x0002, 0, 0, 0, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 50
  [NativePlayR8]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 80
}

function Send-AltTab {
  L 'sending Alt+Tab (no ShowWindow, no typing into the other window)'
  [NativePlayR8]::keybd_event(0x12, 0x38, 0, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 40
  [NativePlayR8]::keybd_event(0x09, 0x0F, 0, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 50
  [NativePlayR8]::keybd_event(0x09, 0x0F, 2, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 40
  [NativePlayR8]::keybd_event(0x12, 0x38, 2, [UIntPtr]::Zero)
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
    if ($dbg -le 0) { $dbg = 9222; L 'cdp_play_debug_port defaulted to 9222' }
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


function Get-GeoSafe([string]$label) {
  if ($script:cdpOk -ne $true) {
    L ('cdp_geometry_skipped=' + $label + ' (cdp not connected)')
    return $null
  }
  try {
    return Get-CdpGeometry $label
  } catch {
    L ('WARN: CDP geometry failed at ' + $label + ': ' + $_.Exception.Message)
    return $null
  }
}

function Set-ActiveCssRect($geo, [string]$label) {
  if ($geo -and $geo.cssRect) {
    $script:cssRect = $geo.cssRect
    $script:cssGeo = $geo
    L ($label + ' cssRect=' + $geo.cssRect.left + ',' + $geo.cssRect.top + ',' + $geo.cssRect.right + ',' + $geo.cssRect.bottom + ' w=' + $geo.cssRect.width + ' h=' + $geo.cssRect.height + ' dpr=' + $geo.devicePixelRatio)
    if ($geo.visualViewport) {
      L ($label + ' visualViewport offset=' + $geo.visualViewport.offsetLeft + ',' + $geo.visualViewport.offsetTop + ' size=' + $geo.visualViewport.width + 'x' + $geo.visualViewport.height + ' scale=' + $geo.visualViewport.scale)
    }
    return $true
  }
  L ($label + ' no cssRect from geometry')
  return $false
}

function Write-PointerHits($hits, [string]$label) {
  $n = 0
  if ($hits) { $n = @($hits).Count }
  L ($label + ' hit_count=' + $n)
  foreach ($h in @($hits)) {
    L ($label + ' type=' + $h.Type + ' target=' + $h.TargetId + '/' + $h.TargetTag + ' xy=' + $h.ClientX + ',' + $h.ClientY + ' button=' + $h.Button + ' inRect=' + $h.InRect + ' onGame=' + $h.OnGame + ' iso=' + $h.Iso)
  }
}

function Test-PointerDownInGame($snap, $rect, [string]$label) {
  $hits = Get-PointerHitsFromSnap $snap $rect 'pointerdown'
  Write-PointerHits $hits ($label + '.pointerdown')
  $ok = $false
  $detail = 'none'
  foreach ($h in @($hits)) {
    if ($h.InRect -eq $true) {
      $ok = $true
      $detail = ('type=' + $h.Type + ' target=' + $h.TargetId + '/' + $h.TargetTag + ' xy=' + $h.ClientX + ',' + $h.ClientY)
      break
    }
  }
  L ($label + ' pointerdown_in_game_rect=' + $ok + ' detail=' + $detail)
  if ($ok) {
    $script:pointerDownConfirmed = $true
    $script:pointerDownDetail = $detail
  }
  return [bool]$ok
}

function Test-AnyDownInGame($snap, $rect, [string]$label) {
  $kinds = @('pointerdown','mousedown','touchstart')
  $any = $false
  foreach ($kind in $kinds) {
    $hits = Get-PointerHitsFromSnap $snap $rect $kind
    Write-PointerHits $hits ($label + '.' + $kind)
    foreach ($h in @($hits)) {
      if ($h.InRect -eq $true) { $any = $true }
    }
  }
  L ($label + ' any_down_in_game_rect=' + $any)
  return [bool]$any
}

function Test-KeyEventSeen($snap, [string]$label) {
  $n = 0
  if ($snap -and $snap.events) {
    foreach ($ev in @($snap.events)) {
      $tp = [string]$ev.type
      if ($tp -match 'keydown|keyup') {
        $n++
        L ($label + ' ' + $tp + ' key=' + $ev.key + ' code=' + $ev.code + ' target=' + $ev.targetId + '/' + $ev.targetTag)
      }
    }
  }
  L ($label + ' key_event_count=' + $n)
  return [bool]($n -gt 0)
}

function Hold-CdpMouseSafe([double]$x0, [double]$y0, [double]$x1, [double]$y1, [int]$holdMs, [string]$button, [string]$shot) {
  $rect = $script:cssRect
  if ((Get-LogonUICount) -gt 0) {
    $script:abortReason = 'LOCK'
    L 'ABORT before CDP mouse: LogonUI; not unlocking, not sending input'
    return $false
  }
  if (-not (Test-GameForeground)) {
    $script:abortReason = 'lost_foreground_before_pointer'
    L ('ABORT before CDP mouse: ' + $script:abortReason)
    return $false
  }
  if ($null -eq $rect) {
    $script:abortReason = 'no_css_rect'
    L 'ABORT before CDP mouse: no #game CSS rect; not guessing physical/150%'
    return $false
  }
  $in0 = Test-CssPointInRect $x0 $y0 $rect 1
  $in1 = Test-CssPointInRect $x1 $y1 $rect 1
  L ('cdp_mouse_pre from=' + $x0 + ',' + $y0 + ' to=' + $x1 + ',' + $y1 + ' button=' + $button + ' from_in_css=' + $in0 + ' to_in_css=' + $in1)
  if (-not $in0 -or -not $in1) {
    $script:abortReason = 'pointer_outside_css_rect'
    L 'ABORT before CDP mouse: CSS point would be outside #game rect; not dispatching'
    return $false
  }
  $btnMask = 1
  if ($button -eq 'right') { $btnMask = 2 }
  L ('cdp_mouse_down button=' + $button + ' from=' + $x0 + ',' + $y0 + ' to=' + $x1 + ',' + $y1 + ' hold_ms=' + $holdMs)
  try {
    Invoke-CdpMouseEvent 'mousePressed' $x0 $y0 $button $btnMask 1 | Out-Null
  } catch {
    L ('ABORT: dispatchMouseEvent mousePressed failed: ' + $_.Exception.Message)
    $script:abortReason = 'cdp_mouse_pressed_failed'
    return $false
  }
  $steps = 16
  $ok = $true
  $moveMs = [Math]::Min(800, [Math]::Max(300, [int]($holdMs / 4)))
  for ($i = 1; $i -le $steps; $i++) {
    if ((Get-LogonUICount) -gt 0) {
      try { Invoke-CdpMouseEvent 'mouseReleased' $x1 $y1 $button 0 1 | Out-Null } catch {}
      $script:abortReason = 'LOCK'
      L 'ABORT during CDP mouse move: LogonUI; released; not unlocking'
      return $false
    }
    if (-not (Test-GameForeground)) {
      try { Invoke-CdpMouseEvent 'mouseReleased' $x1 $y1 $button 0 1 | Out-Null } catch {}
      $script:abortReason = 'lost_foreground'
      L 'ABORT during CDP mouse move: lost foreground; released; not stealing focus back'
      return $false
    }
    $x = $x0 + (($x1 - $x0) * $i / $steps)
    $y = $y0 + (($y1 - $y0) * $i / $steps)
    if (-not (Test-CssPointInRect $x $y $rect 1)) {
      try { Invoke-CdpMouseEvent 'mouseReleased' $x0 $y0 $button 0 1 | Out-Null } catch {}
      $script:abortReason = 'pointer_left_css_rect'
      L ('ABORT during CDP mouse move: CSS point ' + $x + ',' + $y + ' left #game rect; released')
      return $false
    }
    try {
      Invoke-CdpMouseEvent 'mouseMoved' $x $y 'none' $btnMask 0 | Out-Null
    } catch {
      L ('WARN: mouseMoved failed: ' + $_.Exception.Message)
    }
    Start-Sleep -Milliseconds ([int]($moveMs / $steps))
  }
  $swHold = [Diagnostics.Stopwatch]::StartNew()
  $shotDone = $false
  while ($swHold.Elapsed.TotalMilliseconds -lt $holdMs) {
    if ((Get-LogonUICount) -gt 0) {
      try { Invoke-CdpMouseEvent 'mouseReleased' $x1 $y1 $button 0 1 | Out-Null } catch {}
      $script:abortReason = 'LOCK'
      L 'ABORT during CDP mouse hold: LogonUI; released; not unlocking'
      $ok = $false
      break
    }
    if (-not (Test-GameForeground)) {
      try { Invoke-CdpMouseEvent 'mouseReleased' $x1 $y1 $button 0 1 | Out-Null } catch {}
      $script:abortReason = 'lost_foreground'
      L 'ABORT during CDP mouse hold: lost foreground; released; not stealing focus back'
      $ok = $false
      break
    }
    if ($shot -and -not $shotDone -and $swHold.Elapsed.TotalMilliseconds -ge ([Math]::Max(200, [int]($holdMs / 2)))) {
      $avg = Save-PrimaryShot $shot
      L ('shot=' + $shot + ' avg=' + $avg)
      $shotDone = $true
    }
    try { Invoke-CdpMouseEvent 'mouseMoved' $x1 $y1 'none' $btnMask 0 | Out-Null } catch {}
    Start-Sleep -Milliseconds 80
  }
  try { Invoke-CdpMouseEvent 'mouseReleased' $x1 $y1 $button 0 1 | Out-Null } catch {}
  if ($ok -and $shot -and -not $shotDone) {
    $avg = Save-PrimaryShot $shot
    L ('shot=' + $shot + ' avg=' + $avg)
  }
  Start-Sleep -Milliseconds 80
  $script:inputPath = ('cdp_mouse_' + $button)
  return [bool]$ok
}

function Hold-CdpTouchSafe([double]$x0, [double]$y0, [double]$x1, [double]$y1, [int]$holdMs, [string]$shot) {
  $rect = $script:cssRect
  if ((Get-LogonUICount) -gt 0) {
    $script:abortReason = 'LOCK'
    L 'ABORT before CDP touch: LogonUI'
    return $false
  }
  if (-not (Test-GameForeground)) {
    $script:abortReason = 'lost_foreground_before_pointer'
    L 'ABORT before CDP touch: lost foreground'
    return $false
  }
  if ($null -eq $rect) {
    $script:abortReason = 'no_css_rect'
    L 'ABORT before CDP touch: no #game CSS rect'
    return $false
  }
  $in0 = Test-CssPointInRect $x0 $y0 $rect 1
  $in1 = Test-CssPointInRect $x1 $y1 $rect 1
  L ('cdp_touch_pre from=' + $x0 + ',' + $y0 + ' to=' + $x1 + ',' + $y1 + ' from_in_css=' + $in0 + ' to_in_css=' + $in1)
  if (-not $in0 -or -not $in1) {
    $script:abortReason = 'pointer_outside_css_rect'
    L 'ABORT before CDP touch: CSS point outside #game rect'
    return $false
  }
  L ('cdp_touch_start from=' + $x0 + ',' + $y0 + ' to=' + $x1 + ',' + $y1 + ' hold_ms=' + $holdMs)
  try {
    $p0 = [pscustomobject]@{ X = $x0; Y = $y0; Id = 0 }
    Invoke-CdpTouchEvent 'touchStart' @($p0) | Out-Null
  } catch {
    L ('ABORT: dispatchTouchEvent touchStart failed: ' + $_.Exception.Message)
    $script:abortReason = 'cdp_touch_start_failed'
    return $false
  }
  $steps = 16
  $ok = $true
  $moveMs = [Math]::Min(800, [Math]::Max(300, [int]($holdMs / 4)))
  for ($i = 1; $i -le $steps; $i++) {
    if ((Get-LogonUICount) -gt 0 -or -not (Test-GameForeground)) {
      try { Invoke-CdpTouchEvent 'touchEnd' @() | Out-Null } catch {}
      $script:abortReason = $(if ((Get-LogonUICount) -gt 0) { 'LOCK' } else { 'lost_foreground' })
      L ('ABORT during CDP touch move: ' + $script:abortReason)
      return $false
    }
    $x = $x0 + (($x1 - $x0) * $i / $steps)
    $y = $y0 + (($y1 - $y0) * $i / $steps)
    if (-not (Test-CssPointInRect $x $y $rect 1)) {
      try { Invoke-CdpTouchEvent 'touchEnd' @() | Out-Null } catch {}
      $script:abortReason = 'pointer_left_css_rect'
      L 'ABORT during CDP touch move: left #game rect'
      return $false
    }
    try {
      $pm = [pscustomobject]@{ X = $x; Y = $y; Id = 0 }
      Invoke-CdpTouchEvent 'touchMove' @($pm) | Out-Null
    } catch {
      L ('WARN: touchMove failed: ' + $_.Exception.Message)
    }
    Start-Sleep -Milliseconds ([int]($moveMs / $steps))
  }
  $swHold = [Diagnostics.Stopwatch]::StartNew()
  $shotDone = $false
  while ($swHold.Elapsed.TotalMilliseconds -lt $holdMs) {
    if ((Get-LogonUICount) -gt 0 -or -not (Test-GameForeground)) {
      try { Invoke-CdpTouchEvent 'touchEnd' @() | Out-Null } catch {}
      $script:abortReason = $(if ((Get-LogonUICount) -gt 0) { 'LOCK' } else { 'lost_foreground' })
      L ('ABORT during CDP touch hold: ' + $script:abortReason)
      $ok = $false
      break
    }
    if ($shot -and -not $shotDone -and $swHold.Elapsed.TotalMilliseconds -ge ([Math]::Max(200, [int]($holdMs / 2)))) {
      $avg = Save-PrimaryShot $shot
      L ('shot=' + $shot + ' avg=' + $avg)
      $shotDone = $true
    }
    try {
      $ph = [pscustomobject]@{ X = $x1; Y = $y1; Id = 0 }
      Invoke-CdpTouchEvent 'touchMove' @($ph) | Out-Null
    } catch {}
    Start-Sleep -Milliseconds 80
  }
  try { Invoke-CdpTouchEvent 'touchEnd' @() | Out-Null } catch {}
  if ($ok -and $shot -and -not $shotDone) {
    $avg = Save-PrimaryShot $shot
    L ('shot=' + $shot + ' avg=' + $avg)
  }
  Start-Sleep -Milliseconds 80
  $script:inputPath = 'cdp_touch'
  return [bool]$ok
}

function Hold-CdpJoystickCircleCss([double]$cx, [double]$cy, [double]$radius, [int]$ms, [int]$turns, [string]$shot) {
  $rect = $script:cssRect
  if ((Get-LogonUICount) -gt 0) { $script:abortReason = 'LOCK'; L 'ABORT before CDP circle: LogonUI'; return $false }
  if (-not (Test-GameForeground)) { $script:abortReason = 'lost_foreground_before_pointer'; L 'ABORT before CDP circle: lost foreground'; return $false }
  if ($null -eq $rect) { $script:abortReason = 'no_css_rect'; L 'ABORT before CDP circle: no css rect'; return $false }
  $x0 = $cx + $radius
  $y0 = $cy
  if (-not (Test-CssPointInRect $cx $cy $rect 1) -or -not (Test-CssPointInRect $x0 $y0 $rect 1)) {
    $script:abortReason = 'pointer_outside_css_rect'
    L 'ABORT before CDP circle: center or start point outside #game CSS rect'
    return $false
  }
  L ('cdp_joystick_circle center=' + $cx + ',' + $cy + ' r=' + $radius + ' ms=' + $ms + ' turns=' + $turns)
  try { Invoke-CdpMouseEvent 'mousePressed' $x0 $y0 'left' 1 1 | Out-Null } catch { L ('circle press failed: ' + $_.Exception.Message); $script:abortReason = 'cdp_mouse_pressed_failed'; return $false }
  $swCirc = [Diagnostics.Stopwatch]::StartNew()
  $shotDone = $false
  $ok = $true
  $clampL = [double]$rect.left + 2
  $clampR = [double]$rect.right - 2
  $clampT = [double]$rect.top + 2
  $clampB = [double]$rect.bottom - 2
  $lastX = $x0; $lastY = $y0
  while ($swCirc.Elapsed.TotalMilliseconds -lt $ms) {
    if ((Get-LogonUICount) -gt 0 -or -not (Test-GameForeground)) {
      try { Invoke-CdpMouseEvent 'mouseReleased' $lastX $lastY 'left' 0 1 | Out-Null } catch {}
      $script:abortReason = $(if ((Get-LogonUICount) -gt 0) { 'LOCK' } else { 'lost_foreground' })
      L ('ABORT during CDP circle: ' + $script:abortReason)
      $ok = $false
      break
    }
    $frac = $swCirc.Elapsed.TotalMilliseconds / $ms
    $ang = 2.0 * [Math]::PI * $turns * $frac
    $x = [double]($cx + $radius * [Math]::Cos($ang))
    $y = [double]($cy + $radius * [Math]::Sin($ang))
    if ($x -lt $clampL) { $x = $clampL }
    if ($x -gt $clampR) { $x = $clampR }
    if ($y -lt $clampT) { $y = $clampT }
    if ($y -gt $clampB) { $y = $clampB }
    if (-not (Test-CssPointInRect $x $y $rect 0)) {
      try { Invoke-CdpMouseEvent 'mouseReleased' $lastX $lastY 'left' 0 1 | Out-Null } catch {}
      $script:abortReason = 'pointer_left_css_rect'
      L ('ABORT during CDP circle: point left #game rect')
      $ok = $false
      break
    }
    try { Invoke-CdpMouseEvent 'mouseMoved' $x $y 'none' 1 0 | Out-Null } catch {}
    $lastX = $x; $lastY = $y
    if ($shot -and -not $shotDone -and $swCirc.Elapsed.TotalMilliseconds -ge ([Math]::Max(200, [int]($ms / 2)))) {
      $avg = Save-PrimaryShot $shot
      L ('shot=' + $shot + ' avg=' + $avg)
      $shotDone = $true
    }
    Start-Sleep -Milliseconds 30
  }
  try { Invoke-CdpMouseEvent 'mouseReleased' $lastX $lastY 'left' 0 1 | Out-Null } catch {}
  if ($ok -and $shot -and -not $shotDone) {
    $avg = Save-PrimaryShot $shot
    L ('shot=' + $shot + ' avg=' + $avg)
  }
  Start-Sleep -Milliseconds 80
  return [bool]$ok
}

function Switch-ToEnglishIme {
  try {
    $cur = [System.Windows.Forms.InputLanguage]::CurrentInputLanguage
    L ('ime_before culture=' + $cur.Culture.Name + ' layout=' + $cur.LayoutName)
    $en = [System.Windows.Forms.InputLanguage]::FromCulture([Globalization.CultureInfo]::GetCultureInfo('en-US'))
    if ($en) {
      [System.Windows.Forms.InputLanguage]::CurrentInputLanguage = $en
    }
    $after = [System.Windows.Forms.InputLanguage]::CurrentInputLanguage
    L ('ime_after culture=' + $after.Culture.Name + ' layout=' + $after.LayoutName)
  } catch {
    L ('ime_switch_error=' + $_.Exception.Message)
  }
}

function Hold-KeySafe([byte]$vk, [int]$holdMs, [string]$shot, [string]$label) {
  if ((Get-LogonUICount) -gt 0) {
    $script:abortReason = 'LOCK'
    L ('ABORT before key ' + $label + ': LogonUI')
    return $false
  }
  if (-not (Test-GameForeground)) {
    $script:abortReason = 'lost_foreground_before_pointer'
    L ('ABORT before key ' + $label + ': lost foreground; not stealing focus, not typing into another window')
    return $false
  }
  L ($label + ' keydown vk=0x' + $vk.ToString('X2') + ' scan=' + (Get-Scan $vk) + ' hold_ms=' + $holdMs)
  Key-Down $vk
  $swKey = [Diagnostics.Stopwatch]::StartNew()
  $shotDone = $false
  $ok = $true
  while ($swKey.Elapsed.TotalMilliseconds -lt $holdMs) {
    if ((Get-LogonUICount) -gt 0 -or -not (Test-GameForeground)) {
      try { Key-Up $vk } catch {}
      $script:abortReason = $(if ((Get-LogonUICount) -gt 0) { 'LOCK' } else { 'lost_foreground' })
      L ('ABORT during key ' + $label + ': ' + $script:abortReason + '; key released; not stealing focus')
      $ok = $false
      break
    }
    if ($shot -and -not $shotDone -and $swKey.Elapsed.TotalMilliseconds -ge ([Math]::Max(200, [int]($holdMs / 2)))) {
      $avg = Save-PrimaryShot $shot
      L ('shot=' + $shot + ' avg=' + $avg)
      $shotDone = $true
    }
    Start-Sleep -Milliseconds 80
  }
  try { Key-Up $vk } catch {}
  if ($ok -and $shot -and -not $shotDone) {
    $avg = Save-PrimaryShot $shot
    L ('shot=' + $shot + ' avg=' + $avg)
  }
  Start-Sleep -Milliseconds 80
  $script:inputPath = ('scancode_key_0x' + $vk.ToString('X2'))
  return [bool]$ok
}
