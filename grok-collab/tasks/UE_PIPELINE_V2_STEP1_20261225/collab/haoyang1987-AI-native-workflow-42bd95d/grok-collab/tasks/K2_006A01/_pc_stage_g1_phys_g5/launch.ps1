# Detached launch of the G1_PHYS_G5 runner. No MCP, no Blender.
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
if (Test-Path "$W\RUNNING.lock") { Write-Output 'LOCK_EXISTS - not launching'; exit 1 }
New-Item -ItemType Directory -Force "$W\logs" | Out-Null
$a = @('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"`"$W\_runner\run_codex_g1_phys_g5.ps1`"",'-Phase','G1_PHYS_G5','-Prompt',"`"$W\logs\prompt_G1_PHYS_G5.txt`"",'-Model','gpt-6.1-sol','-Effort','max','-Speed','default','-Root',"`"$W`"",'-Hop','1','-MaxTries','6','-RetryWaitSec','600','-PreScript',"`"$W\_runner\pre.ps1`"",'-PostScript',"`"$W\_runner\post.ps1`"",'-Validator',"`"$W\_runner\validate_exit.ps1`"")
$p = Start-Process -FilePath powershell.exe -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput "$W\logs\runner_stdout.log" -RedirectStandardError "$W\logs\runner_stderr.log"
Add-Content "$W\logs\runner_launch.txt" ("launch(Start-Process)={0} pid={1}" -f (Get-Date -Format o), $p.Id)
Write-Output ("RUNNER_PID={0}" -f $p.Id)
