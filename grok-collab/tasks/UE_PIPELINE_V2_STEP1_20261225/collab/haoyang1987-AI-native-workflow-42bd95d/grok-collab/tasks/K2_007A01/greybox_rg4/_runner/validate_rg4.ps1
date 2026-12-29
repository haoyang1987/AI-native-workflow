# RG2 template contract: full hashes and freshness, actual media probe, frozen inputs,
# collision CSV, camera, squad, visible playback, per-shot sheets and status.
# The companion recomputes the RG4 semantic gates from numeric scene and video data.
param([Parameter(Mandatory)][string]$Root,[string]$Phase='RG4',
      [Parameter(Mandatory)][string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference='Stop'
$fails=[Collections.Generic.List[string]]::new()
function Verify($condition,[string]$message){if(!$condition){$fails.Add($message)}}
function Read-Json($path){[IO.File]::ReadAllText($path,[Text.Encoding]::UTF8)|ConvertFrom-Json}
function Hash($path){(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()}
$checked=0
try{
  $rootPath=(Resolve-Path -LiteralPath $Root).Path
  $start=[datetimeoffset]::Parse($SessionStart).UtcDateTime
  $exitFile=Join-Path $Root 'EXIT_RG4.json'
  $j=Read-Json $exitFile
  $inputs=Read-Json (Join-Path $Root 'INPUT_LOCKS_RG4.json')
  $run=Read-Json (Join-Path $Root 'RUNNING.lock')
  Verify ($Phase -ceq 'RG4' -and $j.stage -ceq 'RG4' -and $j.result -ceq 'PASS') 'stage or submitted verdict'
  Verify ($j.session -match '^[0-9a-f-]{36}$' -and $j.session -ceq $run.session) 'session identity'
  Verify (!$HasAsk -and !(Test-Path (Join-Path $Root 'ASK_RG4.json'))) 'open ASK'
  $status=[IO.File]::ReadAllText((Join-Path $rootPath 'STATUS.md'),[Text.UTF8Encoding]::new($false,$true))
  Verify ($status -match '[\u4e00-\u9fff]' -and $status -notmatch '\?{3,}|\uFFFD') 'STATUS UTF-8'
  $listed=@{}
  foreach($e in $j.evidence){
    $path=[IO.Path]::GetFullPath($e.path)
    Verify ($path.StartsWith($rootPath+'\',[StringComparison]::OrdinalIgnoreCase)) "outside RG4: $path"
    Verify (!( $listed.ContainsKey($path)) -and [bool]$e.check) "duplicate or unlabeled: $path"
    $listed[$path]=$true
    Verify ((Hash $path) -ceq $e.sha256) "evidence hash: $path"
    Verify ((Get-Item -LiteralPath $path).LastWriteTimeUtc -gt $start) "stale: $path"
    if($path -ne (Join-Path $Root 'STATUS.md')){
      $rel=$path.Substring($rootPath.Length+1).Replace('\','/')
      Verify ([bool](($status -split '\r?\n') | Where-Object {$_.Contains($rel) -and $_.Contains($e.sha256)} | Select-Object -First 1)) "status path/hash: $rel"
    }
    $checked++
  }
  foreach($p in $inputs.PSObject.Properties){
    Verify ((Hash $p.Value.path) -ceq $p.Value.sha256) "frozen input: $($p.Name)"
  }
  $required=@('STATUS.md','work/K2_007A01_rerender_rg4.blend','out/K2_007A01_v0_rg4_S07-S10.mp4',
    'qa/ffprobe.json','qa/input_locks_before.json','qa/input_locks_after.json','qa/base_sha_before.json','qa/base_sha_after.json',
    'qa/src_copy_sha_before.json','qa/camera_vs_l4.json','qa/squad_vs_l4.json','qa/boss_cta_vs_l4.json',
    'qa/K2_007A01_rg4_collision_summary.json','qa/K2_007A01_rg4_collision_per_frame.csv','qa/grey_materials.json',
    'qa/horde_front_elim_events.json','qa/horde_rear_advance_stats.json','qa/horde_instances.npz','qa/horde_per_frame.csv',
    'qa/front_elim_visual.png','qa/rear_advance_visual.png','qa/camera_comparison.json',
    'out/K2_007A01_rg4_top_overview.png','qa/g5_playback.json','qa/greybox_review.json','qa/keyframe_contact.png')
  foreach($shot in 'S07','S08','S09','S10'){
    $required+="out/K2_007A01_rg4_top_$shot.png"
    $required+="out/compare/K2_007A01_rg4_$($shot)_sidebyside.png"
  }
  foreach($p in $required){Verify ($listed.ContainsKey([IO.Path]::GetFullPath((Join-Path $Root $p)))) "required evidence: $p"}
  $sem=Join-Path $PSScriptRoot 'verify_scene_rg4.py'
  & python -B $sem $rootPath
  Verify ($LASTEXITCODE -eq 0) 'RG4 scene, causal imagery, statistics or playback gate'
}catch{$fails.Add($_.Exception.Message)}
$verdict=if($fails.Count){'FAIL'}else{'PASS'}
$report=[ordered]@{stage='RG4';verdict=$verdict;checked=$checked;session_start=$SessionStart;validated_at=(Get-Date -Format o);fails=$fails.ToArray()}
[IO.File]::WriteAllText((Join-Path $Root 'EXIT_RG4.validation.json'),($report|ConvertTo-Json -Depth 6),[Text.UTF8Encoding]::new($false))
Write-Output "RG4 $verdict $($fails -join ' | ')"
if($fails.Count){exit 1}
exit 0
