# Hidden detached start for run_k2b_v0_2_9.ps1 (ASCII). Refuses if RUNNING.lock exists. Prints wrapper PID.
foreach ($lk in @('C:\Users\Administrator\k2b_v0_2_9\RUNNING.lock','C:\Users\Administrator\playable_k2\k2b_v0_2_9\RUNNING.lock')) { if (Test-Path $lk) { 'NOT_STARTED RUNNING.lock exists: ' + $lk + ' :: ' + (Get-Content -Raw $lk).Trim(); exit 9 } }
$p = Start-Process powershell.exe -ArgumentList '-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File','C:\Users\Administrator\k2b_v0_2_9\run_k2b_v0_2_9.ps1' -WorkingDirectory 'C:\Users\Administrator\k2b_v0_2_9' -WindowStyle Hidden -PassThru
'STARTED wrapper_pid=' + $p.Id
