param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference='Stop';$ex=Join-Path $Root 'EXIT_G1_FLAIL_r19.json';$fails=New-Object Collections.Generic.List[string]
function Sha($p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()}
try {
 $inputs=[IO.File]::ReadAllText("$Root\ref\INPUT_LOCKS_r19.json",[Text.Encoding]::UTF8)|ConvertFrom-Json
 foreach($i in $inputs.items){if($i.pc_path -and (Sha $i.pc_path) -ne $i.sha256){$fails.Add("input mutated $($i.name)")}}
 $args1=@('-NoProfile','-ExecutionPolicy','Bypass','-File',"$Root\_runner\validate_legacy_r19.ps1",'-Root',$Root,'-Phase',$Phase,'-SessionStart',$SessionStart)
 if($HasAsk){$args1+='-HasAsk'}
 & powershell.exe @args1
 $j=[IO.File]::ReadAllText($ex,[Text.Encoding]::UTF8)|ConvertFrom-Json
 $lock=[IO.File]::ReadAllText("$Root\RUNNING.lock")|ConvertFrom-Json
 if(!$j.session -or $j.session -ne $lock.session -or $j.stage -ne 'G1_FLAIL_r19'){$fails.Add('session/stage mismatch')}
 $start=[DateTimeOffset]::Parse($SessionStart)
 foreach($e in @($j.evidence)){
  if(!(Test-Path -LiteralPath $e.path)){$fails.Add("missing evidence $($e.path)");continue}
  if((Sha $e.path) -ne $e.sha256.ToLower()){$fails.Add("SHA mismatch $($e.path)")}
  if((Get-Item -LiteralPath $e.path).LastWriteTimeUtc -le $start.UtcDateTime){$fails.Add("stale evidence $($e.path)")}
 }
 if($HasAsk -or (Test-Path "$Root\ASK_G1_FLAIL_r19.json")){if($j.result -eq 'PASS'){$fails.Add('ASK cannot PASS')}}
 if($j.result -eq 'PASS'){
  & 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe' "$Root\_runner\check_matrix_r19.py" $Root
  if($LASTEXITCODE -ne 0){$fails.Add('independent 171x270 raw matrix gate failed')}
  $evpaths=@($j.evidence|ForEach-Object {$_.path})
  foreach($req in @('qa\pre_keyframe_matrices\world_matrices.npy','qa\post_keyframe_matrices.npy','qa\r17_post_keyframe_matrices.npy','qa\r18_post_keyframe_matrices.npy','qa\keyframe_bake.json','qa\wall_impact.json','qa\hero_wall_mesh_overlap.json','qa\skeleton06_offset.json','qa\K2_006A01_g1_flail_collision_summary.json','qa\furniture_break.json','qa\furniture_landing_r19.json','qa\matrix_scope_r19.json','qa\g5_playback.json','STATUS.md')){if($evpaths -notcontains (Join-Path $Root $req)){$fails.Add("required evidence absent $req")}}
  $kb=[IO.File]::ReadAllText("$Root\qa\keyframe_bake.json")|ConvertFrom-Json
  if($kb.object_count -ne 171 -or $kb.frame_start -ne 1 -or $kb.frame_end -ne 270 -or $kb.generated_from_existing_cache -ne $true -or $kb.resimulated -ne $false -or $kb.hand_keyed -ne $false -or $kb.all_objects_removed_from_simulation -ne $true){$fails.Add('keyframe conversion coverage/provenance failed')}
 }
} catch {$fails.Add($_.Exception.Message)}
$enc=New-Object Text.UTF8Encoding $false
if($fails.Count){
 if(Test-Path $ex){Copy-Item $ex ($ex+'.prev_runner_'+(Get-Date -Format yyyyMMdd_HHmmssfff))}
 try{$j=[IO.File]::ReadAllText($ex)|ConvertFrom-Json}catch{$j=[pscustomobject]@{result='FAIL';stage=$Phase;session='pending';evidence=@()}}
 $j|Add-Member -NotePropertyName result -NotePropertyValue FAIL -Force
 $j|Add-Member -NotePropertyName runner_gate_failures -NotePropertyValue @($fails.ToArray()) -Force
 [IO.File]::WriteAllText($ex,($j|ConvertTo-Json -Depth 50),$enc)
}
$out=[ordered]@{at=(Get-Date -Format o);verdict=$(if($fails.Count){'FAIL'}else{$j.result});fails=@($fails.ToArray())}
[IO.File]::WriteAllText("$Root\EXIT_G1_FLAIL_r19.runner_gate.json",($out|ConvertTo-Json -Depth 6),$enc)
Write-Output ('RUNNER_GATE '+$out.verdict);Write-Output 'NOTIFY_PENDING no external notification; parent deadline collection'
if($fails.Count){exit 1}else{exit 0}
