# 006 v1.3 effect 2 desktop verify round 9: read-only machine idle / lock check.
# Does not send keys, does not steal focus, does not delete files, does not modify the official zip.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-29\006_v1.3_effect_2_desktop_verify_r9'
$cap = Join-Path $base 'capture_r9'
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
public class NativeIdleR9 {
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr hWnd, StringBuilder text, int count);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint processId);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
  [DllImport("user32.dll")] public static extern bool GetLastInputInfo(ref LASTINPUTINFO plii);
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

function Get-LogonUICount {
  return @(Get-CimInstance Win32_Process -Filter "Name='LogonUI.exe'" -ErrorAction SilentlyContinue).Count
}
function Get-WowCount {
  return @(Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match 'Wow|Warcraft' }).Count
}
function Get-FgInfo {
  $h = [NativeIdleR9]::GetForegroundWindow()
  $sb = New-Object System.Text.StringBuilder 512
  [void][NativeIdleR9]::GetWindowText($h, $sb, 512)
  $procId = [uint32]0
  [void][NativeIdleR9]::GetWindowThreadProcessId($h, [ref]$procId)
  $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
  $r = New-Object NativeIdleR9+RECT
  [void][NativeIdleR9]::GetWindowRect($h, [ref]$r)
  return [pscustomobject]@{
    Handle = $h
    Pid = $procId
    Name = $(if ($proc) { $proc.ProcessName } else { '' })
    Title = $sb.ToString()
    Left = $r.Left; Top = $r.Top; Right = $r.Right; Bottom = $r.Bottom
  }
}

L '==== desktop_verify_r9 idle check (read-only) ===='
L ('host=' + $env:COMPUTERNAME)
L ('user=' + $env:USERNAME)
L ('whoami=' + (whoami))
L ('time=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
L ('time_iso=' + (Get-Date -Format o))
$logon = Get-LogonUICount
$wow = Get-WowCount
$fg = Get-FgInfo
$idleMs = [NativeIdleR9]::GetIdleMs()
L ('LogonUI_count=' + $logon)
L ('wow_procs=' + $wow)
L ('idle_ms=' + $idleMs)
L ('idle_sec=' + [math]::Round(($idleMs / 1000.0), 1))
L ('fg_pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)
$midX = [int](($fg.Left + $fg.Right) / 2)
L ('fg_midX=' + $midX)

$pb = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
L ('primary=' + $pb.ToString())
[System.Windows.Forms.Screen]::AllScreens | ForEach-Object {
  L ('screen=' + $_.DeviceName + ' bounds=' + $_.Bounds.ToString() + ' primary=' + $_.Primary + ' working=' + $_.WorkingArea.ToString())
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

$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
$edge2 = 'C:\Program Files\Microsoft\Edge\Application\msedge.exe'
L ('chrome_exists=' + (Test-Path -LiteralPath $chrome))
if (Test-Path -LiteralPath $chrome) {
  $cver = (& $chrome --version 2>&1 | Out-String).Trim()
  L ('chrome_ver=' + $cver)
}
L ('edge_x86_exists=' + (Test-Path -LiteralPath $edge))
L ('edge_exists=' + (Test-Path -LiteralPath $edge2))
if (Test-Path -LiteralPath $edge2) {
  $ever = (& $edge2 --version 2>&1 | Out-String).Trim()
  L ('edge_ver=' + $ever)
} elseif (Test-Path -LiteralPath $edge) {
  $ever = (& $edge --version 2>&1 | Out-String).Trim()
  L ('edge_ver=' + $ever)
}

function Try-Python([string]$label, [string]$exe) {
  if (-not (Test-Path -LiteralPath $exe)) {
    L ($label + '_exists=False path=' + $exe)
    return
  }
  L ($label + '_exists=True path=' + $exe)
  try {
    $out = & $exe --version 2>&1 | Out-String
    L ($label + '_ver=' + $out.Trim())
  } catch {
    L ($label + '_ver_error=' + $_.Exception.Message)
  }
}
$cmdPython = Get-Command python -ErrorAction SilentlyContinue
$cmdPython3 = Get-Command python3 -ErrorAction SilentlyContinue
$cmdPy = Get-Command py -ErrorAction SilentlyContinue
L ('python_cmd=' + $(if ($cmdPython) { $cmdPython.Source } else { 'MISSING' }))
L ('python3_cmd=' + $(if ($cmdPython3) { $cmdPython3.Source } else { 'MISSING' }))
L ('py_cmd=' + $(if ($cmdPy) { $cmdPy.Source } else { 'MISSING' }))
$candidates = @(
  'C:\Python313\python.exe',
  'C:\Python312\python.exe',
  'C:\Python311\python.exe',
  'C:\Python310\python.exe',
  'C:\Python39\python.exe',
  'C:\Users\Administrator\AppData\Local\Programs\Python\Python313\python.exe',
  'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe',
  'C:\Users\Administrator\AppData\Local\Programs\Python\Python311\python.exe',
  'C:\Users\Administrator\AppData\Local\Programs\Python\Python310\python.exe',
  'C:\\Program Files\\Python312\\python.exe',
  'C:\\Program Files\\Python311\\python.exe',
  'C:\Program Files\Python312\python.exe',
  'C:\Program Files\Python311\python.exe'
)
foreach ($c in $candidates) { Try-Python 'candidate' $c }
foreach ($root in @('C:\Users\Administrator\AppData\Local\Programs\Python','C:\Program Files\Python312','C:\Program Files\Python311')) {
  if (Test-Path -LiteralPath $root) {
    Get-ChildItem -Path $root -Filter 'python.exe' -Recurse -ErrorAction SilentlyContinue | Select-Object -First 10 | ForEach-Object {
      Try-Python 'found' $_.FullName
    }
  }
}
try { L ('where_python=' + ((where.exe python 2>&1 | Out-String).Trim())) } catch { L ('where_python_error=' + $_.Exception.Message) }
try { L ('where_py=' + ((where.exe py 2>&1 | Out-String).Trim())) } catch { L ('where_py_error=' + $_.Exception.Message) }
if ($cmdPy) {
  try { L ('py_list=' + ((& py -0p 2>&1 | Out-String).Trim())) } catch { L ('py_list_error=' + $_.Exception.Message) }
}

foreach ($port in 18069,18070,18071,9223,9222,18066,18067,18068) {
  $existing = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue
  if ($existing) {
    $existing | ForEach-Object { L ('port=' + $port + ' owner=' + $_.OwningProcess + ' state=' + $_.State) }
  } else {
    L ('port=' + $port + ' free')
  }
}

Get-Process -ErrorAction SilentlyContinue | Where-Object {
  $_.MainWindowTitle -or ($_.ProcessName -match 'chrome|Grok|msedge|firefox|vlc|potplayer|i_view|bilibili|Youku|TXVideo|QQLive')
} | ForEach-Object {
  $title = [string]$_.MainWindowTitle
  $name = [string]$_.ProcessName
  $interesting = ($title -ne '') -or ($name -match 'Grok|chrome|msedge')
  if ($interesting) {
    L ('proc pid=' + $_.Id + ' name=' + $name + ' title=' + $title)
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
  $hash = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
  $len = (Get-Item -LiteralPath $path).Length
  L ('saved=' + $path + ' sha256=' + $hash + ' bytes=' + $len)
  $i++
}

$result = 'IDLE_OK'
if ($logon -gt 0) { $result = 'LOCKED' }
elseif ($busy) { $result = ('BUSY:' + $busy) }
$result | Set-Content -LiteralPath (Join-Path $cap 'IDLE_RESULT.txt') -Encoding UTF8
L ('IDLE_RESULT=' + $result)
L '==== idle check end ===='
