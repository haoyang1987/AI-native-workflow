# 006 v1.3 desktop verify round 6: read-only machine idle / lock / zip check.
# Does not send keys, does not steal focus, does not delete files, does not modify the official zip.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$cap = Join-Path $base 'capture_r6'
New-Item -ItemType Directory -Force -Path $cap | Out-Null
$runLog = Join-Path $cap 'idle_check.log'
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
public class NativeIdleR6 {
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr hWnd, StringBuilder text, int count);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint processId);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }
}
"@

function Get-LogonUICount {
  return @(Get-CimInstance Win32_Process -Filter "Name='LogonUI.exe'" -ErrorAction SilentlyContinue).Count
}
function Get-WowCount {
  return @(Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match 'Wow|Warcraft' }).Count
}
function Get-FgInfo {
  $h = [NativeIdleR6]::GetForegroundWindow()
  $sb = New-Object System.Text.StringBuilder 512
  [void][NativeIdleR6]::GetWindowText($h, $sb, 512)
  $procId = [uint32]0
  [void][NativeIdleR6]::GetWindowThreadProcessId($h, [ref]$procId)
  $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
  $r = New-Object NativeIdleR6+RECT
  [void][NativeIdleR6]::GetWindowRect($h, [ref]$r)
  return [pscustomobject]@{
    Handle = $h
    Pid = $procId
    Name = $(if ($proc) { $proc.ProcessName } else { '' })
    Title = $sb.ToString()
    Left = $r.Left; Top = $r.Top; Right = $r.Right; Bottom = $r.Bottom
  }
}

L '==== desktop_verify_r6 idle check (read-only) ===='
L ('host=' + $env:COMPUTERNAME)
L ('user=' + $env:USERNAME)
L ('time=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
$logon = Get-LogonUICount
$wow = Get-WowCount
$fg = Get-FgInfo
L ('LogonUI_count=' + $logon)
L ('wow_procs=' + $wow)
L ('fg_pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)
$midX = [int](($fg.Left + $fg.Right) / 2)
L ('fg_midX=' + $midX)

$pb = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
L ('primary=' + $pb.ToString())
[System.Windows.Forms.Screen]::AllScreens | ForEach-Object {
  L ('screen=' + $_.DeviceName + ' bounds=' + $_.Bounds.ToString() + ' primary=' + $_.Primary)
}

$busy = $null
if ($logon -gt 0) { $busy = 'LOCK' }
elseif ($wow -gt 0) { $busy = 'WOW' }
else {
  $name = [string]$fg.Name
  $title = [string]$fg.Title
  $idleNames = @('explorer','powershell','pwsh')
  $isIdleName = ($idleNames -contains $name) -or ($title -eq 'Program Manager')
  if (-not $isIdleName) {
    if ($midX -lt 0) {
      L 'fg is on secondary display; treating primary as idle'
    } else {
      $overlapW = [Math]::Max(0, [Math]::Min($fg.Right, $pb.Right) - [Math]::Max($fg.Left, $pb.Left))
      $overlapH = [Math]::Max(0, [Math]::Min($fg.Bottom, $pb.Bottom) - [Math]::Max($fg.Top, $pb.Top))
      $area = $pb.Width * $pb.Height
      $ov = $overlapW * $overlapH
      $frac = 0
      if ($area -gt 0) { $frac = $ov / $area }
      L ('primary_overlap_frac=' + ([math]::Round($frac,4)))
      if ($frac -ge 0.90) { $busy = ('FULLSCREEN:' + $name + ':' + $title) }
      elseif ($frac -ge 0.10) { $busy = ('FOREGROUND:' + $name + ':' + $title) }
    }
  }
}
L ('busy=' + $(if ($busy) { $busy } else { 'NO' }))

$zip = Join-Path $base '006_v1.3_playable.zip'
$zh = ''
$zlen = 0
if (Test-Path -LiteralPath $zip) {
  $zh = (Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash.ToLowerInvariant()
  $zlen = (Get-Item -LiteralPath $zip).Length
}
L ('zip_sha256=' + $zh)
L ('zip_length=' + $zlen)
$zipOk = ($zh -eq 'fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712' -and $zlen -eq 6338422)
L ('zip_ok=' + $zipOk)

$play = Join-Path $base 'work\006_v1.3_playable'
L ('work_copy_exists=' + (Test-Path -LiteralPath $play))
L ('index_exists=' + (Test-Path -LiteralPath (Join-Path $play 'index.html')))

$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
L ('chrome_exists=' + (Test-Path -LiteralPath $chrome))
if (Test-Path -LiteralPath $chrome) {
  $cver = (& $chrome --version 2>&1 | Out-String).Trim()
  L ('chrome_ver=' + $cver)
}

foreach ($port in 18066,18067,18068) {
  $existing = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue
  if ($existing) {
    $existing | ForEach-Object { L ('port=' + $port + ' owner=' + $_.OwningProcess + ' state=' + $_.State) }
  } else {
    L ('port=' + $port + ' free')
  }
}

$i = 0
[System.Windows.Forms.Screen]::AllScreens | ForEach-Object {
  $b = $_.Bounds
  $name = ('idle_screens_{0}_x{1}_y{2}_{3}x{4}.png' -f $i, $b.X, $b.Y, $b.Width, $b.Height)
  $path = Join-Path $cap $name
  $bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
  $bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
  $g.Dispose(); $bmp.Dispose()
  L ('saved=' + $path)
  $i++
}


# list secondary / chrome / grok processes (read-only)
Get-Process -ErrorAction SilentlyContinue | Where-Object {
  $_.MainWindowTitle -or ($_.ProcessName -match 'chrome|Grok|msedge')
} | ForEach-Object {
  $title = [string]$_.MainWindowTitle
  $name = [string]$_.ProcessName
  $interesting = ($title -match '哔哩哔哩|Grok|127\.0\.0\.1:1806|playable|006') -or ($name -match 'Grok|chrome')
  if ($interesting) {
    L ('proc pid=' + $_.Id + ' name=' + $name + ' title=' + $title)
  }
}
foreach ($dname in @('chrome_profile','chrome_profile_r2','chrome_profile_r3','chrome_profile_r4','chrome_profile_r5','chrome_profile_r6','capture_r5','capture_r6')) {
  $dp = Join-Path $base $dname
  L ('path_exists ' + $dname + '=' + (Test-Path -LiteralPath $dp))
}

$result = 'IDLE_OK'
if ($logon -gt 0) { $result = 'LOCKED' }
elseif ($busy) { $result = ('BUSY:' + $busy) }
elseif (-not $zipOk) { $result = 'ZIP_MISMATCH' }
$result | Set-Content -LiteralPath (Join-Path $cap 'IDLE_RESULT.txt') -Encoding UTF8
L ('IDLE_RESULT=' + $result)
L '==== idle check end ===='
