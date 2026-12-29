# Launcher for asset library machine-check recheck (ue_assetlib_recheck_20261226).
# Refuses if already started, if this task lock exists, if ue.lock exists, if UE is running,
# or if another task lock is running/waiting_ask.
$n='D:\orca\playable-studio\ue_assetlib_recheck_20261226'
if (Test-Path -LiteralPath "$n\_exec_start.txt") { 'REFUSE: ALREADY STARTED'; Get-Content -LiteralPath "$n\_exec_start.txt"; exit 3 }
if (Test-Path -LiteralPath "$n\RUNNING.lock") { 'REFUSE: LOCK EXISTS'; exit 5 }
if (Test-Path -LiteralPath 'D:\K2_AssetLib\_queue\ue.lock') { 'REFUSE: UE LOCK EXISTS'; Get-Content -LiteralPath 'D:\K2_AssetLib\_queue\ue.lock' -Encoding UTF8; exit 6 }
$ue = @(Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match 'UnrealEditor' })
if ($ue.Count -gt 0) { 'REFUSE: UE RUNNING'; $ue | Select-Object Id,ProcessName,StartTime | Format-Table -Auto | Out-String; exit 8 }
$busy = @()
foreach ($root in @('D:\orca\playable-studio','D:\K2_AssetLib\_db\_runs')) {
 foreach ($dir in @(Get-ChildItem -LiteralPath $root -Directory -ErrorAction SilentlyContinue)) {
  foreach ($f in @(Get-ChildItem -LiteralPath $dir.FullName -Filter 'RUNNING*.lock' -File -ErrorAction SilentlyContinue)) {
    if ($dir.FullName -ne $n) {
      try { $j = Get-Content -LiteralPath $f.FullName -Raw -Encoding UTF8 | ConvertFrom-Json; $s = $j.state; if (-not $s) { $s = $j.status }; if (-not $s) { $s = 'running' }; if ($s -in @('running','waiting_ask')) { $busy += "$($f.FullName)=$s" } } catch { $busy += "$($f.FullName)=unreadable" }
    }
  }
 }
}
if ($busy.Count -gt 0) { 'REFUSE: OTHER TASK RUNNING'; $busy; exit 7 }
$r = Start-Process powershell.exe -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"$n\_run_codex.ps1") -WindowStyle Hidden -PassThru
"launcher_started runner=$($r.Id) at $(Get-Date -Format o)"
