param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference='Stop'
$ex=Join-Path $Root 'EXIT_RG6.json'; $fails=New-Object Collections.Generic.List[string]
function Sha($p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()}
function LockPath($item){
  if(-not $item){return $null}
  if($item -is [string]){return $null}
  $p=$item.path; $pc=$item.pc_path
  if($pc -and ($pc -is [string]) -and $pc -like 'C:\*'){return $pc}
  if($p -and ($p -is [string]) -and $p -like 'C:\*'){return $p}
  return $null
}
try {
  $v=Join-Path $Root '_runner\validate_rg6.ps1'
  if(!(Test-Path $v)){throw 'RG6 semantic validator missing'}
  $a=@('-NoProfile','-ExecutionPolicy','Bypass','-File',$v,'-Root',$Root,'-Phase','RG6','-SessionStart',$SessionStart)
  if($HasAsk){$a+='-HasAsk'}
  & powershell.exe @a
  if($LASTEXITCODE -ne 0){$fails.Add('RG6 semantic validator did not pass')}
  $j=[IO.File]::ReadAllText($ex,[Text.Encoding]::UTF8)|ConvertFrom-Json
  if($j.result -ne 'PASS' -or $j.stage -ne 'RG6'){$fails.Add('EXIT not RG6 PASS')}
  $lock=[IO.File]::ReadAllText((Join-Path $Root 'RUNNING.lock'))|ConvertFrom-Json
  $banned=@('01a21e20-c5bf-7972-a599-7a834fc17977','01a2087e-b17d-7d23-bc62-2fdadae911e8','01a20688-f8bb-7e63-8143-ce2cf7198d00','01a1f1ad-d647-76c0-8e51-7bcd72cb1f9f','01a1ef50-7cfa-7a03-9b21-dcdeaae97984')
  if(!$j.session -or $j.session -ne $lock.session -or ($banned -contains $j.session)){$fails.Add('session mismatch')}
  if($HasAsk -or (Test-Path (Join-Path $Root 'ASK_RG6.json'))){$fails.Add('open ASK')}
  $start=[DateTimeOffset]::Parse($SessionStart)
  if(@($j.evidence).Count -eq 0){$fails.Add('empty evidence')}
  foreach($e in @($j.evidence)){
    if(!(Test-Path -LiteralPath $e.path)){$fails.Add("missing $($e.path)");continue}
    if((Sha $e.path) -ne $e.sha256.ToLower()){$fails.Add("SHA mismatch $($e.path)")}
    if((Get-Item -LiteralPath $e.path).LastWriteTimeUtc -le $start.UtcDateTime){$fails.Add("stale $($e.path)")}
  }
  $inputs=[IO.File]::ReadAllText((Join-Path $Root 'INPUT_LOCKS_RG6.json'))|ConvertFrom-Json
  foreach($i in $inputs.PSObject.Properties){
    if($i.Name -eq 'note'){continue}
    $lp=LockPath $i.Value
    if(-not $lp){continue}
    if((Sha $lp) -ne $i.Value.sha256){$fails.Add("input mutated $($i.Name)")}
  }
  $need=@('out\K2_007A01_v0_rg6_S07-S10.mp4','qa\ffprobe.json','qa\base_sha_before.json','qa\base_sha_after.json','qa\src_copy_sha_before.json','qa\K2_007A01_rg6_collision_summary.json','qa\camera_vs_l4.json','qa\squad_vs_l4.json','qa\boss_cta_vs_l4.json','qa\greybox_review.json','qa\g5_playback.json','qa\horde_no_overtake_stats.json','qa\horde_encircle_review.json','qa\horde_front_elim_events.json','qa\horde_rear_advance_stats.json','work\K2_007A01_rerender_rg6.blend','STATUS.md')
  foreach($n in $need){$p=Join-Path $Root $n;if(!(@($j.evidence)|Where-Object {$_.path -ieq $p})){$fails.Add("missing required evidence $n")}}
  $val=Join-Path $Root 'EXIT_RG6.validation.json'
  if(!(Test-Path $val)){$fails.Add('semantic validation report absent')}else{$vj=[IO.File]::ReadAllText($val)|ConvertFrom-Json;if($vj.verdict -ne 'PASS'){$fails.Add('semantic verdict not PASS')}}
} catch {$fails.Add($_.Exception.Message)}
$enc=New-Object Text.UTF8Encoding $false
if($fails.Count -gt 0){
  if(Test-Path $ex){Copy-Item $ex ($ex+'.prev_gate_'+(Get-Date -Format yyyyMMdd_HHmmssfff))}
  try{$j=[IO.File]::ReadAllText($ex)|ConvertFrom-Json}catch{$j=[pscustomobject]@{result='FAIL';stage='RG6';session='pending';evidence=@()}}
  $j|Add-Member -NotePropertyName result -NotePropertyValue FAIL -Force
  $j|Add-Member -NotePropertyName runner_gate_failures -NotePropertyValue @($fails.ToArray()) -Force
  [IO.File]::WriteAllText($ex,($j|ConvertTo-Json -Depth 50),$enc)
}
[IO.File]::WriteAllText((Join-Path $Root 'EXIT_RG6.runner_gate.json'),([ordered]@{at=(Get-Date -Format o);verdict=$(if($fails.Count){'FAIL'}else{'PASS'});fails=@($fails.ToArray())}|ConvertTo-Json -Depth 5),$enc)
if($fails.Count){Write-Output ('RUNNER_GATE FAIL '+($fails -join '; '));exit 1}else{Write-Output 'RUNNER_GATE PASS';exit 0}
