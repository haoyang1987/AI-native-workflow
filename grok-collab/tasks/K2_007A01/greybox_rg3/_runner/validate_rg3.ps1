# RG3 port of ref/templates/validate_exit_RG2.ps1. Only this stage's locked plans apply.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference='Stop'
$Root=[IO.Path]::GetFullPath($Root)
$fails=New-Object 'Collections.Generic.List[string]'
$checked=New-Object Collections.ArrayList
$files=@{}
$enc=New-Object Text.UTF8Encoding $false
function Get-Sha256($p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()}
function Read-Json($rel){ [IO.File]::ReadAllText((Join-Path $Root $rel),$enc) | ConvertFrom-Json }
function Check($ok,[string]$description){ if(!$ok){$fails.Add($description)} }
function Required($r){Check ($files.ContainsKey([IO.Path]::GetFullPath((Join-Path $Root $r)))) "missing from evidence: $r"}
function SameList($a,$b){ (@($a) -join '|') -ceq (@($b) -join '|') }
function SameVec($a,$b){if(@($a).Count -ne 3){return $false};for($k=0;$k -lt 3;$k++){if($null -eq $a[$k] -or [math]::Abs([double]$a[$k]-[double]$b[$k]) -gt 1e-12){return $false}};return $true}
function ProbeOK($p){
  $s=@($p.streams)[0]
  Check (@($p.streams).Count -eq 1 -and $s.codec_type -eq 'video' -and $s.codec_name -eq 'h264' -and $s.pix_fmt -eq 'yuv420p') 'H.264/yuv420p silent video'
  Check ($s.width -eq 720 -and $s.height -eq 900 -and $s.nb_frames -eq 745 -and $s.avg_frame_rate -eq '30/1' -and $s.r_frame_rate -eq '30/1') 'dimensions/frame count/fps'
  $tb=([string]$s.time_base).Split('/')
  Check ($null -ne $s.start_pts -and [long]$s.start_pts -eq 0 -and [long]$s.duration_ts*[long]$tb[0]*30 -eq 745*[long]$tb[1]) 'exact video duration/PTS'
}
$ex=Join-Path $Root 'EXIT_RG3.json'
$j=$null
try {
  $start=[DateTimeOffset]::Parse($SessionStart).UtcDateTime
  $j=Read-Json 'EXIT_RG3.json'
  Check ($Phase -eq 'RG3' -and $j.stage -eq 'RG3' -and $j.result -eq 'PASS') 'RG3 PASS absent'
  Check (!$HasAsk -and !(Test-Path (Join-Path $Root 'ASK_RG3.json'))) 'open ASK'
  $lock=Read-Json 'RUNNING.lock'
  Check ($j.session -match '^[a-f0-9-]{36}$' -and $j.session -eq $lock.session -and $j.session -ne '01a1ef50-7cfa-7a03-9b21-dcdeaae97984') 'session'
  foreach($e in $j.evidence){
    $p=[IO.Path]::GetFullPath($e.path)
    $files[$p]=$true
    Check ($p.StartsWith(($Root+'\'),[StringComparison]::OrdinalIgnoreCase) -and $e.check) "evidence scope or label: $p"
    if(!(Test-Path -LiteralPath $p -PathType Leaf)){$fails.Add("missing: $p");continue}
    $sha=Get-Sha256 $p
    $fresh=(Get-Item -LiteralPath $p).LastWriteTimeUtc -gt $start
    [void]$checked.Add([ordered]@{path=$p;claimed=$e.sha256;actual=$sha;fresh=$fresh})
    Check ($sha -eq $e.sha256 -and $fresh) "stale or changed: $p"
  }
  $film='out\K2_007A01_v0_rg3_S07-S10.mp4'
  foreach($r in @($film,'work\K2_007A01_rerender_rg3.blend','STATUS.md','qa\ffprobe.json','qa\camera_vs_l4.json','qa\squad_vs_l4.json','qa\boss_cta_vs_l4.json','qa\g5_playback.json','qa\greybox_review.json','qa\src_copy_sha_before.json','qa\K2_007A01_rg3_collision_summary.json','qa\K2_007A01_rg3_collision_per_frame.csv','out\K2_007A01_rg3_top_overview.png','qa\keyframe_contact.png','qa\camera_comparison.json','qa\grey_materials.json')){Required $r}
  foreach($shot in @('S07','S08','S09','S10')){Required "out\K2_007A01_rg3_top_$shot.png";Required "out\compare\K2_007A01_rg3_$($shot)_sidebyside.png"}
  Check ((Get-Sha256 (Join-Path $Root 'INPUT_LOCKS_RG3.json')) -eq '32fd7f1325d247e2081825c25172dacaf85537e6bc635c9f2741f437fcb84702') 'input manifest SHA'
  $locks=Read-Json 'INPUT_LOCKS_RG3.json'
  foreach($key in $locks.PSObject.Properties){Check ((Get-Sha256 $key.Value.path) -eq $key.Value.sha256) "locked input: $($key.Name)"}
  foreach($when in @('before','after')){
    Required "qa\input_locks_$when.json";Required "qa\base_sha_$when.json"
    $rec=Read-Json "qa\input_locks_$when.json";$base=Read-Json "qa\base_sha_$when.json"
    foreach($key in $locks.PSObject.Properties){$v=$rec.($key.Name);Check ($v.sha256 -eq $key.Value.sha256 -and $v.path -eq $key.Value.path) "input $when $($key.Name)"}
    foreach($k in @('assembled','modules','reference')){Check ($base.$k.sha256 -eq $locks.$k.sha256 -and $j.("base_sha_"+$when).$k -eq $locks.$k.sha256) "base $when $k"}
  }
  $copy=Read-Json 'qa\src_copy_sha_before.json'
  Check ($copy.source_sha256 -eq $locks.work_l4_r3.sha256 -and $copy.copy_sha256 -eq $locks.work_l4_r3.sha256 -and $copy.source -eq $locks.work_l4_r3.path) 'initial r3 byte copy'
  foreach($n in @('camera_plan.json','squad_timeline_26-end.json','boss_cta_plan.json','ref_timeline_26-end.json','ref_contact_26-end.png')){
    Required "qa\$n"; Check ((Get-Sha256 (Join-Path $Root "qa\$n")) -eq $locks.("l4_r3_"+$n).sha256) "current byte copy: $n"
  }
  $cam=Read-Json 'qa\camera_vs_l4.json';$cp=Read-Json 'qa\camera_plan.json';$c=@($cam.frames)
  $sq=Read-Json 'qa\squad_vs_l4.json';$sp=Read-Json 'qa\squad_timeline_26-end.json';$s=@($sq.frames)
  $coll=Read-Json 'qa\K2_007A01_rg3_collision_summary.json'
  $rows=@(Import-Csv -LiteralPath (Join-Path $Root 'qa\K2_007A01_rg3_collision_per_frame.csv'))
  Check ($c.Count -eq 745 -and $s.Count -eq 745 -and $rows.Count -eq 745) '745 evaluated scene frames'
  if($c.Count -eq 745 -and $s.Count -eq 745 -and $rows.Count -eq 745){
    for($i=0;$i -lt 745;$i++){
      $f=781+$i;$camera=if($f -lt 1455){$cp.shots[0].start.object}else{$cp.shots[-1].end.object}
      $alive=@($sp.initial_members.object);foreach($ev in $sp.events){if($f -ge $ev.ring_frame){$alive=@($alive|Where-Object {$_ -notin $ev.layout_members})}}
      Check ($c[$i].frame -eq $f -and $c[$i].object -ceq $camera -and $c[$i].type -eq 'PERSP') "camera frame $f"
      Check ($s[$i].frame -eq $f -and $null -ne $s[$i].count -and $s[$i].count -eq $alive.Count -and (SameList (@($s[$i].members)|Sort-Object) (@($alive)|Sort-Object))) "standing members frame $f"
      Check ($rows[$i].frame -eq $f -and $rows[$i].hits -eq '0' -and $rows[$i].horde_wall_hits -eq '0') "collision frame $f"
    }
  }
  foreach($point in @($cp.follow_path)+@($cp.shots.still)+@($cp.shots.start)+@($cp.shots.end)+@($cp.shots[-1].cuts[0].first_promo_frame,$cp.shots[-1].cuts[0].last_combat_frame)){
    $a=$c[[int]$point.frame-781]
    Check ((SameVec $a.location $point.location) -and (SameVec $a.rotation_euler_rad $point.rotation_euler_rad) -and $a.lens_mm -eq $point.lens_mm) "locked camera sample $($point.frame)"
  }
  foreach($ev in $sp.events){foreach($name in $ev.layout_members){
    Check ($name -in $s[([int]$ev.down_frame-781)].down_visible -and $name -notin $s[([int]$ev.down_frame-782)].down_visible) "down pose $name $($ev.down_frame)"
    $transition=@($sq.events|Where-Object {$_.member -ceq $name})
    Check ($transition.Count -eq 1 -and $transition[0].ring_loss -eq $ev.ring_frame -and $transition[0].down_visible -eq $ev.down_frame) "ring/down event $name"
    Check ($name -in $s[([int]$ev.ring_frame-782)].rings_visible -and $name -notin $s[([int]$ev.ring_frame-781)].rings_visible) "ring boundary $name"
    if($ev.stand_after -gt 0){
      $hide=$transition[0].hidden
      Check ($null -ne $hide -and $hide -gt $ev.down_frame -and $hide -lt 1455 -and $name -in $s[([int]$hide-782)].models_visible -and $name -notin $s[([int]$hide-781)].models_visible) "post-fall hide $name"
    }else{Check ($name -in $s[(1454-781)].down_visible) "last two visible until combat cut $name"}
  }}
  Check ((SameList $cam.cuts @(1455)) -and $c[0].time_s -eq 26 -and $c[-1].time_s -eq 50.8) 'camera time origin and single cut'
  Check ($coll.hits -eq 0 -and $coll.horde_wall_hits -eq 0 -and $coll.frames_checked -eq 745 -and $null -ne $coll.minimum.clearance_m -and $coll.minimum.actor -and $coll.minimum.obstacle -and $coll.minimum.frame -in (781..1525) -and [double]$coll.minimum.clearance_m -ge 0 -and $coll.PSObject.Properties['hidden_or_cut_obstacles']) 'BVH closest capsule clearance/obstacle inventory'
  if($rows.Count -eq 745){
    $minval=($rows|ForEach-Object {[double]$_.min_clearance_m}|Measure-Object -Minimum).Minimum
    $atmin=$rows[([int]$coll.minimum.frame-781)]
    Check ($minval -ge 0 -and [math]::Abs($minval-[double]$coll.minimum.clearance_m) -lt 1e-9 -and $atmin.actor -ceq $coll.minimum.actor -and $atmin.obstacle -ceq $coll.minimum.obstacle -and [math]::Abs([double]$atmin.min_clearance_m-$minval) -lt 1e-9) 'minimum vs per-frame CSV'
    Check (@($rows|Where-Object {[int]$_.horde_instances -le 0 -or [double]$_.horde_min_m -lt 0}).Count -eq 0 -and @($coll.enabled_solids).Count -gt 0) 'horde tested each frame'
  }
  $boss=Read-Json 'qa\boss_cta_vs_l4.json'
  $bp=Read-Json 'qa\boss_cta_plan.json'
  Check (@($boss.groups).Count -eq 4) 'four boss action groups'
  for($i=0;$i -lt 4;$i++){
    $g=$boss.groups[$i];Check ($g.anchor -ceq $bp.action_anchors[$i] -and $g.observed -eq $true -and (SameList $g.interval_s $bp.actions.groups[$i].interval_s)) "boss group $i"
    $a=[int][math]::Round(30*$g.interval_s[0])+1;$b=[int][math]::Round(30*$g.interval_s[1])+1
    Check (@($g.samples).Count -gt 0 -and @($g.samples|Where-Object {!$_.visible -or $_.frame -lt $a -or $_.frame -gt $b}).Count -eq 0) "boss visible samples $i"
  }
  foreach($k in @('healing','last_impact','defeat','rider','logo','badges')){
    Check ($boss.$k.observed -eq $true -and @($boss.$k.samples).Count -gt 0) "boss/CTA $k"
  }
  $heal=@($boss.healing.samples);Check ($heal.Count -eq $bp.healing.hp_readings.Count) 'number of healing readouts'
  for($i=0;$i -lt $heal.Count;$i++){
    $lockhp=$bp.healing.hp_readings[$i];$actual=$heal[$i]
    Check ($actual.visible -eq $true -and $actual.frame -eq (1+[math]::Round(30*$lockhp.time_s)) -and $actual.value -eq $lockhp.value -and $actual.text -eq [string]$lockhp.value) "healing value $i"
    if($i -gt 0){Check ([math]::Sign($actual.bar_width-$heal[$i-1].bar_width) -eq [math]::Sign($actual.value-$heal[$i-1].value)) "healing bar direction $i"}
  }
  foreach($key in @('last_impact','defeat')){
    $lockedTime=if($key -eq 'defeat'){$bp.wipe.defeat_overlay_start_s}else{$bp.wipe.last_impact_s}
    $edge=1+[math]::Round(30*$lockedTime);$samples=@($boss.$key.samples)
    Check ($samples.Count -eq 2 -and $samples[0].frame -eq ($edge-1) -and $samples[0].visible -eq $false -and $samples[1].frame -eq $edge -and $samples[1].visible -eq $true) "$key transition"
  }
  $cta=$bp.cta
  $keyEvents=@(
    @('logo',$cta.logo[1],$cta.first_logo_graphic_s,$cta.first_word_fully_legible_s),
    @('logo',$cta.logo[2],$cta.second_logo_line_starts_s,$cta.two_line_logo_legible_s),
    @('badges',$cta.badges[0],$cta.two_store_badges_fade_in_s,$cta.both_fully_legible_s),
    @('badges',$cta.badges[1],$cta.two_store_badges_fade_in_s,$cta.both_fully_legible_s)
  )
  foreach($ev in $keyEvents){
    $samples=@($boss.($ev[0]).samples|Where-Object {$_.object -ceq $ev[1]});$edge=1+[math]::Round(30*$ev[2]);$end=1+[math]::Round(30*$ev[3])
    Check ($samples.Count -eq 3 -and (SameList $samples.frame @(($edge-1),$edge,$end)) -and [double]$samples[0].world_scale[0] -le 1e-7 -and [double]$samples[1].world_scale[0] -gt 0 -and [double]$samples[2].world_scale[0] -gt [double]$samples[1].world_scale[0]) "CTA $($ev[1])"
  }
  $ride=@($boss.rider.samples);Check ($ride.Count -ge 2 -and $ride[0].frame -eq 1455 -and $ride[-1].frame -eq 1525 -and !(SameVec $ride[0].position $ride[-1].position)) 'rider approach after cut'
  $gray=Read-Json 'qa\grey_materials.json';Check ($gray.image_texture_count -eq 0 -and $gray.colored_material_count -eq 0) 'grey untextured materials'
  $table=Read-Json 'qa\camera_comparison.json';Check ((SameList $table.shots.shot @('S07','S08','S09','S10')) -and @($table.shots|Where-Object {!$_.deviation -or !$_.frame -or !$_.lens_mm}).Count -eq 0) 'four comparison rows'
  $ff=(Get-Command ffprobe -ErrorAction SilentlyContinue).Source
  if(!$ff){$ff=Join-Path $env:LOCALAPPDATA 'Microsoft\WinGet\Links\ffprobe.exe'}
  $raw=& $ff -v error -show_streams -show_format -of json (Join-Path $Root $film)
  Check ($LASTEXITCODE -eq 0) 'ffprobe failed'
  ProbeOK (($raw -join [Environment]::NewLine)|ConvertFrom-Json);ProbeOK (Read-Json 'qa\ffprobe.json')
  $pb=Read-Json 'qa\g5_playback.json';$rev=Read-Json 'qa\greybox_review.json'
  Check ($pb.player -eq 'ffplay' -and $pb.performed -eq $true -and $pb.visible -eq $true -and $pb.muted -eq $true -and $pb.speed -eq 1 -and $pb.no_skip -eq $true -and $pb.exit_code -eq 0 -and [double]$pb.wall_clock_sec -ge (745/30)) 'visible ffplay real-time uninterrupted playback'
  Check ($pb.film_sha256 -eq (Get-Sha256 (Join-Path $Root $film)) -and $pb.decoded_frames -eq 745 -and @($pb.screenshots).Count -ge 2 -and @($pb.screenshots|Where-Object {!$_.visible -or !$files.ContainsKey($_.path)}).Count -eq 0) 'actual playback evidence for current film'
  foreach($k in @('silent_playback','small_screen','keyframe_contact')){Check ($rev.$k.result -eq 'PASS' -and $rev.$k.observation) "G5 $k"}
  $status=[IO.File]::ReadAllText((Join-Path $Root 'STATUS.md'),(New-Object Text.UTF8Encoding($false,$true)))
  Check ($status -match '[\u4e00-\u9fff]' -and $status -notmatch '\?{3,}' -and $status.Contains((Get-Sha256 (Join-Path $Root $film)))) 'STATUS UTF-8 / film SHA'
} catch {$fails.Add($_.Exception.Message+' @line '+$_.InvocationInfo.ScriptLineNumber)}
$verdict=if($fails.Count){'FAIL'}else{'PASS'}
$report=[ordered]@{verdict=$verdict;session_start=$SessionStart;validated_at=(Get-Date -Format o);checked=@($checked);fails=$fails.ToArray()}
[IO.File]::WriteAllText((Join-Path $Root 'EXIT_RG3.validation.json'),($report|ConvertTo-Json -Depth 8),$enc)
if($fails.Count){
  if(Test-Path $ex){Copy-Item -LiteralPath $ex -Destination ($ex+'.bak_'+(Get-Date -Format yyyyMMdd_HHmmssfff))}
  if(!$j){$j=[pscustomobject]@{stage='RG3';result='FAIL';session=$null;evidence=@()}}
  $j | Add-Member -NotePropertyName result -NotePropertyValue FAIL -Force
  $j | Add-Member -NotePropertyName runner_fail_reasons -NotePropertyValue $fails.ToArray() -Force
  [IO.File]::WriteAllText($ex,($j|ConvertTo-Json -Depth 20),$enc);Write-Output ('VALIDATION FAIL '+($fails -join ' | '));exit 1
}
Write-Output 'VALIDATION PASS';exit 0
