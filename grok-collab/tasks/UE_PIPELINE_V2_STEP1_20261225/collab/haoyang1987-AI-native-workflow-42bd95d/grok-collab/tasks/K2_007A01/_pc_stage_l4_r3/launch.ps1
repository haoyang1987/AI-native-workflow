# Detached launch of the 007 L4 r3 runner (Start-Process, hidden). Do not use WMI.
$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r3'
if (Test-Path "$W\RUNNING.lock") { Write-Output 'LOCK_EXISTS - not launching'; exit 1 }
New-Item -ItemType Directory -Force "$W\logs" | Out-Null
$a = @('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',("`"{0}\_runner\run_codex_l4.ps1`"" -f $W),'-Phase','L4','-Prompt',("`"{0}\logs\prompt_L4.txt`"" -f $W),'-Model','gpt-6.2-sol','-Effort','max','-Speed','default','-Root',("`"{0}`"" -f $W),'-Hop','1','-MaxTries','6','-RetryWaitSec','600','-McpCommand',("`"{0}\_mcp\mcp_blender.cmd`"" -f $W),'-PreScript',("`"{0}\_mcp\pre.ps1`"" -f $W),'-PostScript',("`"{0}\_mcp\post.ps1`"" -f $W),'-Validator',("`"{0}\_runner\validate_exit.ps1`"" -f $W))
$p = Start-Process -FilePath powershell.exe -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput "$W\logs\runner_stdout.log" -RedirectStandardError "$W\logs\runner_stderr.log"
Add-Content "$W\logs\runner_launch.txt" ("launch(Start-Process)={0} pid={1} model=gpt-6.2-sol effort=max speed=default" -f (Get-Date -Format o), $p.Id)
Write-Output ("RUNNER_PID={0}" -f $p.Id)
