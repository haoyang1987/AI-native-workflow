$ErrorActionPreference='Stop'
$S='C:\Users\Administrator\k2_replica\_g1_flail_r12_stage';$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r12'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$S\preflight_r12.ps1"
if($LASTEXITCODE -ne 0){throw 'fresh preflight failed'}
$z=Join-Path $S 'r12_dispatch.zip';if((Get-FileHash $z).Hash.ToLower() -ne '5abe611d06829d46dfcfa7c9744680a9e3d6aadc376016027c0163c759b6627b'){throw 'archive SHA mismatch'}
if(Test-Path $W){throw 'W exists'}
Expand-Archive -LiteralPath $z -DestinationPath $W
$manifest=[IO.File]::ReadAllText("$W\DISPATCH_SHA.json")|ConvertFrom-Json
foreach($x in $manifest.PSObject.Properties){if((Get-FileHash (Join-Path $W $x.Name)).Hash.ToLower() -ne $x.Value){throw "dispatch SHA mismatch $($x.Name)"}}
foreach($f in Get-ChildItem "$W\_runner","$W\_mcp" -Filter *.ps1 -File){$tok=$null;$err=$null;[Management.Automation.Language.Parser]::ParseFile($f.FullName,[ref]$tok,[ref]$err)|Out-Null;if($err.Count){throw ($err|Out-String)}}
Copy-Item "$S\PREFLIGHT_r12.json" "$W\logs\PREFLIGHT_r12.json"
# Real byte writes establish TASK before BRIEF without changing their content.
foreach($f in @('TASK.md','BRIEF.md')){$path=Join-Path $W $f;[IO.File]::WriteAllBytes($path,[IO.File]::ReadAllBytes($path))}
$old='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11\RUNNING.lock'
if((Get-FileHash $old).Hash.ToLower() -ne 'c8eb0eb62c4f058c2ee7e62f7a98456ae6111c38a2335eb71604dcbcc08e9e48'){throw 'old lock changed'}
$backup=$old+'.r11_answered_'+(Get-Date -Format yyyyMMdd_HHmmssfff)+'.bak'
Move-Item -LiteralPath $old -Destination $backup
[IO.File]::WriteAllText("$W\logs\r11_lock_archive.txt",$backup)
$a=@('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"$W\_runner\run_codex_r12.ps1",'-Phase','G1_FLAIL_r12','-Prompt',"$W\logs\prompt_r12.txt",'-Model','gpt-6.2-astra','-Effort','ultra','-Speed','default','-Root',$W,'-Hop','1','-MaxTries','1','-HeartbeatSec','60','-McpCommand',"$W\_mcp\mcp_blender.cmd",'-Validator',"$W\_runner\gate_exit_r12.ps1")
$pp=Start-Process powershell.exe -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput "$W\logs\runner_stdout.log" -RedirectStandardError "$W\logs\runner_stderr.log"
[IO.File]::WriteAllText("$W\logs\runner_launch.txt",("launch={0} pid={1} model=gpt-6.2-astra effort=ultra speed=default new_session=true" -f (Get-Date -Format o),$pp.Id))
Write-Output ('RUNNER_PID='+$pp.Id);Write-Output ('R11_LOCK_ARCHIVE='+$backup)
