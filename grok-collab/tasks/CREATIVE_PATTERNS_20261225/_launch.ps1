# Launcher for creative patterns stage 0 (JAR-120). Research task: does not take ue.lock.
# Refuses if already started, if any Unreal process is running, if ue.lock is held,
# if 19136 final PIDs 4264/32972 are alive, or if playable-studio / K2 asset lib locks are running/waiting_ask.
$n='D:\orca\playable-studio\creative_patterns_stage0_20261225'
if (Test-Path -LiteralPath "$n\_exec_start.txt") { 'REFUSE: ALREADY STARTED'; Get-Content -LiteralPath "$n\_exec_start.txt"; exit 3 }
if (Test-Path -LiteralPath "$n\RUNNING.lock") { 'REFUSE: LOCK EXISTS'; exit 5 }
$ue = @(Get-Process | Where-Object { $_.ProcessName -like 'Unreal*' })
if ($ue.Count -gt 0) { 'REFUSE: UE RUNNING'; $ue | Select-Object Id,ProcessName,StartTime | Format-Table -Auto | Out-String; exit 4 }
if (Test-Path -LiteralPath 'D:\K2_AssetLib\_queue\ue.lock') { 'REFUSE: UE LOCK HELD'; Get-Content -LiteralPath 'D:\K2_AssetLib\_queue\ue.lock'; exit 6 }
$old = @(Get-Process -Id 4264,32972 -ErrorAction SilentlyContinue)
if ($old.Count -gt 0) { 'REFUSE: 19136 PROCESS STILL ALIVE'; $old | Select-Object Id,ProcessName | Format-Table -Auto | Out-String; exit 8 }
$busy = @()
foreach ($root in @('D:\orca\playable-studio','D:\K2_AssetLib\_db\_runs')) {
 foreach ($dir in @(Get-ChildItem -LiteralPath $root -Directory -ErrorAction SilentlyContinue)) {
  $f = Join-Path $dir.FullName 'RUNNING.lock'
  if ((Test-Path -LiteralPath $f) -and ($dir.FullName -ne $n)) {
    try { $j = Get-Content -LiteralPath $f -Raw -Encoding UTF8 | ConvertFrom-Json; $s = $j.state; if (-not $s) { $s = $j.status }; if ($s -in @('running','waiting_ask')) { $busy += "$($dir.FullName)=$s" } } catch { }
  }
 }
}
if ($busy.Count -gt 0) { 'REFUSE: OTHER TASK RUNNING'; $busy; exit 7 }
$r = Start-Process powershell.exe -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"$n\_run_codex.ps1") -WindowStyle Hidden -PassThru
"launcher_started runner=$($r.Id) at $(Get-Date -Format o)"
