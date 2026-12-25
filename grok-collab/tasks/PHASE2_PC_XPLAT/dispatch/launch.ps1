$ErrorActionPreference = 'Stop'
$Root = 'C:\Users\Administrator\phase2_pc\dispatch'
$runner = Join-Path $Root 'run_codex_xplat.ps1'
$prompt = Join-Path $Root 'prompt_XPLAT.txt'
$log = Join-Path $Root 'logs\launcher_xplat.out.log'
New-Item -ItemType Directory -Force (Join-Path $Root 'logs') | Out-Null
$args = @(
  '-NoProfile','-ExecutionPolicy','Bypass','-File',$runner,
  '-Phase','XPLAT',
  '-Prompt',$prompt,
  '-Model','gpt-6.2-astra',
  '-Effort','ultra',
  '-Speed','default',
  '-Hop','1',
  '-Root',$Root,
  '-Repo','C:\Users\Administrator\phase2_pc\AI-native-workflow',
  '-Validator',(Join-Path $Root 'validate_exit.ps1')
)
$p = Start-Process -FilePath powershell.exe -ArgumentList $args -WorkingDirectory $Root -WindowStyle Hidden -PassThru -RedirectStandardOutput $log -RedirectStandardError (Join-Path $Root 'logs\launcher_xplat.err.log')
"launcher_pid=$($p.Id)"
Set-Content -Path (Join-Path $Root 'logs\launcher_pid.txt') -Value $p.Id -Encoding ASCII
