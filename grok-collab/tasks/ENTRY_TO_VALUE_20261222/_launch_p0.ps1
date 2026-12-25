$n='D:\orca\playable-studio\entry_to_value_p0_20261222'
if (Test-Path "$n\_exec_start.txt") { 'ALREADY STARTED'; Get-Content "$n\_exec_start.txt"; exit 3 }
$r = Start-Process powershell.exe -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"$n\_run_p0.ps1") -WindowStyle Hidden -PassThru
"launcher_started runner=$($r.Id) at $(Get-Date -Format o)"
