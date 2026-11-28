# 006 v1.3 desktop verify round 2 START: preflight, temp server, real desktop Chrome.
# Does not modify official zip, freeze, CONFIG, or first-round capture.
# Does not delete files. Stops on lock screen or fullscreen app on the primary display.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$play = Join-Path $base 'work\006_v1.3_playable'
$cap = Join-Path $base 'capture_r2'
$profileDir = Join-Path $base 'chrome_profile_r2'
New-Item -ItemType Directory -Force -Path $cap | Out-Null
$runLog = Join-Path $cap 'start.log'
function L([string]$msg) {
  $line = '[{0}] {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff'), $msg
  Add-Content -LiteralPath $runLog -Value $line -Encoding UTF8
  Write-Output $line
}

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Text;
public class NativeStartR2 {
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr hWnd, StringBuilder text, int count);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint processId);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
  [DllImport("user32.dll")] public static extern bool MoveWindow(IntPtr hWnd, int X, int Y, int nWidth, int nHeight, bool bRepaint);
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int X, int Y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint dwFlags, int dx, int dy, uint dwData, UIntPtr dwExtraInfo);
  [DllImport("user32.dll")] public static extern int GetSystemMetrics(int n);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }
}
"@

function Get-LogonUICount {
  return @(Get-CimInstance Win32_Process -Filter "Name='LogonUI.exe'" -ErrorAction SilentlyContinue).Count
}

function Get-FgInfo {
  $h = [NativeStartR2]::GetForegroundWindow()
  $sb = New-Object System.Text.StringBuilder 512
  [void][NativeStartR2]::GetWindowText($h, $sb, 512)
  $procId = [uint32]0
  [void][NativeStartR2]::GetWindowThreadProcessId($h, [ref]$procId)
  $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
  $r = New-Object NativeStartR2+RECT
  [void][NativeStartR2]::GetWindowRect($h, [ref]$r)
  return [pscustomobject]@{
    Handle = $h
    Pid = $procId
    Name = $(if ($proc) { $proc.ProcessName } else { '' })
    Title = $sb.ToString()
    Left = $r.Left; Top = $r.Top; Right = $r.Right; Bottom = $r.Bottom
  }
}

function Get-WowCount {
  return @(Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match 'Wow|Warcraft' }).Count
}

function Test-IsVerifyChromePid([uint32]$procId) {
  $p = Get-CimInstance Win32_Process -Filter ("ProcessId=" + $procId) -ErrorAction SilentlyContinue
  if ($p -and $p.CommandLine -and $p.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r2*') { return $true }
  return $false
}

function Test-PrimaryOccupiedByOther($fg) {
  if ((Get-LogonUICount) -gt 0) { return 'LOCK' }
  if ((Get-WowCount) -gt 0) { return 'WOW' }
  $name = [string]$fg.Name
  $title = [string]$fg.Title
  if ($name -eq 'explorer' -or $title -eq 'Program Manager') { return $null }
  if ($name -eq 'powershell' -or $name -eq 'pwsh') { return $null }
  if ($name -eq 'chrome' -and (Test-IsVerifyChromePid $fg.Pid)) { return $null }
  # A non-desktop app is foreground. If it covers most of the primary screen, treat as occupied.
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $overlapW = [Math]::Max(0, [Math]::Min($fg.Right, $b.Right) - [Math]::Max($fg.Left, $b.Left))
  $overlapH = [Math]::Max(0, [Math]::Min($fg.Bottom, $b.Bottom) - [Math]::Max($fg.Top, $b.Top))
  $area = $b.Width * $b.Height
  $ov = $overlapW * $overlapH
  if ($area -gt 0 -and ($ov / $area) -ge 0.90) { return ('FULLSCREEN:' + $name + ':' + $title) }
  # Even if not literally fullscreen, any unexpected foreground on the primary is not "idle".
  if ($fg.Left -lt $b.Right -and $fg.Right -gt $b.Left) { return ('FOREGROUND:' + $name + ':' + $title) }
  return $null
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

function Write-Fail([string]$code) {
  $code | Set-Content -LiteralPath (Join-Path $cap 'START_RESULT.txt') -Encoding UTF8
}

L '==== desktop_verify_r2 start phase ===='
L ('host=' + $env:COMPUTERNAME)
L ('user=' + $env:USERNAME)
L ('time=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))

$logon = Get-LogonUICount
$fg = Get-FgInfo
L ('LogonUI_count=' + $logon)
L ('fg_pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)
L ('wow_procs=' + (Get-WowCount))
$busy = Test-PrimaryOccupiedByOther $fg
if ($logon -gt 0) {
  L 'STOP: lock screen detected at start'
  $avg = Save-PrimaryShot (Join-Path $cap '00_locked_or_start.png')
  L ('start_shot_avg=' + $avg)
  Write-Fail 'LOCKED'
  exit 10
}
if ($busy) {
  L ('STOP: primary not idle: ' + $busy)
  $avg = Save-PrimaryShot (Join-Path $cap '00_busy_or_start.png')
  L ('start_shot_avg=' + $avg)
  Save-AllScreens '00_busy_screens'
  Write-Fail ('BUSY:' + $busy)
  exit 10
}

$zip = Join-Path $base '006_v1.3_playable.zip'
$zh = (Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash.ToLowerInvariant()
$zlen = (Get-Item -LiteralPath $zip).Length
L ('zip_sha256=' + $zh)
L ('zip_length=' + $zlen)
if ($zh -ne 'fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712' -or $zlen -ne 6338422) {
  L 'STOP: official zip hash or size mismatch; will not proceed'
  Write-Fail 'ZIP_MISMATCH'
  exit 11
}

L ('work_copy_exists=' + (Test-Path -LiteralPath $play))
L ('index_exists=' + (Test-Path -LiteralPath (Join-Path $play 'index.html')))
if (-not (Test-Path -LiteralPath (Join-Path $play 'index.html'))) {
  L 'STOP: work copy missing'
  Write-Fail 'NO_WORK_COPY'
  exit 12
}

$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
if (-not (Test-Path -LiteralPath $chrome)) { L 'STOP: chrome missing'; Write-Fail 'NO_CHROME'; exit 13 }
$cver = (& $chrome --version 2>&1 | Out-String).Trim()
L ('chrome=' + $chrome + ' ' + $cver)

Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.Screen]::AllScreens | ForEach-Object {
  L ('screen=' + $_.DeviceName + ' bounds=' + $_.Bounds.ToString() + ' primary=' + $_.Primary)
}

$existing = Get-NetTCPConnection -LocalPort 18066 -ErrorAction SilentlyContinue
if ($existing) {
  L 'STOP: port 18066 already in use'
  $existing | ForEach-Object { L ('port_owner=' + $_.OwningProcess + ' state=' + $_.State) }
  Write-Fail 'PORT_BUSY'
  exit 14
}

$serve = Join-Path $base 'serve_tmp_r2.ps1'
$statusPath = Join-Path $cap 'server-status.json'
$serverOut = Join-Path $cap 'server-stdout.txt'
$serverErr = Join-Path $cap 'server-stderr.txt'
$serverProc = Start-Process -FilePath 'powershell.exe' -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-File', $serve) -PassThru -WindowStyle Hidden -RedirectStandardOutput $serverOut -RedirectStandardError $serverErr
L ('server_pid=' + $serverProc.Id)
$ready = $false
for ($i = 0; $i -lt 40; $i++) {
  Start-Sleep -Milliseconds 250
  if (Test-Path -LiteralPath $statusPath) { $ready = $true; break }
}
if (-not $ready) {
  L 'STOP: server status file not written'
  Write-Fail 'SERVER_FAIL'
  exit 15
}
$status = Get-Content -LiteralPath $statusPath -Raw -Encoding UTF8 | ConvertFrom-Json
$url = [string]$status.url
$port = [string]$status.port
L ('url=' + $url + ' port=' + $port)
if ($url -notmatch '127\.0\.0\.1:18066') {
  L 'STOP: unexpected url'
  Write-Fail 'BAD_URL'
  exit 15
}
try {
  $wc = New-Object System.Net.WebClient
  $pageHtml = $wc.DownloadString($url)
  L ('http_root_len=' + $pageHtml.Length)
  if ($pageHtml -notmatch '裂巷救援') { L 'WARN: index html unexpected' }
} catch {
  L ('STOP: http fetch failed: ' + $_.Exception.Message)
  Write-Fail 'SERVER_HTTP_FAIL'
  exit 15
}

$avg0 = Save-PrimaryShot (Join-Path $cap '00_desktop_before_chrome.png')
L ('shot00_avg=' + $avg0)
Save-AllScreens '00_before_screens'
if ((Get-LogonUICount) -gt 0 -or $avg0 -lt 2) {
  L 'STOP: lock or black screen before chrome'
  Write-Fail 'LOCKED_OR_BLACK'
  exit 16
}
$fg = Get-FgInfo
$busy = Test-PrimaryOccupiedByOther $fg
if ($busy) {
  L ('STOP: primary became busy before chrome: ' + $busy)
  Write-Fail ('BUSY:' + $busy)
  exit 16
}

New-Item -ItemType Directory -Force -Path $profileDir | Out-Null
$chromeArgs = @(
  "--user-data-dir=$profileDir",
  '--no-first-run',
  '--no-default-browser-check',
  '--disable-session-crashed-bubble',
  '--new-window',
  '--window-position=0,0',
  '--window-size=1280,720',
  '--start-maximized',
  $url
)
$chromeProc = Start-Process -FilePath $chrome -ArgumentList $chromeArgs -PassThru
L ('chrome_pid=' + $chromeProc.Id)
Start-Sleep -Seconds 3

if ((Get-LogonUICount) -gt 0) {
  L 'STOP: lock screen after chrome start; not sending keys, not unlocking'
  Write-Fail 'LOCKED'
  exit 17
}

$h = [IntPtr]::Zero
for ($i = 0; $i -lt 20; $i++) {
  $h = Get-VerifyChromeHandle
  if ($h -ne [IntPtr]::Zero) { break }
  Start-Sleep -Milliseconds 250
}
L ('chrome_hwnd=' + $h)
if ($h -eq [IntPtr]::Zero) {
  L 'WARN: verify chrome window handle not found yet'
} else {
  $wr = New-Object NativeStartR2+RECT
  [void][NativeStartR2]::GetWindowRect($h, [ref]$wr)
  L ('chrome_rect_initial=' + $wr.Left + ',' + $wr.Top + ',' + $wr.Right + ',' + $wr.Bottom)
  $fg = Get-FgInfo
  $busy = Test-PrimaryOccupiedByOther $fg
  # Move onto primary only while the desktop is still idle (explorer) or our window already has focus.
  $canPlace = (-not $busy) -or ($fg.Name -eq 'chrome' -and $fg.Title -match '裂巷救援|18066|127\.0\.0\.1')
  if ($canPlace -and $wr.Right -le 0) {
    L 'chrome was on secondary; moving to primary because desktop is still idle'
    $pb = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
    [NativeStartR2]::ShowWindow($h, 9) | Out-Null
    [NativeStartR2]::MoveWindow($h, $pb.X, $pb.Y, $pb.Width, $pb.Height, $true) | Out-Null
    [NativeStartR2]::ShowWindow($h, 3) | Out-Null
    Start-Sleep -Milliseconds 300
    [void][NativeStartR2]::GetWindowRect($h, [ref]$wr)
    L ('chrome_rect_moved=' + $wr.Left + ',' + $wr.Top + ',' + $wr.Right + ',' + $wr.Bottom)
  }
  $fg = Get-FgInfo
  $busy = Test-PrimaryOccupiedByOther $fg
  if ($busy -and -not ($fg.Name -eq 'chrome' -and ([string]$fg.Title -match '裂巷救援|18066|127\.0\.0\.1'))) {
    L ('STOP: will not steal foreground; busy=' + $busy)
    $avgB = Save-PrimaryShot (Join-Path $cap '01_busy_after_chrome.png')
    L ('shot_busy_avg=' + $avgB)
    Save-AllScreens '01_busy_screens'
    Write-Fail ('BUSY_AFTER_CHROME:' + $busy)
    exit 17
  }
  # Initial focus is allowed only from an idle desktop, so keys can land on the game window.
  [NativeStartR2]::ShowWindow($h, 9) | Out-Null
  [NativeStartR2]::SetForegroundWindow($h) | Out-Null
  Start-Sleep -Milliseconds 250
  [NativeStartR2]::ShowWindow($h, 3) | Out-Null
  Start-Sleep -Milliseconds 250
  $pb = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $x = $pb.X + [int]($pb.Width / 2)
  $y = $pb.Y + [int]($pb.Height / 2)
  [NativeStartR2]::SetCursorPos($x, $y) | Out-Null
  [NativeStartR2]::mouse_event(0x0002, 0, 0, 0, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 40
  [NativeStartR2]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero)
  L ('clicked_primary_center=' + $x + ',' + $y)
}

Start-Sleep -Seconds 8
if ((Get-LogonUICount) -gt 0) {
  L 'STOP: lock screen during load wait'
  Write-Fail 'LOCKED'
  exit 17
}
$fg = Get-FgInfo
L ('fg_after_load pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)
$avg1 = Save-PrimaryShot (Join-Path $cap '01_chrome_ready.png')
L ('shot01_avg=' + $avg1)
Save-AllScreens '01_ready_screens'
if ($avg1 -lt 2) {
  L 'STOP: black capture after chrome open'
  Write-Fail 'BLACK_AFTER_CHROME'
  exit 18
}

$h = Get-VerifyChromeHandle
$wrText = 'none'
if ($h -ne [IntPtr]::Zero) {
  $wr = New-Object NativeStartR2+RECT
  [void][NativeStartR2]::GetWindowRect($h, [ref]$wr)
  $wrText = ($wr.Left.ToString() + ',' + $wr.Top.ToString() + ',' + $wr.Right.ToString() + ',' + $wr.Bottom.ToString())
}
L ('chrome_rect_ready=' + $wrText)

$okFg = ($fg.Name -eq 'chrome' -and ([string]$fg.Title -match '裂巷救援|18066|127\.0\.0\.1'))
# Also accept if our verify chrome handle is the foreground window.
if (-not $okFg -and $h -ne [IntPtr]::Zero -and $fg.Handle -eq $h) { $okFg = $true }
L ('game_foreground=' + $okFg)

$startStatus = @{
  time = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
  host = $env:COMPUTERNAME
  logonui = (Get-LogonUICount)
  zip_sha256 = $zh
  zip_length = $zlen
  url = $url
  chrome = $cver
  chrome_pid = $chromeProc.Id
  server_pid = $serverProc.Id
  fg_name = $fg.Name
  fg_title = $fg.Title
  fg_rect = ($fg.Left.ToString() + ',' + $fg.Top.ToString() + ',' + $fg.Right.ToString() + ',' + $fg.Bottom.ToString())
  chrome_rect = $wrText
  game_foreground = $okFg
  shot01_avg = $avg1
}
$startStatus | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $cap 'start_status.json') -Encoding UTF8
$startResult = if ($okFg) { 'READY' } else { 'READY_BUT_NOT_FOREGROUND' }
$startResult | Set-Content -LiteralPath (Join-Path $cap 'START_RESULT.txt') -Encoding UTF8
L ('START_RESULT=' + $startResult)
L '==== desktop_verify_r2 start phase end (chrome and server left running) ===='
