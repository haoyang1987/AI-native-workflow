$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
if (Test-Path "$W\RUNNING.lock") { Write-Output 'LOCK_EXISTS - not launching'; exit 1 }
New-Item -ItemType Directory -Force "$W\logs" | Out-Null
$a = @(
  '-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',("`"{0}\_runner\run_codex_g2_r2.ps1`"" -f $W),
  '-Phase','G2',
  '-Prompt',("`"{0}\logs\prompt_G2_r2.txt`"" -f $W),
  '-Model','gpt-6.1-sol','-Effort','max','-Speed','default',
  '-Root',("`"{0}`"" -f $W),
  '-Hop','2','-MaxTries','6','-RetryWaitSec','600',
  '-SessionStartOverride','2026-11-12T01:59:15+08:00',
  '-LogTag','G2_r2',
  '-PostScript',("`"{0}\_mcp\post_r2.ps1`"" -f $W),
  '-Validator',("`"{0}\_runner\validate_exit.ps1`"" -f $W)
)
$p = Start-Process -FilePath powershell.exe -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput "$W\logs\runner_r2_stdout.log" -RedirectStandardError "$W\logs\runner_r2_stderr.log"
Add-Content "$W\logs\runner_r2_launch.txt" ("launch(Start-Process)={0} pid={1}" -f (Get-Date -Format o), $p.Id)
Write-Output ("RUNNER_PID={0}" -f $p.Id)
