# 006 v1.3 desktop verify round 6 START: preflight, temp server, real desktop Chrome.
# Does not modify official zip, freeze, CONFIG, or r1/r2/r3/r4/r5 capture.
# Does not delete files. Stops on lock screen or fullscreen app on the primary display.
# Does not click the left black margin. Initial canvas click is left to play_r5.
# Focus uses SetForegroundWindow / BringWindowToTop / AttachThreadInput.
# ShowWindow is used only as SW_MAXIMIZE=3 when the window is not already maximized. Never SW_RESTORE.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$play = Join-Path $base 'work\006_v1.3_playable'
$cap = Join-Path $base 'capture_r6'
$profileDir = Join-Path $base 'chrome_profile_r6'
New-Item -ItemType Directory -Force -Path $cap | Out-Null
$runLog = Join-Path $cap 'start.log'
function L([string]$msg) {
  $line = '[{0}] {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff'), $msg
  Add-Content -LiteralPath $runLog -Value $line -Encoding UTF8
  Write-Host $line
}

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Text;
public class NativeStartR6 {
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr hWnd, StringBuilder text, int count);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint processId);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool BringWindowToTop(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
  [DllImport("user32.dll")] public static extern bool MoveWindow(IntPtr hWnd, int X, int Y, int nWidth, int nHeight, bool bRepaint);
  [DllImport("user32.dll")] public static extern bool AttachThreadInput(uint idAttach, uint idAttachTo, bool fAttach);
  [DllImport("user32.dll")] public static extern bool IsZoomed(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr hWnd);
  [DllImport("kernel32.dll")] public static extern uint GetCurrentThreadId();
  [DllImport("user32.dll")] public static extern int GetSystemMetrics(int n);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }
}
"@

function Get-LogonUICount {
  return @(Get-CimInstance Win32_Process -Filter "Name='LogonUI.exe'" -ErrorAction SilentlyContinue).Count
}

function Get-FgInfo {
  $h = [NativeStartR6]::GetForegroundWindow()
  $sb = New-Object System.Text.StringBuilder 512
  [void][NativeStartR6]::GetWindowText($h, $sb, 512)
  $procId = [uint32]0
  [void][NativeStartR6]::GetWindowThreadProcessId($h, [ref]$procId)
  $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
  $r = New-Object NativeStartR6+RECT
  [void][NativeStartR6]::GetWindowRect($h, [ref]$r)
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
  if ($p -and $p.CommandLine -and $p.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r6*') { return $true }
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
  $midX = [int](($fg.Left + $fg.Right) / 2)
  if ($midX -lt 0) { return $null }
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $overlapW = [Math]::Max(0, [Math]::Min($fg.Right, $b.Right) - [Math]::Max($fg.Left, $b.Left))
  $overlapH = [Math]::Max(0, [Math]::Min($fg.Bottom, $b.Bottom) - [Math]::Max($fg.Top, $b.Top))
  $area = $b.Width * $b.Height
  $ov = $overlapW * $overlapH
  $frac = 0
  if ($area -gt 0) { $frac = $ov / $area }
  if ($frac -ge 0.90) { return ('FULLSCREEN:' + $name + ':' + $title) }
  if ($frac -ge 0.10) { return ('FOREGROUND:' + $name + ':' + $title) }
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
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*006_v1.3_desktop_verify\chrome_profile_r6*' } |
    ForEach-Object { $_.ProcessId })
  foreach ($id in $ids) {
    $proc = Get-Process -Id $id -ErrorAction SilentlyContinue
    if ($proc -and $proc.MainWindowHandle -ne [IntPtr]::Zero) { return $proc.MainWindowHandle }
  }
  return [IntPtr]::Zero
}

function Set-WindowFocusOnly([IntPtr]$hwnd) {
  if ($hwnd -eq [IntPtr]::Zero) { return $false }
  $fg = [NativeStartR6]::GetForegroundWindow()
  $fgPid = [uint32]0
  $fgTid = [NativeStartR6]::GetWindowThreadProcessId($fg, [ref]$fgPid)
  $curTid = [NativeStartR6]::GetCurrentThreadId()
  $targetPid = [uint32]0
  $targetTid = [NativeStartR6]::GetWindowThreadProcessId($hwnd, [ref]$targetPid)
  $attachedFg = $false
  $attachedTarget = $false
  try {
    if ($fgTid -ne 0 -and $fgTid -ne $curTid) {
      $attachedFg = [NativeStartR6]::AttachThreadInput($curTid, $fgTid, $true)
    }
    if ($targetTid -ne 0 -and $targetTid -ne $curTid -and $targetTid -ne $fgTid) {
      $attachedTarget = [NativeStartR6]::AttachThreadInput($curTid, $targetTid, $true)
    }
    [void][NativeStartR6]::BringWindowToTop($hwnd)
    $ok = [NativeStartR6]::SetForegroundWindow($hwnd)
    return [bool]$ok
  } finally {
    if ($attachedTarget) { [void][NativeStartR6]::AttachThreadInput($curTid, $targetTid, $false) }
    if ($attachedFg) { [void][NativeStartR6]::AttachThreadInput($curTid, $fgTid, $false) }
  }
}

function Write-Fail([string]$code) {
  $code | Set-Content -LiteralPath (Join-Path $cap 'START_RESULT.txt') -Encoding UTF8
}

L '==== desktop_verify_r6 start phase ===='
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

$chosenPort = 0
foreach ($candidate in 18066,18067,18068,18069,18070) {
  $existing = Get-NetTCPConnection -LocalPort $candidate -ErrorAction SilentlyContinue
  if ($existing) {
    $existing | ForEach-Object { L ('port_busy=' + $candidate + ' owner=' + $_.OwningProcess + ' state=' + $_.State) }
  } else {
    $chosenPort = $candidate
    break
  }
}
if ($chosenPort -eq 0) {
  L 'STOP: no free loopback port in 18066-18070'
  Write-Fail 'PORT_BUSY'
  exit 14
}
L ('chosen_port=' + $chosenPort)

$debugPort = 0
foreach ($candidate in 9222,9223,9224,9225,9226,9227,9228,9229,9230) {
  $existing = Get-NetTCPConnection -LocalPort $candidate -ErrorAction SilentlyContinue
  if ($existing) {
    $existing | ForEach-Object { L ('debug_port_busy=' + $candidate + ' owner=' + $_.OwningProcess + ' state=' + $_.State) }
  } else {
    $debugPort = $candidate
    break
  }
}
if ($debugPort -eq 0) {
  L 'STOP: no free remote debugging port in 9222-9230'
  Write-Fail 'DEBUG_PORT_BUSY'
  exit 14
}
L ('debug_port=' + $debugPort)
$debugPort | Set-Content -LiteralPath (Join-Path $cap 'debug_port.txt') -Encoding UTF8


$serve = Join-Path $base 'scripts_r6\serve_tmp_r6.ps1'
$statusPath = Join-Path $cap 'server-status.json'
$serverOut = Join-Path $cap 'server-stdout.txt'
$serverErr = Join-Path $cap 'server-stderr.txt'
$serverProc = Start-Process -FilePath 'powershell.exe' -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-File', $serve, '-Port', ([string]$chosenPort)) -PassThru -WindowStyle Hidden -RedirectStandardOutput $serverOut -RedirectStandardError $serverErr
L ('server_pid=' + $serverProc.Id)
$ready = $false
$url = ''
$port = ''
for ($i = 0; $i -lt 40; $i++) {
  Start-Sleep -Milliseconds 250
  if (Test-Path -LiteralPath $statusPath) {
    try {
      $status = Get-Content -LiteralPath $statusPath -Raw -Encoding UTF8 | ConvertFrom-Json
      if ([int]$status.port -eq $chosenPort -and [int]$status.pid -eq $serverProc.Id) {
        $ready = $true
        $url = [string]$status.url
        $port = [string]$status.port
        break
      }
    } catch {}
  }
}
if (-not $ready) {
  L 'STOP: server status file not written for this pid/port'
  Write-Fail 'SERVER_FAIL'
  exit 15
}
L ('url=' + $url + ' port=' + $port)
if ($url -notmatch ('127\.0\.0\.1:' + $chosenPort)) {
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
  ('--remote-debugging-port=' + $debugPort),
  '--remote-debugging-address=127.0.0.1',
  '--remote-allow-origins=*',
  $url
)
L ('chrome_args=' + ($chromeArgs -join ' '))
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
  $wr = New-Object NativeStartR6+RECT
  [void][NativeStartR6]::GetWindowRect($h, [ref]$wr)
  L ('chrome_rect_initial=' + $wr.Left + ',' + $wr.Top + ',' + $wr.Right + ',' + $wr.Bottom)
  L ('chrome_is_zoomed_initial=' + [NativeStartR6]::IsZoomed($h))
  $fg = Get-FgInfo
  $busy = Test-PrimaryOccupiedByOther $fg
  $canPlace = (-not $busy) -or ($fg.Name -eq 'chrome' -and $fg.Title -match '裂巷救援|18066|18067|18068|18069|18070|127\.0\.0\.1')
  if ($canPlace -and $wr.Right -le 0) {
    L 'chrome was on secondary; moving to primary because desktop is still idle'
    $pb = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
    [NativeStartR6]::MoveWindow($h, $pb.X, $pb.Y, $pb.Width, $pb.Height, $true) | Out-Null
    if (-not [NativeStartR6]::IsZoomed($h)) {
      L 'applying SW_MAXIMIZE=3 after move to primary (not SW_RESTORE)'
      [NativeStartR6]::ShowWindow($h, 3) | Out-Null
    }
    Start-Sleep -Milliseconds 300
    [void][NativeStartR6]::GetWindowRect($h, [ref]$wr)
    L ('chrome_rect_moved=' + $wr.Left + ',' + $wr.Top + ',' + $wr.Right + ',' + $wr.Bottom)
  }
  $fg = Get-FgInfo
  $busy = Test-PrimaryOccupiedByOther $fg
  if ($busy -and -not ($fg.Name -eq 'chrome' -and ([string]$fg.Title -match '裂巷救援|18066|18067|18068|18069|18070|127\.0\.0\.1'))) {
    L ('STOP: will not steal foreground; busy=' + $busy)
    $avgB = Save-PrimaryShot (Join-Path $cap '01_busy_after_chrome.png')
    L ('shot_busy_avg=' + $avgB)
    Save-AllScreens '01_busy_screens'
    Write-Fail ('BUSY_AFTER_CHROME:' + $busy)
    exit 17
  }
  $okFocus = Set-WindowFocusOnly $h
  L ('focused_verify_chrome_no_showwindow=' + $okFocus)
  Start-Sleep -Milliseconds 250
  if (-not [NativeStartR6]::IsZoomed($h)) {
    L 'window not maximized at start; applying SW_MAXIMIZE=3 only (not SW_RESTORE)'
    [NativeStartR6]::ShowWindow($h, 3) | Out-Null
    Start-Sleep -Milliseconds 400
  }
  L ('chrome_is_zoomed_after_place=' + [NativeStartR6]::IsZoomed($h))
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
$zoomedReady = $false
if ($h -ne [IntPtr]::Zero) {
  $wr = New-Object NativeStartR6+RECT
  [void][NativeStartR6]::GetWindowRect($h, [ref]$wr)
  $wrText = ($wr.Left.ToString() + ',' + $wr.Top.ToString() + ',' + $wr.Right.ToString() + ',' + $wr.Bottom.ToString())
  $zoomedReady = [NativeStartR6]::IsZoomed($h)
}
L ('chrome_rect_ready=' + $wrText)
L ('chrome_is_zoomed_ready=' + $zoomedReady)

$okFg = ($fg.Name -eq 'chrome' -and ([string]$fg.Title -match '裂巷救援|18066|18067|18068|18069|18070|127\.0\.0\.1'))
if (-not $okFg -and $h -ne [IntPtr]::Zero -and $fg.Handle -eq $h) { $okFg = $true }
if (-not $okFg -and $fg.Name -eq 'chrome' -and (Test-IsVerifyChromePid $fg.Pid)) { $okFg = $true }
L ('game_foreground=' + $okFg)

$startStatus = @{
  time = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
  host = $env:COMPUTERNAME
  logonui = (Get-LogonUICount)
  zip_sha256 = $zh
  zip_length = $zlen
  url = $url
  port = $chosenPort
  chrome = $cver
  chrome_pid = $chromeProc.Id
  server_pid = $serverProc.Id
  fg_name = $fg.Name
  fg_title = $fg.Title
  fg_rect = ($fg.Left.ToString() + ',' + $fg.Top.ToString() + ',' + $fg.Right.ToString() + ',' + $fg.Bottom.ToString())
  chrome_rect = $wrText
  chrome_is_zoomed = $zoomedReady
  game_foreground = $okFg
  shot01_avg = $avg1
  debug_port = $debugPort
}
$startStatus | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $cap 'start_status.json') -Encoding UTF8
# Attach temporary in-page listeners via CDP (session-only; do not change files on disk).
$cdpHookStatus = 'not_attempted'
try {
  . (Join-Path $base 'scripts_r6\cdp_r6.ps1')
  $found = Find-CdpWsUrl $debugPort $chosenPort
  if (-not $found.WsUrl) {
    $cdpHookStatus = 'NO_TAB'
    L 'WARN: no CDP tab matched the loopback game URL'
  } else {
    $found.WsUrl | Set-Content -LiteralPath (Join-Path $cap 'cdp_ws_url.txt') -Encoding UTF8
    Connect-CdpSession $found.WsUrl
    $hookRes = Install-CdpHook
    if ($hookRes.Error) {
      $cdpHookStatus = ('HOOK_ERROR:' + $hookRes.Error)
    } else {
      $cdpHookStatus = ('HOOKED:' + ([string]$hookRes.Value))
    }
    $readySnap = Save-CdpSnapshot 'page_ready'
    L ('cdp_page_ready hasFocus=' + $readySnap.hasFocus + ' hidden=' + $readySnap.hidden + ' ready=' + $readySnap.ready + ' eventCount=' + $readySnap.eventCount)
    Close-CdpSession
  }
} catch {
  $cdpHookStatus = ('ERROR:' + $_.Exception.Message)
  L ('WARN: CDP hook at start failed: ' + $_.Exception.Message)
  try { Close-CdpSession } catch {}
}
L ('cdp_hook_status=' + $cdpHookStatus)
$cdpHookStatus | Set-Content -LiteralPath (Join-Path $cap 'cdp_hook_status.txt') -Encoding UTF8

$startResult = if ($okFg) { 'READY' } else { 'READY_BUT_NOT_FOREGROUND' }
$startResult | Set-Content -LiteralPath (Join-Path $cap 'START_RESULT.txt') -Encoding UTF8
L ('START_RESULT=' + $startResult)
L '==== desktop_verify_r6 start phase end (chrome and server left running) ===='
