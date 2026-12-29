$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$cap = Join-Path $base 'capture_r6'
$zipOfficial = Join-Path $base '006_v1.3_playable.zip'
$zh = (Get-FileHash -LiteralPath $zipOfficial -Algorithm SHA256).Hash.ToLowerInvariant()
$zlen = (Get-Item -LiteralPath $zipOfficial).Length
Write-Host ('END_ZIP_SHA256=' + $zh)
Write-Host ('END_ZIP_LENGTH=' + $zlen)
$zh | Set-Content -LiteralPath (Join-Path $cap 'official_zip_sha256_end.txt') -Encoding ASCII

$frames = Join-Path $cap 'frames_run2'
$n = 0
if (Test-Path -LiteralPath $frames) { $n = @(Get-ChildItem -LiteralPath $frames -File -Filter 'frame_*.jpg').Count }
Write-Host ('frames_run2_count=' + $n)

$outZip = Join-Path $base 'frames_gdi_r6.zip'
if (Test-Path -LiteralPath $outZip) {
  Write-Host ('frames zip already exists, not overwriting: ' + $outZip)
} else {
  Compress-Archive -Path (Join-Path $frames '*') -DestinationPath $outZip -CompressionLevel Fastest
}
$fi = Get-Item -LiteralPath $outZip
Write-Host ('frames_zip=' + $outZip)
Write-Host ('frames_zip_len=' + $fi.Length)
Write-Host ('frames_zip_sha256=' + (Get-FileHash -LiteralPath $outZip -Algorithm SHA256).Hash.ToLowerInvariant())

# key shots zip (no frames)
$keyZip = Join-Path $cap 'capture_r6_key_shots.zip'
if (Test-Path -LiteralPath $keyZip) {
  Write-Host ('key shots zip already exists, not overwriting')
} else {
  $tmp = Join-Path $cap 'key_shots_list.txt'
  $names = Get-ChildItem -LiteralPath $cap -File | Where-Object { $_.Extension -eq '.png' -or $_.Extension -eq '.log' -or $_.Extension -eq '.json' -or $_.Extension -eq '.txt' }
  # Compress-Archive of many pngs
  $pngs = @(Get-ChildItem -LiteralPath $cap -File -Filter '*.png')
  $logs = @(Get-ChildItem -LiteralPath $cap -File | Where-Object { $_.Extension -in '.log','.json','.txt' })
  $all = $pngs + $logs
  $paths = @($all | ForEach-Object { $_.FullName })
  Compress-Archive -Path $paths -DestinationPath $keyZip -CompressionLevel Fastest
}
Write-Host ('key_shots_zip=' + $keyZip)
Write-Host ('key_shots_len=' + (Get-Item -LiteralPath $keyZip).Length)

# list leftover verify chrome
$mine = @(Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue | Where-Object { $_.CommandLine -and $_.CommandLine -like '*chrome_profile_r6*' })
Write-Host ('leftover_r6_chrome=' + $mine.Count)
$svcs = @(Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" -ErrorAction SilentlyContinue | Where-Object { $_.CommandLine -and $_.CommandLine -like '*serve_tmp_r6.ps1*' })
Write-Host ('leftover_r6_server=' + $svcs.Count)

# secondary windows still present?
Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowTitle -match '哔哩哔哩|Grok Bot' } | ForEach-Object {
  Write-Host ('still_open pid=' + $_.Id + ' name=' + $_.ProcessName + ' title=' + $_.MainWindowTitle)
}

Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Text;
public class NativeEndR6 {
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr hWnd, StringBuilder text, int count);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint processId);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }
}
"@
$h = [NativeEndR6]::GetForegroundWindow()
$sb = New-Object System.Text.StringBuilder 512
[void][NativeEndR6]::GetWindowText($h, $sb, 512)
$procId = [uint32]0
[void][NativeEndR6]::GetWindowThreadProcessId($h, [ref]$procId)
$proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
$r = New-Object NativeEndR6+RECT
[void][NativeEndR6]::GetWindowRect($h, [ref]$r)
Write-Host ('END_FG pid=' + $procId + ' name=' + $(if ($proc) { $proc.ProcessName } else {''}) + ' title=' + $sb.ToString() + ' rect=' + $r.Left + ',' + $r.Top + ',' + $r.Right + ',' + $r.Bottom)
$logon = @(Get-CimInstance Win32_Process -Filter "Name='LogonUI.exe'" -ErrorAction SilentlyContinue).Count
Write-Host ('END_LogonUI=' + $logon)
