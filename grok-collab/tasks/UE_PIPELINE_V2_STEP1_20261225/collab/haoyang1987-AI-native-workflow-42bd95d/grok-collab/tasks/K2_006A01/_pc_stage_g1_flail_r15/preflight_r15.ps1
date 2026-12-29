param([string]$Stage='C:\Users\Administrator\k2_replica\_g1_flail_r15_stage')
$ErrorActionPreference='Stop'
function Sha($p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()}
$R='C:\Users\Administrator\k2_replica';$W=Join-Path $R 'K2_006A01_greybox_g1_flail_r15'
$r14=Join-Path $R 'K2_006A01_greybox_g1_flail_r14'
$live=@(Get-CimInstance Win32_Process|Where-Object {$_.ProcessId -ne $PID -and $_.Name -match '^(python|pythonw|powershell|pwsh|codex|cmd|blender)(\.exe)?$' -and $_.CommandLine -match 'K2_00[67]A01'})
if($live.Count){$live|Select-Object ProcessId,CreationDate,Name,CommandLine|ConvertTo-Json;throw '006/007 live process conflict'}
if(@(Get-Process blender -ErrorAction SilentlyContinue).Count){throw 'Blender active; no takeover'}
try { $lis=@(Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue) } catch { $lis=@() }
if($lis.Count){throw '9876 busy'}
if(Test-Path $W){throw 'new W already exists'}
$lock=Join-Path $r14 'RUNNING.lock'
if(-not (Test-Path -LiteralPath $lock)){throw 'r14 waiting_ask lock missing'}
$lockSha=Sha $lock
if($lockSha -ne 'cdb5b10d8b77a305c1542882e0971095216241d9db3c967ad8eccc04b178598f'){throw "r14 lock sha changed: $lockSha"}
$j=[IO.File]::ReadAllText($lock)|ConvertFrom-Json
if($j.state -ne 'waiting_ask'){throw "r14 lock state=$($j.state) not waiting_ask"}
if($j.session -ne '01a206e8-6d91-7af3-acb5-dcfc974486e0'){throw 'r14 lock session changed'}
$meta=Join-Path $env:USERPROFILE '.codex\models_cache.json';$m=[IO.File]::ReadAllText($meta,[Text.Encoding]::UTF8)|ConvertFrom-Json
$mm=@($m.models|Where-Object {$_.slug -eq 'gpt-6.2-astra'})
if($mm.Count -ne 1 -or @($mm[0].supported_reasoning_levels.effort) -notcontains 'ultra'){throw 'required model/effort unavailable'}
$cfg=Join-Path $env:USERPROFILE '.codex\config.toml';$tier=@(Select-String -LiteralPath $cfg -Pattern '^\s*service_tier\s*=\s*"default"\s*$')
if($tier.Count -lt 1){throw 'default service tier not confirmed'}
$inputs=[IO.File]::ReadAllText((Join-Path $Stage 'INPUT_LOCKS_r15.json'),[Text.Encoding]::UTF8)|ConvertFrom-Json
$checked=@();foreach($i in $inputs.items){if($i.pc_path){$actual=Sha $i.pc_path;if($actual -ne $i.sha256){throw "input mismatch $($i.name): $actual"};$checked+=@{name=$i.name;path=$i.pc_path;sha256=$actual}}}
$hostName=$env:COMPUTERNAME
$o=[ordered]@{result='PREFLIGHT_OK';at=(Get-Date -Format o);model=$mm[0].slug;effort='ultra';speed='default';host=$hostName;model_file_time=(Get-Item $meta).LastWriteTime.ToString('o');listener_count=0;task_live_count=0;blender_count=0;checked=$checked;r14_lock_sha=$lockSha;r14_lock_state=$j.state;r14_work_sha=(Sha (Join-Path $r14 'work\K2_006A01_greybox_g1_flail.blend'))}
[IO.File]::WriteAllText((Join-Path $Stage 'PREFLIGHT_r15.json'),($o|ConvertTo-Json -Depth 8),(New-Object Text.UTF8Encoding $false))
Write-Output ('PREFLIGHT_OK at='+$o.at+' inputs='+$checked.Count+' model='+$mm[0].slug+' ultra/default host='+$hostName+' 9876=free r14_lock=waiting_ask r14_work='+$o.r14_work_sha)
