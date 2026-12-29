$ErrorActionPreference='Stop'
$S='C:\Users\Administrator\k2_replica\_g1_flail_r19_stage';$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r19'
$old='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r18\RUNNING.lock'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$S\preflight_r19.ps1"
if($LASTEXITCODE -ne 0){throw 'fresh preflight failed'}
$z=Join-Path $S 'r19_dispatch.zip';if((Get-FileHash $z).Hash.ToLower() -ne '170cb1a9651a5549e481bb21403eb6f2170cd66b8098f7f1eac68de13d648502'){throw 'archive SHA mismatch'}
if(Test-Path $W){throw 'W exists'}
Expand-Archive -LiteralPath $z -DestinationPath $W
$manifest=[IO.File]::ReadAllText("$W\DISPATCH_SHA.json")|ConvertFrom-Json
foreach($x in $manifest.PSObject.Properties){if((Get-FileHash (Join-Path $W $x.Name)).Hash.ToLower() -ne $x.Value){throw "dispatch SHA mismatch $($x.Name)"}}
foreach($f in Get-ChildItem "$W\_runner","$W\_mcp" -Filter *.ps1 -File){$tok=$null;$err=$null;[Management.Automation.Language.Parser]::ParseFile($f.FullName,[ref]$tok,[ref]$err)|Out-Null;if($err.Count){throw ($err|Out-String)}}
New-Item -ItemType Directory -Force "$W\logs" | Out-Null
Copy-Item "$S\PREFLIGHT_r19.json" "$W\logs\PREFLIGHT_r19.json"
# Preserve known rename-only archive pointers so the validator can still freeze them.
[IO.File]::WriteAllText("$W\logs\r15_lock_archive.txt",'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\RUNNING.lock.r15_answered_20261124_183419555.bak')
[IO.File]::WriteAllText("$W\logs\r16_lock_archive.txt",'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r16\RUNNING.lock.r16_answered_20261124_212512838.bak')
[IO.File]::WriteAllText("$W\logs\r17_lock_archive.txt",'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r17\RUNNING.lock.r17_answered_20261124_231843261.bak')
foreach($f in @('TASK.md','BRIEF.md')){$path=Join-Path $W $f;[IO.File]::WriteAllBytes($path,[IO.File]::ReadAllBytes($path))}
# Rename-only archive of the approved r18 waiting_ask lock. Do not rewrite bytes. Do not delete official ASK/EXIT.
if((Get-FileHash -LiteralPath $old).Hash.ToLower() -ne '0ef125f5fc908dcc60c28a32297cff7b92b8f694a1167640a85d7642d86ab245'){throw 'r18 lock changed before archive'}
$backup=$old+'.r18_answered_'+(Get-Date -Format yyyyMMdd_HHmmssfff)+'.bak'
Move-Item -LiteralPath $old -Destination $backup
if((Get-FileHash -LiteralPath $backup).Hash.ToLower() -ne '0ef125f5fc908dcc60c28a32297cff7b92b8f694a1167640a85d7642d86ab245'){throw 'r18 lock archive sha mismatch'}
[IO.File]::WriteAllText("$W\logs\r18_lock_archive.txt",$backup)
$a=@('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"$W\_runner\run_codex_r19.ps1",'-Phase','G1_FLAIL_r19','-Prompt',"$W\logs\prompt_r19.txt",'-Model','gpt-6.2-astra','-Effort','ultra','-Speed','default','-Root',$W,'-Hop','1','-MaxTries','6','-RetryWaitSec','600','-HeartbeatSec','60','-McpCommand',"$W\_mcp\mcp_blender.cmd",'-Validator',"$W\_runner\gate_exit_r19.ps1")
$pp=Start-Process powershell.exe -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput "$W\logs\runner_stdout.log" -RedirectStandardError "$W\logs\runner_stderr.log"
[IO.File]::WriteAllText("$W\logs\runner_launch.txt",("launch={0} pid={1} model=gpt-6.2-astra effort=ultra speed=default new_session=true r18_lock_archive={2}" -f (Get-Date -Format o),$pp.Id,$backup))
Write-Output ('RUNNER_PID='+$pp.Id)
Write-Output ('R18_LOCK_ARCHIVE='+$backup)
