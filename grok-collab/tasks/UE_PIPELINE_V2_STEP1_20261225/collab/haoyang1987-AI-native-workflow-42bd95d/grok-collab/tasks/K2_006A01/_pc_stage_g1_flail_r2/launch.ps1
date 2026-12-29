# Detached launch of the G1_FLAIL_r2 runner (Start-Process, hidden). Do not use WMI.
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2'
if (Test-Path "$W\RUNNING.lock") { Write-Output 'LOCK_EXISTS - not launching'; exit 1 }
New-Item -ItemType Directory -Force "$W\logs" | Out-Null
$a = @('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"`"$W\_runner\run_codex_g1_flail_r2.ps1`"",'-Phase','G1_FLAIL_r2','-Prompt',"`"$W\logs\prompt_G1_FLAIL_r2.txt`"",'-Model','gpt-6-astra','-Effort','ultra','-Speed','default','-Root',"`"$W`"",'-Hop','2','-MaxTries','6','-RetryWaitSec','600','-McpCommand',"`"$W\_mcp\mcp_blender.cmd`"",'-PreScript',"`"$W\_mcp\pre.ps1`"",'-PostScript',"`"$W\_mcp\post.ps1`"",'-Validator',"`"$W\_runner\validate_exit.ps1`"")
$p = Start-Process -FilePath powershell.exe -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput "$W\logs\runner_stdout.log" -RedirectStandardError "$W\logs\runner_stderr.log"
Add-Content "$W\logs\runner_launch.txt" ("launch(Start-Process)={0} pid={1}" -f (Get-Date -Format o), $p.Id)
Write-Output ("RUNNER_PID={0}" -f $p.Id)
