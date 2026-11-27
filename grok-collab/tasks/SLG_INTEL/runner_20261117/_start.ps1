$rd = 'C:\Users\Administrator\slg_intel\run_20261117'
if (Test-Path "$rd\wrapper.pid") { $o = Get-Content "$rd\wrapper.pid"; if (Get-Process -Id $o -ErrorAction SilentlyContinue) { "ALREADY_RUNNING $o"; exit 0 } }
$p = Start-Process -FilePath powershell.exe -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"$rd\run_slg.ps1") -WorkingDirectory $rd -WindowStyle Hidden -PassThru
"STARTED pid=$($p.Id)"
