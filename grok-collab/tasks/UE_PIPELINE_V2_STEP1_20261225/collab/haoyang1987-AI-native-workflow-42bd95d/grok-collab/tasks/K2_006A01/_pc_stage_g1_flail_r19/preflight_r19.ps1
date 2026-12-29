param([string]$Stage='C:\Users\Administrator\k2_replica\_g1_flail_r19_stage')
$ErrorActionPreference='Stop'
function Sha($p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()}
$R='C:\Users\Administrator\k2_replica';$W=Join-Path $R 'K2_006A01_greybox_g1_flail_r19'
$r18=Join-Path $R 'K2_006A01_greybox_g1_flail_r18'
$live=@(Get-CimInstance Win32_Process|Where-Object {$_.ProcessId -ne $PID -and $_.Name -match '^(python|pythonw|powershell|pwsh|codex|cmd|blender)(\.exe)?$' -and $_.CommandLine -match 'K2_00[67]A01'})
if($live.Count){$live|Select-Object ProcessId,CreationDate,Name,CommandLine|ConvertTo-Json;throw '006/007 live process conflict'}
if(@(Get-Process blender -ErrorAction SilentlyContinue).Count){throw 'Blender active; no takeover'}
try { $lis=@(Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue) } catch { $lis=@() }
if($lis.Count){throw '9876 busy'}
if(Test-Path $W){throw 'new W already exists'}
$lock=Join-Path $r18 'RUNNING.lock'
if(-not (Test-Path -LiteralPath $lock)){throw 'r18 waiting_ask lock missing'}
$lockSha=Sha $lock
if($lockSha -ne '0ef125f5fc908dcc60c28a32297cff7b92b8f694a1167640a85d7642d86ab245'){throw "r18 lock sha changed: $lockSha"}
$j=[IO.File]::ReadAllText($lock)|ConvertFrom-Json
if($j.state -ne 'waiting_ask'){throw "r18 lock state=$($j.state) not waiting_ask"}
if($j.session -ne '01a20e23-4bfe-7cb3-9197-77438456913e'){throw 'r18 lock session changed'}
$r17arch='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r17\RUNNING.lock.r17_answered_20261124_231843261.bak'
if(-not (Test-Path -LiteralPath $r17arch)){throw 'r17 lock archive missing'}
$r17archSha=Sha $r17arch
if($r17archSha -ne '82a6a3faa7d923b65d4d758e0e818cbcc632bc4138c8005b0d5bc1ef4bf62197'){throw "r17 lock archive sha changed: $r17archSha"}
$r16arch='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r16\RUNNING.lock.r16_answered_20261124_212512838.bak'
if(-not (Test-Path -LiteralPath $r16arch)){throw 'r16 lock archive missing'}
$r16archSha=Sha $r16arch
if($r16archSha -ne 'a9934cc9ec1a145b8cbb0699c1028fbd81d43e03adfe8cfb4fb8b607924da2df'){throw "r16 lock archive sha changed: $r16archSha"}
$r7lock=Join-Path $R 'K2_007A01_rerender_rg5\RUNNING.lock'
if(Test-Path -LiteralPath $r7lock){throw '007 RG5 live RUNNING.lock still present'}
$rg6=Join-Path $R 'K2_007A01_rerender_rg6'
if(Test-Path -LiteralPath $rg6){
  if(Test-Path -LiteralPath (Join-Path $rg6 'RUNNING.lock')){throw '007 RG6 live RUNNING.lock present'}
}
$meta=Join-Path $env:USERPROFILE '.codex\models_cache.json';$m=[IO.File]::ReadAllText($meta,[Text.Encoding]::UTF8)|ConvertFrom-Json
$mm=@($m.models|Where-Object {$_.slug -eq 'gpt-6.2-astra'})
if($mm.Count -ne 1 -or @($mm[0].supported_reasoning_levels.effort) -notcontains 'ultra'){throw 'required model/effort unavailable'}
$cfg=Join-Path $env:USERPROFILE '.codex\config.toml';$tier=@(Select-String -LiteralPath $cfg -Pattern '^\s*service_tier\s*=\s*"default"\s*$')
if($tier.Count -lt 1){throw 'default service tier not confirmed'}
$inputs=[IO.File]::ReadAllText((Join-Path $Stage 'INPUT_LOCKS_r19.json'),[Text.Encoding]::UTF8)|ConvertFrom-Json
$checked=@();foreach($i in $inputs.items){if($i.pc_path){$actual=Sha $i.pc_path;if($actual -ne $i.sha256){throw "input mismatch $($i.name): $actual"};$checked+=@{name=$i.name;path=$i.pc_path;sha256=$actual}}}
$hostName=$env:COMPUTERNAME
$o=[ordered]@{result='PREFLIGHT_OK';at=(Get-Date -Format o);model=$mm[0].slug;effort='ultra';speed='default';host=$hostName;model_file_time=(Get-Item $meta).LastWriteTime.ToString('o');listener_count=0;task_live_count=0;blender_count=0;checked=$checked;r18_lock_sha=$lockSha;r18_lock_state=$j.state;r18_lock_session=$j.session;r18_work_sha=(Sha (Join-Path $r18 'work\K2_006A01_greybox_g1_flail.blend'));r17_lock_archive_sha=$r17archSha;r16_lock_archive_sha=$r16archSha}
[IO.File]::WriteAllText((Join-Path $Stage 'PREFLIGHT_r19.json'),($o|ConvertTo-Json -Depth 8),(New-Object Text.UTF8Encoding $false))
Write-Output ('PREFLIGHT_OK at='+$o.at+' inputs='+$checked.Count+' model='+$mm[0].slug+' ultra/default host='+$hostName+' 9876=free r18_lock=waiting_ask r18_work='+$o.r18_work_sha)
