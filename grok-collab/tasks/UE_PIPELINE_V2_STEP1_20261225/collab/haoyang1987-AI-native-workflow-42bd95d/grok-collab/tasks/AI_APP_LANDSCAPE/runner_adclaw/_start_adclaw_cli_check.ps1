$rd = 'C:\Users\Administrator\ai_app_landscape_adclaw'
$runner = "$rd\run_adclaw_cli_check.ps1"
$pidFile = "$rd\codex_adclaw_cli_check_wrapper.pid"
if (Test-Path $pidFile) { $old = [int]((Get-Content $pidFile -Raw).Trim()); $pr = Get-Process -Id $old -ErrorAction SilentlyContinue; if ($pr -and $pr.ProcessName -match 'powershell') { Write-Output ("ALREADY_RUNNING pid={0}" -f $old); exit 0 } }
$p = Start-Process -FilePath powershell.exe -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',$runner,'-model','gpt-6.1-sol','-effort','max') -WorkingDirectory $rd -WindowStyle Hidden -PassThru
Write-Output ("STARTED pid={0}" -f $p.Id)
