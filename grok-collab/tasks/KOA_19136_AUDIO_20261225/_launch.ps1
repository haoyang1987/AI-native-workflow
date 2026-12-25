# Launcher for 19136 audio v1 (JAR-121). Audio-only task: does not take ue.lock.
# Refuses if already started, if this dir already has a lock, or if any playable-studio / K2 asset lib lock is running/waiting_ask
# (in particular creative_patterns_stage0_20261225 / JAR-120 must be finished first).
$n='D:\orca\playable-studio\ue_koa_19136_truck_audio_v1_20261225'
if (Test-Path -LiteralPath "$n\_exec_start.txt") { 'REFUSE: ALREADY STARTED'; Get-Content -LiteralPath "$n\_exec_start.txt"; exit 3 }
if (Test-Path -LiteralPath "$n\RUNNING.lock") { 'REFUSE: LOCK EXISTS'; exit 5 }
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
