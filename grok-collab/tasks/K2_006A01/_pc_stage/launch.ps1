# Detached launch of the runner (Start-Process, hidden). WMI Win32_Process.Create gave access denied on this PC (16:35), not used.
$W='C:\Users\Administrator\k2_replica\K2_006A01_layout_r1'
if (Test-Path "$W\RUNNING.lock") { Write-Output 'LOCK_EXISTS - not launching'; exit 1 }
$a = @('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"`"$W\_runner\run_codex_layout.ps1`"",'-Phase','L','-Prompt',"`"$W\logs\prompt_L.txt`"",'-Model','gpt-6-astra','-Effort','ultra','-Speed','default','-Root',"`"$W`"",'-Hop','1','-MaxTries','6','-RetryWaitSec','600','-McpCommand',"`"$W\_mcp\mcp_blender.cmd`"",'-PreScript',"`"$W\_mcp\pre.ps1`"",'-PostScript',"`"$W\_mcp\post.ps1`"",'-Validator',"`"$W\_runner\validate_exit.ps1`"")
$p = Start-Process -FilePath powershell.exe -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput "$W\logs\runner_stdout.log" -RedirectStandardError "$W\logs\runner_stderr.log"
Add-Content "$W\logs\runner_launch.txt" ("launch(Start-Process)={0} pid={1}" -f (Get-Date -Format o), $p.Id)
Write-Output ("RUNNER_PID={0}" -f $p.Id)
