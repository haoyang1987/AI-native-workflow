# Detached launch of the K2_006A01 STITCH_PHYS runner (Start-Process, hidden). Do not use WMI.
# No MCP host, no port 9876 check, no Blender start or kill.
$W='C:\Users\Administrator\k2_replica\K2_006A01_stitch_phys'
if (Test-Path "$W\RUNNING.lock") { Write-Output 'LOCK_EXISTS - not launching'; exit 1 }
New-Item -ItemType Directory -Force "$W\logs" | Out-Null
$a = @('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"`"$W\_runner\run_codex_stitch.ps1`"",'-Phase','STITCH','-Prompt',"`"$W\logs\prompt_STITCH.txt`"",'-Model','gpt-6.1-sol','-Effort','max','-Speed','default','-Root',"`"$W`"",'-Hop','1','-MaxTries','6','-RetryWaitSec','600','-PostScript',"`"$W\_runner\post.ps1`"",'-Validator',"`"$W\_runner\validate_exit.ps1`"")
$p = Start-Process -FilePath powershell.exe -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput "$W\logs\runner_stdout.log" -RedirectStandardError "$W\logs\runner_stderr.log"
Add-Content "$W\logs\runner_launch.txt" ("launch(Start-Process)={0} pid={1}" -f (Get-Date -Format o), $p.Id)
Write-Output ("RUNNER_PID={0}" -f $p.Id)
