# 006 v1.3 desktop verify round 6 closeout if play did not finish cleanup.
# Takes final stills, stops only r5 chrome profile and r5 temp server.
# Does not send keys, does not steal focus, does not delete files, does not touch r1/r2/r3/r4/r5.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$cap = Join-Path $base 'capture_r6'
$runLog = Join-Path $cap 'closeout.log'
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
public class NativeCloseR6 {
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
function Get-FgInfo {
  $h = [NativeCloseR6]::GetForegroundWindow()
  $sb = New-Object System.Text.StringBuilder 512
  [void][NativeCloseR6]::GetWindowText($h, $sb, 512)
  $procId = [uint32]0
  [void][NativeCloseR6]::GetWindowThreadProcessId($h, [ref]$procId)
  $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
  $r = New-Object NativeCloseR6+RECT
  [void][NativeCloseR6]::GetWindowRect($h, [ref]$r)
  return [pscustomobject]@{
    Handle = $h
    Pid = $procId
    Name = $(if ($proc) { $proc.ProcessName } else { '' })
    Title = $sb.ToString()
    Left = $r.Left; Top = $r.Top; Right = $r.Right; Bottom = $r.Bottom
  }
}
function Save-PrimaryShot([string]$path) {
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
  $bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
  $g.Dispose(); $bmp.Dispose()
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
    L ('saved=' + $path)
    $i++
  }
}

L '==== desktop_verify_r6 closeout ===='
L ('time=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
L ('LogonUI_count=' + (Get-LogonUICount))
$fg = Get-FgInfo
L ('fg_pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)

Save-PrimaryShot (Join-Path $cap '99_aborted.png')
L 'saved 99_aborted.png'
Save-AllScreens '99_aborted_screens'

# Stop recorder if still running.
$stop = Join-Path $cap 'STOP_RECORD_RUN2.txt'
if (-not (Test-Path -LiteralPath $stop)) { 'stop' | Set-Content -LiteralPath $stop -Encoding UTF8 }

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

Start-Sleep -Milliseconds 300
L ('LogonUI_end=' + (Get-LogonUICount))
$fg = Get-FgInfo
L ('fg_end pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)

if (-not (Test-Path -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt'))) {
  'ABORTED:CLOSEOUT' | Set-Content -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt') -Encoding UTF8
  L 'PLAY_RESULT=ABORTED:CLOSEOUT'
} else {
  L ('PLAY_RESULT already present, not overwriting: ' + (Get-Content -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt') -Raw))
}

$hashFile = Join-Path $cap 'capture_sha256.txt'
if (-not (Test-Path -LiteralPath $hashFile)) {
  Get-ChildItem -LiteralPath $cap -File | ForEach-Object {
    $h = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $row = '{0}  {1}  {2}' -f $h, $_.Length, $_.Name
    Add-Content -LiteralPath $hashFile -Value $row -Encoding UTF8
    L $row
  }
}
L '==== closeout end ===='
