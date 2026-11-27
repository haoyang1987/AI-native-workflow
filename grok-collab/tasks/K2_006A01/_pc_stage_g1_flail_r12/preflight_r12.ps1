param([string]$Stage='C:\Users\Administrator\k2_replica\_g1_flail_r12_stage')
$ErrorActionPreference='Stop'
function Sha($p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()}
$R='C:\Users\Administrator\k2_replica';$W=Join-Path $R 'K2_006A01_greybox_g1_flail_r12'
$live=@(Get-CimInstance Win32_Process|Where-Object {$_.ProcessId -ne $PID -and $_.Name -match '^(python|pythonw|powershell|pwsh|codex|cmd|blender)(\.exe)?$' -and $_.CommandLine -match 'K2_00[67]A01'})
if($live.Count){$live|Select-Object ProcessId,CreationDate,Name,CommandLine|ConvertTo-Json;throw '006/007 live process conflict'}
if(@(Get-Process blender -ErrorAction SilentlyContinue).Count){throw 'Blender active; no takeover'}
Import-Module NetTCPIP
if(@(Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue).Count){throw '9876 busy'}
if(Test-Path $W){throw 'new W already exists'}
$lock=Join-Path $R 'K2_006A01_greybox_g1_flail_r11\RUNNING.lock'
if((Sha $lock) -ne 'c8eb0eb62c4f058c2ee7e62f7a98456ae6111c38a2335eb71604dcbcc08e9e48'){throw 'r11 lock bytes changed'}
$j=[IO.File]::ReadAllText($lock)|ConvertFrom-Json;if($j.state -ne 'waiting_ask'){throw 'r11 lock not waiting_ask'}
$meta=Join-Path $env:USERPROFILE '.codex\models_cache.json';$m=[IO.File]::ReadAllText($meta,[Text.Encoding]::UTF8)|ConvertFrom-Json
$mm=@($m.models|Where-Object {$_.slug -eq 'gpt-6.2-astra'})
if($mm.Count -ne 1 -or @($mm[0].supported_reasoning_levels.effort) -notcontains 'ultra'){throw 'required model/effort unavailable'}
$cfg=Join-Path $env:USERPROFILE '.codex\config.toml';$tier=@(Select-String -LiteralPath $cfg -Pattern '^\s*service_tier\s*=\s*"default"\s*$')
if($tier.Count -lt 1){throw 'default service tier not confirmed'}
$inputs=[IO.File]::ReadAllText((Join-Path $Stage 'INPUT_LOCKS_r12.json'),[Text.Encoding]::UTF8)|ConvertFrom-Json
$checked=@();foreach($i in $inputs.items){if($i.pc_path){$actual=Sha $i.pc_path;if($actual -ne $i.sha256){throw "input mismatch $($i.name): $actual"};$checked+=@{name=$i.name;path=$i.pc_path;sha256=$actual}}}
$ci=@($inputs.items|Where-Object {$_.name -eq 'r10_cache_inventory'})[0]
$inv=[IO.File]::ReadAllText($ci.pc_path,[Text.Encoding]::UTF8)|ConvertFrom-Json
if(@($inv.cache_inventory_after).Count -ne 270){throw 'cache inventory count !=270'}
foreach($c in $inv.cache_inventory_after){if((Sha $c.path) -ne $c.sha256){throw "cache mismatch $($c.path)"}}
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$a=Sha "$M\K2_SCN01_assembled_v3e_r9.blend";$b=Sha "$M\K2_SCN01_modules_v3e_r9.blend"
if($a -ne '9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297' -or $b -ne '17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'){throw 'mother mismatch'}
$ref=Join-Path $R 'K2_006A01_greybox_g1_flail_r10\ref\1614_3588154883786494088.mp4';if((Sha $ref) -ne '42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671'){throw 'reference SHA mismatch'}
$o=[ordered]@{result='PREFLIGHT_OK';at=(Get-Date -Format o);model=$mm[0].slug;effort='ultra';speed='default';model_file_time=(Get-Item $meta).LastWriteTime.ToString('o');listener_count=0;task_live_count=0;blender_count=0;checked=$checked;cache_files_verified=270;r11_lock_sha=(Sha $lock);mother_assembled=$a;mother_modules=$b;ref_sha=(Sha $ref)}
[IO.File]::WriteAllText((Join-Path $Stage 'PREFLIGHT_r12.json'),($o|ConvertTo-Json -Depth 8),(New-Object Text.UTF8Encoding $false))
Write-Output ('PREFLIGHT_OK at='+$o.at+' inputs='+$checked.Count+' cache_files=270 model='+$mm[0].slug+' ultra/default lock=waiting_ask 9876=free')
