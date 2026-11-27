# move 21:26 prescript abort evidence; leave official packed prompt
$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11'
$dst=Join-Path $W 'logs\abort_20261117_2126_prescript'
New-Item -ItemType Directory -Force $dst | Out-Null
$names=@(
  'codex_G1_FLAIL_r11_exec.log',
  'codex_G1_FLAIL_r11_prompt_final.txt',
  'POST.err.log','POST.out.log',
  'PRE.err.log','PRE.out.log',
  'RUNNER_G1_FLAIL_r11_DONE.flag',
  'runner_launch.txt','runner_stderr.log','runner_stdout.log',
  'SESSION_G1_FLAIL_r11_START.txt',
  'VALIDATE.err.log','VALIDATE.out.log'
)
foreach($n in $names){
  $s=Join-Path $W ("logs\" + $n)
  if(Test-Path -LiteralPath $s){
    Move-Item -LiteralPath $s -Destination (Join-Path $dst $n)
    Write-Output ("MOVED " + $n)
  } else { Write-Output ("MISSING " + $n) }
}
if(Test-Path "$W\RUNNING.lock"){ throw 'UNEXPECTED_LIVE_LOCK' }
if(Test-Path "$W\EXIT_G1_FLAIL_r11.json"){ throw 'UNEXPECTED_EXIT' }
if(Test-Path "$W\ASK_G1_FLAIL_r11.json"){ throw 'UNEXPECTED_ASK' }
Write-Output 'ABORT_MOVED_OK'
Get-ChildItem (Join-Path $W 'logs') | ForEach-Object { Write-Output ("LEFT " + $_.Name) }
