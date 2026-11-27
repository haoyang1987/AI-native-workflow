# Detached launch of CACHE_DYNAMIC_r1 dispatch runner. MUST NOT auto-start Blender/MCP/host.
$W='C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726'
if (Test-Path "$W\RUNNING.lock") { Write-Output 'LOCK_EXISTS - not launching'; exit 1 }
New-Item -ItemType Directory -Force "$W\logs" | Out-Null
$a = @('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"`"$W\_runner\run_codex_cache_dynamic_r1.ps1`"","-Phase",'CACHE_DYNAMIC_r1','-Prompt',"`"$W\logs\prompt_CACHE_DYNAMIC_r1.txt`"","-Model",'gpt-6-astra','-Effort','ultra','-Speed','default','-Root',"`"$W`"","-Hop",'1','-MaxTries','6','-RetryWaitSec','600','-PreScript',"`"$W\_runner\pre.ps1`"","-PostScript","`"$W\_runner\post.ps1`"","-Validator","`"$W\_runner\validate_exit.ps1`"")
$p = Start-Process -FilePath powershell.exe -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput "$W\logs\runner_stdout.log" -RedirectStandardError "$W\logs\runner_stderr.log"
Add-Content "$W\logs\runner_launch.txt" ("launch(Start-Process)={0} pid={1}" -f (Get-Date -Format o), $p.Id)
Write-Output ("RUNNER_PID={0}" -f $p.Id)
