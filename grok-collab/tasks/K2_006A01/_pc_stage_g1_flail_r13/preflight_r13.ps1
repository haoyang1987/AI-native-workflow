param([string]$Stage='C:\Users\Administrator\k2_replica\_g1_flail_r13_stage')
$ErrorActionPreference='Stop'
function Sha($p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()}
$R='C:\Users\Administrator\k2_replica';$W=Join-Path $R 'K2_006A01_greybox_g1_flail_r13'
$live=@(Get-CimInstance Win32_Process|Where-Object {$_.ProcessId -ne $PID -and $_.Name -match '^(python|pythonw|powershell|pwsh|codex|cmd|blender)(\.exe)?$' -and $_.CommandLine -match 'K2_00[67]A01'})
if($live.Count){$live|Select-Object ProcessId,CreationDate,Name,CommandLine|ConvertTo-Json;throw '006/007 live process conflict'}
if(@(Get-Process blender -ErrorAction SilentlyContinue).Count){throw 'Blender active; no takeover'}
try { $lis=@(Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue) } catch { $lis=@() }
if($lis.Count){throw '9876 busy'}
if(Test-Path $W){throw 'new W already exists'}
$r12=Join-Path $R 'K2_006A01_greybox_g1_flail_r12'
if(Test-Path (Join-Path $r12 'RUNNING.lock')){throw 'r12 live RUNNING.lock reappeared'}
$meta=Join-Path $env:USERPROFILE '.codex\models_cache.json';$m=[IO.File]::ReadAllText($meta,[Text.Encoding]::UTF8)|ConvertFrom-Json
$mm=@($m.models|Where-Object {$_.slug -eq 'gpt-6.2-astra'})
if($mm.Count -ne 1 -or @($mm[0].supported_reasoning_levels.effort) -notcontains 'ultra'){throw 'required model/effort unavailable'}
$cfg=Join-Path $env:USERPROFILE '.codex\config.toml';$tier=@(Select-String -LiteralPath $cfg -Pattern '^\s*service_tier\s*=\s*"default"\s*$')
if($tier.Count -lt 1){throw 'default service tier not confirmed'}
$inputs=[IO.File]::ReadAllText((Join-Path $Stage 'INPUT_LOCKS_r13.json'),[Text.Encoding]::UTF8)|ConvertFrom-Json
$checked=@();foreach($i in $inputs.items){if($i.pc_path){$actual=Sha $i.pc_path;if($actual -ne $i.sha256){throw "input mismatch $($i.name): $actual"};$checked+=@{name=$i.name;path=$i.pc_path;sha256=$actual}}}
$ci=@($inputs.items|Where-Object {$_.name -eq 'r10_cache_inventory'})[0]
$inv=[IO.File]::ReadAllText($ci.pc_path,[Text.Encoding]::UTF8)|ConvertFrom-Json
if(@($inv.cache_inventory_after).Count -ne 270){throw 'cache inventory count !=270'}
foreach($c in $inv.cache_inventory_after){if((Sha $c.path) -ne $c.sha256){throw "cache mismatch $($c.path)"}}
$o=[ordered]@{result='PREFLIGHT_OK';at=(Get-Date -Format o);model=$mm[0].slug;effort='ultra';speed='default';model_file_time=(Get-Item $meta).LastWriteTime.ToString('o');listener_count=0;task_live_count=0;blender_count=0;checked=$checked;cache_files_verified=270;r12_work_sha=(Sha (Join-Path $r12 'work\K2_006A01_greybox_g1_flail.blend'));mother_assembled=(Sha 'C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend');mother_modules=(Sha 'C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_modules_v3e_r9.blend')}
[IO.File]::WriteAllText((Join-Path $Stage 'PREFLIGHT_r13.json'),($o|ConvertTo-Json -Depth 8),(New-Object Text.UTF8Encoding $false))
Write-Output ('PREFLIGHT_OK at='+$o.at+' inputs='+$checked.Count+' cache_files=270 model='+$mm[0].slug+' ultra/default 9876=free r12_work='+$o.r12_work_sha)
