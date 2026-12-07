# 006 v1.3 effect 3 company precheck 2026-11-30 10:34: read-only lock / foreground / screenshots.
# Does not send keys, does not steal focus, does not delete files.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-30\006_effect3_company_precheck_1035'
$cap = Join-Path $base 'capture'
New-Item -ItemType Directory -Force -Path $cap | Out-Null
$runLog = Join-Path $cap 'precheck.log'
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
public class NativePreCo1035 {
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr hWnd, StringBuilder text, int count);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint processId);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool IsZoomed(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc lpEnumFunc, IntPtr lParam);
  [DllImport("user32.dll")] public static extern bool GetLastInputInfo(ref LASTINPUTINFO plii);
  public delegate bool EnumProc(IntPtr hWnd, IntPtr lParam);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }
  [StructLayout(LayoutKind.Sequential)] public struct LASTINPUTINFO { public uint cbSize; public uint dwTime; }
  public static uint GetIdleMs() {
    LASTINPUTINFO lii = new LASTINPUTINFO();
    lii.cbSize = (uint)Marshal.SizeOf(lii);
    GetLastInputInfo(ref lii);
    return ((uint)Environment.TickCount) - lii.dwTime;
  }
}
"@
L '==== effect3 company precheck 1035 (read-only) ===='
L ('host=' + $env:COMPUTERNAME)
L ('user=' + $env:USERNAME)
L ('whoami=' + (whoami))
L ('time=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
L ('time_iso=' + (Get-Date -Format o))
$logon = @(Get-CimInstance Win32_Process -Filter "Name='LogonUI.exe'" -ErrorAction SilentlyContinue).Count
$wow = @(Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match 'Wow|Warcraft' }).Count
$idleMs = [NativePreCo1035]::GetIdleMs()
L ('LogonUI_count=' + $logon)
L ('wow_procs=' + $wow)
L ('idle_ms=' + $idleMs)
L ('idle_sec=' + [math]::Round(($idleMs / 1000.0), 1))
$h = [NativePreCo1035]::GetForegroundWindow()
$sb = New-Object System.Text.StringBuilder 512
[void][NativePreCo1035]::GetWindowText($h, $sb, 512)
$procId = [uint32]0
[void][NativePreCo1035]::GetWindowThreadProcessId($h, [ref]$procId)
$proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
$r = New-Object NativePreCo1035+RECT
[void][NativePreCo1035]::GetWindowRect($h, [ref]$r)
$fgName = $(if ($proc) { $proc.ProcessName } else { '' })
$fgTitle = $sb.ToString()
L ('fg_pid=' + $procId + ' name=' + $fgName + ' title=' + $fgTitle + ' rect=' + $r.Left + ',' + $r.Top + ',' + $r.Right + ',' + $r.Bottom)
$pb = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
L ('primary=' + $pb.ToString())
[System.Windows.Forms.Screen]::AllScreens | ForEach-Object {
  L ('screen=' + $_.DeviceName + ' bounds=' + $_.Bounds.ToString() + ' primary=' + $_.Primary + ' working=' + $_.WorkingArea.ToString())
}
$script:lines = New-Object System.Collections.Generic.List[string]
$handler = [NativePreCo1035+EnumProc]{
  param($wh, $lp)
  if (-not [NativePreCo1035]::IsWindowVisible($wh)) { return $true }
  $tsb = New-Object System.Text.StringBuilder 512
  [void][NativePreCo1035]::GetWindowText($wh, $tsb, 512)
  $title = $tsb.ToString()
  $wid = [uint32]0
  [void][NativePreCo1035]::GetWindowThreadProcessId($wh, [ref]$wid)
  $wp = Get-Process -Id $wid -ErrorAction SilentlyContinue
  $name = $(if ($wp) { $wp.ProcessName } else { '' })
  if ([string]::IsNullOrWhiteSpace($title) -and $name -eq 'explorer') { return $true }
  $wr = New-Object NativePreCo1035+RECT
  [void][NativePreCo1035]::GetWindowRect($wh, [ref]$wr)
  $ww = $wr.Right - $wr.Left
  $whgt = $wr.Bottom - $wr.Top
  if ($ww -le 0 -or $whgt -le 0) { return $true }
  $iconic = [NativePreCo1035]::IsIconic($wh)
  $zoomed = [NativePreCo1035]::IsZoomed($wh)
  $overlapW = [Math]::Max(0, [Math]::Min($wr.Right, $pb.Right) - [Math]::Max($wr.Left, $pb.Left))
  $overlapH = [Math]::Max(0, [Math]::Min($wr.Bottom, $pb.Bottom) - [Math]::Max($wr.Top, $pb.Top))
  $area = $pb.Width * $pb.Height
  $frac = 0
  if ($area -gt 0) { $frac = ($overlapW * $overlapH) / $area }
  $isFg = ($wh -eq $h)
  $line = ('win hwnd=' + $wh + ' pid=' + $wid + ' name=' + $name + ' title=' + $title + ' rect=' + $wr.Left + ',' + $wr.Top + ',' + $wr.Right + ',' + $wr.Bottom + ' iconic=' + $iconic + ' zoomed=' + $zoomed + ' primary_overlap_frac=' + ([math]::Round($frac,4)) + ' is_fg=' + $isFg)
  $script:lines.Add($line)
  L $line
  return $true
}
[void][NativePreCo1035]::EnumWindows($handler, [IntPtr]::Zero)
($script:lines -join "`n") | Set-Content -LiteralPath (Join-Path $cap 'window_inventory.txt') -Encoding UTF8

$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
$edge2 = 'C:\Program Files\Microsoft\Edge\Application\msedge.exe'
L ('chrome_exists=' + (Test-Path -LiteralPath $chrome))
if (Test-Path -LiteralPath $chrome) { L ('chrome_ver=' + ((& $chrome --version 2>&1 | Out-String).Trim())) }
L ('edge_x86_exists=' + (Test-Path -LiteralPath $edge))
L ('edge_exists=' + (Test-Path -LiteralPath $edge2))
if (Test-Path -LiteralPath $edge2) { L ('edge_ver=' + ((& $edge2 --version 2>&1 | Out-String).Trim())) }
elseif (Test-Path -LiteralPath $edge) { L ('edge_ver=' + ((& $edge --version 2>&1 | Out-String).Trim())) }
Get-ChildItem 'C:\Users\Administrator\Desktop' -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'Edge|Chrome|edge|chrome' } | ForEach-Object { L ('desktop_shortcut=' + $_.Name + ' target_note=name_only') }

foreach ($port in 18066,18067,18068,18069,18070,18071,9222,9223) {
  $existing = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue
  if ($existing) { $existing | ForEach-Object { L ('port=' + $port + ' owner=' + $_.OwningProcess + ' state=' + $_.State) } }
  else { L ('port=' + $port + ' free') }
}

$i = 0
[System.Windows.Forms.Screen]::AllScreens | ForEach-Object {
  $b = $_.Bounds
  $name = ('precheck_screens_{0}_x{1}_y{2}_{3}x{4}.png' -f $i, $b.X, $b.Y, $b.Width, $b.Height)
  $path = Join-Path $cap $name
  $bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
  $bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
  $g.Dispose(); $bmp.Dispose()
  $hash = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
  $len = (Get-Item -LiteralPath $path).Length
  L ('saved=' + $path + ' sha256=' + $hash + ' bytes=' + $len)
  $i++
}

$result = 'OK_PROCEED'
$stopReason = ''
if ($logon -gt 0) { $result = 'LOCKED'; $stopReason = 'LogonUI present; do not unlock' }
elseif ($wow -gt 0) { $result = 'STOP_FULLSCREEN_OR_BUSY'; $stopReason = 'WoW/Warcraft process present' }
else {
  $name = [string]$fgName
  $title = [string]$fgTitle
  $idleNames = @('explorer','powershell','pwsh')
  $isIdleName = ($idleNames -contains $name) -or ($title -eq 'Program Manager')
  if (-not $isIdleName) {
    $overlapW = [Math]::Max(0, [Math]::Min($r.Right, $pb.Right) - [Math]::Max($r.Left, $pb.Left))
    $overlapH = [Math]::Max(0, [Math]::Min($r.Bottom, $pb.Bottom) - [Math]::Max($r.Top, $pb.Top))
    $area = $pb.Width * $pb.Height
    $frac = 0
    if ($area -gt 0) { $frac = ($overlapW * $overlapH) / $area }
    L ('primary_fg_overlap_frac=' + ([math]::Round($frac,4)))
    $gameLike = ($name -match 'Wow|Warcraft|steam_os|GameOverlay|javaw|Genshin|YuanShen|League|cs2|dota|valorant|Overwatch') -or ($title -match '全屏|Exclusive')
    if ($frac -ge 0.90 -and $gameLike) { $result = 'STOP_FULLSCREEN_GAME'; $stopReason = ($name + ':' + $title) }
    elseif ($frac -ge 0.90 -and -not $isIdleName -and $idleMs -lt 15000) { $result = 'STOP_USER_OPERATING'; $stopReason = ('recent input and fullscreen-ish fg ' + $name + ':' + $title) }
    elseif ($idleMs -lt 8000 -and -not $isIdleName -and $frac -ge 0.20) { $result = 'STOP_USER_OPERATING'; $stopReason = ('recent input fg ' + $name + ':' + $title) }
  }
}
# Script auto-result is not final. After screenshots: stop if locked, fullscreen game, or user clearly operating for themselves. Idle ms or Program Manager alone is not idle proof. Feishu on primary is not by itself a stop, and is not by itself permission to take the foreground.
L ('STOP_REASON=' + $stopReason)
$result | Set-Content -LiteralPath (Join-Path $cap 'PRECHECK_RESULT.txt') -Encoding UTF8
L ('PRECHECK_RESULT=' + $result)
L '==== precheck end ===='
