$ErrorActionPreference='Stop'
$S='C:\Users\Administrator\k2_replica\_g1_flail_r16_stage';$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r16'
$old='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r15\RUNNING.lock'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$S\preflight_r16.ps1"
if($LASTEXITCODE -ne 0){throw 'fresh preflight failed'}
$z=Join-Path $S 'r16_dispatch.zip';if((Get-FileHash $z).Hash.ToLower() -ne '12d0bb21c65a38560cf1fa641ece57d31af2647637d7f64d682f3b150b1aaa0a'){throw 'archive SHA mismatch'}
if(Test-Path $W){throw 'W exists'}
Expand-Archive -LiteralPath $z -DestinationPath $W
$manifest=[IO.File]::ReadAllText("$W\DISPATCH_SHA.json")|ConvertFrom-Json
foreach($x in $manifest.PSObject.Properties){if((Get-FileHash (Join-Path $W $x.Name)).Hash.ToLower() -ne $x.Value){throw "dispatch SHA mismatch $($x.Name)"}}
foreach($f in Get-ChildItem "$W\_runner","$W\_mcp" -Filter *.ps1 -File){$tok=$null;$err=$null;[Management.Automation.Language.Parser]::ParseFile($f.FullName,[ref]$tok,[ref]$err)|Out-Null;if($err.Count){throw ($err|Out-String)}}
New-Item -ItemType Directory -Force "$W\logs" | Out-Null
Copy-Item "$S\PREFLIGHT_r16.json" "$W\logs\PREFLIGHT_r16.json"
foreach($f in @('TASK.md','BRIEF.md')){$path=Join-Path $W $f;[IO.File]::WriteAllBytes($path,[IO.File]::ReadAllBytes($path))}
# Rename-only archive of the approved r15 waiting_ask lock. Do not rewrite bytes. Do not delete official ASK/EXIT.
if((Get-FileHash -LiteralPath $old).Hash.ToLower() -ne '2dc05daa7deb5a0de344863fd37b36dc48eb1a6e4ddcf3fffca4cef3d61f0c8c'){throw 'r15 lock changed before archive'}
$backup=$old+'.r15_answered_'+(Get-Date -Format yyyyMMdd_HHmmssfff)+'.bak'
Move-Item -LiteralPath $old -Destination $backup
if((Get-FileHash -LiteralPath $backup).Hash.ToLower() -ne '2dc05daa7deb5a0de344863fd37b36dc48eb1a6e4ddcf3fffca4cef3d61f0c8c'){throw 'r15 lock archive sha mismatch'}
[IO.File]::WriteAllText("$W\logs\r15_lock_archive.txt",$backup)
$a=@('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"$W\_runner\run_codex_r16.ps1",'-Phase','G1_FLAIL_r16','-Prompt',"$W\logs\prompt_r16.txt",'-Model','gpt-6.2-astra','-Effort','ultra','-Speed','default','-Root',$W,'-Hop','1','-MaxTries','1','-HeartbeatSec','60','-McpCommand',"$W\_mcp\mcp_blender.cmd",'-Validator',"$W\_runner\gate_exit_r16.ps1")
$pp=Start-Process powershell.exe -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput "$W\logs\runner_stdout.log" -RedirectStandardError "$W\logs\runner_stderr.log"
[IO.File]::WriteAllText("$W\logs\runner_launch.txt",("launch={0} pid={1} model=gpt-6.2-astra effort=ultra speed=default new_session=true r15_lock_archive={2}" -f (Get-Date -Format o),$pp.Id,$backup))
Write-Output ('RUNNER_PID='+$pp.Id)
Write-Output ('R15_LOCK_ARCHIVE='+$backup)
