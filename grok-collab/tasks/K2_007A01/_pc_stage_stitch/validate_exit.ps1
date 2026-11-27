# EXIT machine gate validator for K2_007A01 STITCH (0-26s concat). Backs up EXIT (timestamp) before any overwrite.
# Gates (BRIEF §4): evidence exists and SHA matches; mtime later than session start
# (source films are exempt from freshness and must keep locked SHA);
# mother SHA == locks; L2/L3/G1/G2/RG1/RG2 trees have no writes after session start and frozen SHAs hold;
# mp4 26.0s+/-0.08 / 780 frames / 30fps / 720x900 / H.264 / no audio;
# g5 silent_playback.performed=true and wall_clock_sec >= 26.0. Any miss -> FAIL.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expRg1film='8f3a4aed5adb31d9c5972aa3cee10f5039addd772a9e9e6db58efc6904b333bf'
$expRg2film='0ee243796a9e2d4dd8bfdec131b2e64534f02be861a643aa1718b44d3d852c61'
$expExitRg1='6ce55548de41547ad55526e63dc22c1eee4fa849bd0cd713ffe9a0ab45906699'
$expExitRg2='b61b25b7c559cd4bd35d52f93904b808f111e792b07dee6c1f491173bb6f75ef'
$expRg1work='c7c796e05353c1f546da7c7b0acf9af71e917a8b01950e4e92f5620e2aa001d0'
$expRg2work='f5b286bb8123a8df76e6d87086dd4c8118ac78fa3f32813e4962e6b2e4750174'
$expL3='b1df2dc80afbc9f258bcf1e9b67711e6a72a4760cef4e8167e55a48ecc2a8fa5'
$expG2='51c235352017ca3fba1b5a20accc2367dcbfe223273cc3498e1dbef723a27a6d'
$expG2film='e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15'
$expG1film='182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b'
$expG1='9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92'
$expCam='1423b2bef3edadac12df51d34e0e20524afa41b697ab1ada7b08c11dc8411681'
$expSquad='82e98117b09c688b96e5d831f591a56383e327ad1a5cb48f681962420a1a7282'
$expHorde='a9e7259a50f6e00ea1125c7ba24a5b22ce435909701c6d3a1799744ac7bc740d'
$expExitL3='9f827a0ce1c39d9e3dc18661307100fe6a6dc56e06898bdf3f291d799f742d84'
$expCamEnd='ee238505b997b88ea3d413eb6186fb8f288010e918f0267c8e32572c6c97d135'
$forbidSession = @(
  'unknown','pending',
  '01a1cd63-aa7c-7803-829b-23ebe248bf1a',
  '01a1cdb0-ed28-7ce3-a1af-302a55bfdf1d',
  '01a1cdf2-68ae-7600-b96c-0c2a97c53a80',
  '01a1ce59-8163-7ca3-b36d-5bfd21738796',
  '01a1ce77-2661-7480-9d75-71c1dcf90092',
  '01a1cee6-5aa6-7d22-9cfb-79363352b744',
  '01a1cf51-0841-7c50-abeb-b5a3fdee5c88'
)
$Mo='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$L3='C:\Users\Administrator\k2_replica\K2_007A01_layout_l3'
$G1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
$RG1='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1'
$RG2='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2'
$ffprobeCandidates = @(
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe',
  'ffprobe'
)
$ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
$start = [DateTimeOffset]::Parse($SessionStart).LocalDateTime
$fails = New-Object System.Collections.ArrayList; $checked = New-Object System.Collections.ArrayList
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
function Is-SourceFilm([string]$p, [string]$sha){
  $pl = $p.ToLower()
  if ($sha -eq $expRg1film -or $sha -eq $expRg2film) { return $true }
  if ($pl -match 'k2_007a01_rg1_s01-s04\.mp4$') { return $true }
  if ($pl -match 'k2_007a01_rg2_s05-s06\.mp4$') { return $true }
  return $false
}

$ma = Get-Sha256 "$Mo\K2_SCN01_assembled_v3e_r9.blend"; $mm = Get-Sha256 "$Mo\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA) { [void]$fails.Add("mother assembled changed: $ma") }
if ($mm -ne $expM) { [void]$fails.Add("mother modules changed: $mm") }

$j = $null
if (-not (Test-Path $ex)) { [void]$fails.Add('EXIT file missing') } else { try { $j = Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json } catch { [void]$fails.Add('EXIT not valid JSON') } }
if ($j) {
  if ([string]$j.stage -ne 'STITCH') { [void]$fails.Add("stage=$($j.stage) != STITCH") }
  if ($j.result -ne 'PASS') { [void]$fails.Add("codex result=$($j.result)") }
  if ($HasAsk) { [void]$fails.Add('open ASK in this session') }
  $sess = [string]$j.session
  if (-not $sess -or ($forbidSession -contains $sess.ToLower())) { [void]$fails.Add("session invalid: $sess") }
  $paths = @()
  $sourceShas = New-Object System.Collections.Generic.List[string]
  foreach ($e in @($j.evidence)) {
    $p = [string]$e.path; $paths += $p
    $row = [ordered]@{ check=$e.check; path=$p; claimed=$e.sha256; actual=$null; fresh=$null; ok=$false }
    if (-not (Test-Path $p)) { [void]$fails.Add("missing $p") }
    else {
      $row.actual = Get-Sha256 $p
      $isSrc = Is-SourceFilm $p $row.actual
      $row.fresh = ((Get-Item $p).LastWriteTime -gt $start)
      if ($row.actual -ne ([string]$e.sha256).ToLower()) { [void]$fails.Add("sha mismatch $p") }
      elseif ($isSrc) {
        if ($row.actual -ne $expRg1film -and $row.actual -ne $expRg2film) { [void]$fails.Add("source film sha unexpected $p $($row.actual)") }
        else { $row.ok = $true; $sourceShas.Add($row.actual) }
      }
      elseif (-not $row.fresh) { [void]$fails.Add("stale (older than session) $p") }
      else { $row.ok = $true }
    }
    [void]$checked.Add($row)
  }
  $req = @(
    'out\K2_007A01_full_0-26.mp4',
    'qa\ffprobe_full.json',
    'qa\stitch_seams.json',
    'qa\seam_contact.png',
    'qa\g5_playback.json',
    'qa\base_sha_before.json',
    'qa\base_sha_after.json',
    'STATUS.md'
  )
  foreach ($r in $req) {
    $full = Join-Path $Root $r
    if (-not (Test-Path $full)) { [void]$fails.Add("required file missing: $r") }
    if (-not ($paths | Where-Object { $_ -ieq $full })) { [void]$fails.Add("required evidence not listed: $r") }
  }
  $uniqSrc = @($sourceShas | Select-Object -Unique)
  if ($uniqSrc -notcontains $expRg1film) { [void]$fails.Add('EXIT evidence missing unchanged RG1 source film sha 8f3a4aed...') }
  if ($uniqSrc -notcontains $expRg2film) { [void]$fails.Add('EXIT evidence missing unchanged RG2 source film sha 0ee24379...') }

  foreach ($bp in @('qa\base_sha_before.json','qa\base_sha_after.json')) {
    $f = Join-Path $Root $bp
    if (Test-Path $f) {
      $txt = (Get-Content $f -Raw -Encoding UTF8).ToLower()
      if ($txt -notmatch $expA) { [void]$fails.Add("$bp lacks mother assembled sha") }
      if ($txt -notmatch $expM) { [void]$fails.Add("$bp lacks mother modules sha") }
    }
  }

  $seams = Join-Path $Root 'qa\stitch_seams.json'
  if (Test-Path $seams) {
    try {
      $stxt = (Get-Content $seams -Raw -Encoding UTF8).ToLower()
      if ($stxt -notmatch $expRg1film) { [void]$fails.Add('stitch_seams.json lacks RG1 source sha') }
      if ($stxt -notmatch $expRg2film) { [void]$fails.Add('stitch_seams.json lacks RG2 source sha') }
      if ($stxt -notmatch '16(\.0+)?') { [void]$fails.Add('stitch_seams.json lacks 16.000s seam timestamp') }
    } catch { [void]$fails.Add("stitch_seams.json unreadable: $_") }
  }

  $mp4 = Join-Path $Root 'out\K2_007A01_full_0-26.mp4'
  if (Test-Path $mp4) {
    $ffprobe = $null
    foreach ($c in $ffprobeCandidates) { if ($c -eq 'ffprobe') { $cmd = Get-Command ffprobe -ErrorAction SilentlyContinue; if ($cmd) { $ffprobe = $cmd.Source; break } } elseif (Test-Path $c) { $ffprobe = $c; break } }
    if (-not $ffprobe) { [void]$fails.Add('ffprobe not found') }
    else {
      $raw = & $ffprobe -v error -select_streams v:0 -show_entries stream=width,height,nb_frames,r_frame_rate,avg_frame_rate,codec_name -show_entries format=duration,nb_streams -of json $mp4 2>&1 | Out-String
      $araw = & $ffprobe -v error -select_streams a -show_entries stream=codec_type -of json $mp4 2>&1 | Out-String
      try {
        $pj = $raw | ConvertFrom-Json
        $st = $pj.streams[0]
        $dur = [double]$pj.format.duration
        $w = [int]$st.width; $h = [int]$st.height
        $nf = 0; if ($st.nb_frames) { $nf = [int]$st.nb_frames }
        if ($w -ne 720 -or $h -ne 900) { [void]$fails.Add("mp4 size ${w}x${h} != 720x900") }
        if ($nf -ne 780) { [void]$fails.Add("mp4 frames=$nf != 780") }
        if ([math]::Abs($dur - 26.0) -gt 0.08) { [void]$fails.Add("mp4 duration=$dur != 26.0s") }
        $rate = [string]$st.r_frame_rate
        if ($rate -ne '30/1' -and $rate -ne '30') {
          $avg = [string]$st.avg_frame_rate
          if ($avg -ne '30/1' -and $avg -ne '30') { [void]$fails.Add("mp4 fps=$rate avg=$avg != 30") }
        }
        $codec = [string]$st.codec_name
        if ($codec -and ($codec -ne 'h264')) { [void]$fails.Add("mp4 codec=$codec != h264") }
      } catch { [void]$fails.Add('ffprobe parse failed') }
      try {
        $aj = $araw | ConvertFrom-Json
        if ($aj.streams -and @($aj.streams).Count -gt 0) { [void]$fails.Add('mp4 has an audio track (must be none)') }
      } catch { }
    }
  }

  $pb = Join-Path $Root 'qa\g5_playback.json'
  $performed = $false
  $wall = 0.0
  if (Test-Path $pb) {
    try {
      $pj2 = Get-Content $pb -Raw -Encoding UTF8 | ConvertFrom-Json
      $sp = $pj2.silent_playback
      if (-not $sp) { $sp = $pj2 }
      if ($sp.performed -eq $true -or [string]$sp.performed -eq 'true') { $performed = $true }
      $wallField = $null
      foreach ($n in @('wall_clock_sec','wall_clock_seconds','duration_sec','elapsed_sec','wallclock_sec')) {
        if ($sp.PSObject.Properties.Name -contains $n) { $wallField = $sp.$n; break }
        if ($pj2.PSObject.Properties.Name -contains $n) { $wallField = $pj2.$n; break }
      }
      if ($null -eq $wallField) { [void]$fails.Add('g5_playback missing wall_clock_sec') }
      else { $wall = [double]$wallField }
      $player = $null
      foreach ($n in @('player','player_name','app')) {
        if ($sp.PSObject.Properties.Name -contains $n -and $sp.$n) { $player = [string]$sp.$n; break }
        if ($pj2.PSObject.Properties.Name -contains $n -and $pj2.$n) { $player = [string]$pj2.$n; break }
      }
      $cmd = $null
      foreach ($n in @('command','player_command','cmdline')) {
        if ($sp.PSObject.Properties.Name -contains $n -and $sp.$n) { $cmd = [string]$sp.$n; break }
        if ($pj2.PSObject.Properties.Name -contains $n -and $pj2.$n) { $cmd = [string]$pj2.$n; break }
      }
      if (-not $player -and -not $cmd) { [void]$fails.Add('g5_playback missing player name/command') }
      else {
        $blob = ((([string]$player) + ' ' + ([string]$cmd)).ToLower())
        if ($blob -notmatch 'ffplay') { [void]$fails.Add('g5_playback player is not ffplay') }
      }
      $muted = $false
      foreach ($n in @('muted','silent','mute')) {
        if ($sp.PSObject.Properties.Name -contains $n -and ($sp.$n -eq $true -or [string]$sp.$n -eq 'true')) { $muted = $true }
        if ($pj2.PSObject.Properties.Name -contains $n -and ($pj2.$n -eq $true -or [string]$pj2.$n -eq 'true')) { $muted = $true }
      }
      if (-not $muted) { [void]$fails.Add('g5_playback muted/silent not true') }
      $shots = @()
      foreach ($n in @('start_screenshot','end_screenshot','screenshot_start','screenshot_end','start_image','end_image')) {
        $v = $null
        if ($sp.PSObject.Properties.Name -contains $n) { $v = $sp.$n }
        elseif ($pj2.PSObject.Properties.Name -contains $n) { $v = $pj2.$n }
        if ($v -is [string] -and $v) { $shots += [string]$v }
        elseif ($v -and $v.path) { $shots += [string]$v.path }
      }
      if ($pj2.screenshots) { foreach ($s in @($pj2.screenshots)) { if ($s.path) { $shots += [string]$s.path } elseif ($s -is [string]) { $shots += [string]$s } } }
      if ($sp.screenshots) { foreach ($s in @($sp.screenshots)) { if ($s.path) { $shots += [string]$s.path } elseif ($s -is [string]) { $shots += [string]$s } } }
      if ($pj2.start_capture -and $pj2.start_capture.path) { $shots += [string]$pj2.start_capture.path }
      if ($pj2.end_capture -and $pj2.end_capture.path) { $shots += [string]$pj2.end_capture.path }
      $shots = @($shots | Where-Object { $_ } | Select-Object -Unique)
      if ($shots.Count -lt 2) { [void]$fails.Add('g5_playback needs start and end screenshots') }
      foreach ($s in $shots) {
        $fp = $s
        if (-not [IO.Path]::IsPathRooted($fp)) { $fp = Join-Path $Root $fp }
        if (-not (Test-Path -LiteralPath $fp)) { [void]$fails.Add("missing screenshot $fp") }
        elseif ((Get-Item -LiteralPath $fp).LastWriteTime -le $start) { [void]$fails.Add("stale screenshot $fp") }
      }
      if (-not $performed) { [void]$fails.Add('g5 silent_playback.performed is not true') }
      if ($wall -lt 26.0) { [void]$fails.Add("wall_clock_sec=$wall < 26.0") }
    } catch { [void]$fails.Add("g5_playback unreadable: $_") }
  } else { [void]$fails.Add('qa\g5_playback.json missing') }

  $stfile = Join-Path $Root 'STATUS.md'
  if (Test-Path $stfile) {
    $s = [IO.File]::ReadAllText($stfile,[Text.Encoding]::UTF8)
    if ($s -notmatch '[\u4e00-\u9fff]') { [void]$fails.Add('STATUS has no Chinese (UTF-8 broken?)') }
    if ($s -match '\?{3,}') { [void]$fails.Add('STATUS contains ??? (Chinese lost)') }
  }
}

function Find-NewWrites([string]$tree, [string]$label){
  if (-not (Test-Path $tree)) { [void]$fails.Add("$label tree missing: $tree"); return }
  $hits = @()
  Get-ChildItem -LiteralPath $tree -Recurse -File -Force -ErrorAction SilentlyContinue | ForEach-Object {
    if ($_.LastWriteTime -gt $start) { $hits += ($_.FullName + ' mtime=' + $_.LastWriteTime.ToString('s')) }
  }
  if ($hits.Count -gt 0) {
    $show = $hits | Select-Object -First 8
    [void]$fails.Add(("$label tree has {0} write(s) after session start: {1}" -f $hits.Count, ($show -join ' ; ')))
  }
}
Find-NewWrites $G1 'G1'
Find-NewWrites $G2 'G2'
Find-NewWrites $L2 'L2'
Find-NewWrites $L3 'L3'
Find-NewWrites $RG1 'RG1'
Find-NewWrites $RG2 'RG2'

$g2b = Join-Path $G2 'work\K2_007A01_greybox_g2.blend'
$g2f = Join-Path $G2 'out\K2_007A01_g2_S05-S06.mp4'
$g1f = Join-Path $G1 'out\K2_007A01_g1_S01-S04.mp4'
$g1b = Join-Path $G1 'work\K2_007A01_greybox_g1.blend'
$l3b = Join-Path $L3 'work\K2_007A01_layout_l3.blend'
$l3e = Join-Path $L3 'EXIT_L3.json'
$l3c = Join-Path $L3 'qa\camera_plan.json'
$l3s = Join-Path $L3 'qa\squad_timeline.json'
$l3h = Join-Path $L3 'qa\horde_plan.json'
$rg1b = Join-Path $RG1 'work\K2_007A01_rerender_rg1.blend'
$rg1f = Join-Path $RG1 'out\K2_007A01_rg1_S01-S04.mp4'
$rg1e = Join-Path $RG1 'EXIT_RG1.json'
$rg1c = Join-Path $RG1 'qa\camera_end_16s.json'
$rg2b = Join-Path $RG2 'work\K2_007A01_rerender_rg2.blend'
$rg2f = Join-Path $RG2 'out\K2_007A01_rg2_S05-S06.mp4'
$rg2e = Join-Path $RG2 'EXIT_RG2.json'
$wrg1 = Join-Path $Root 'ref\K2_007A01_rg1_S01-S04.mp4'
$wrg2 = Join-Path $Root 'ref\K2_007A01_rg2_S05-S06.mp4'
if (Test-Path $g2b) { $s=Get-Sha256 $g2b; if ($s -ne $expG2) { [void]$fails.Add("G2 work blend mutated: $s") } } else { [void]$fails.Add('G2 work blend missing') }
if (Test-Path $g2f) { $s=Get-Sha256 $g2f; if ($s -ne $expG2film) { [void]$fails.Add("G2 film mutated: $s") } } else { [void]$fails.Add('G2 film missing') }
if (Test-Path $g1f) { $s=Get-Sha256 $g1f; if ($s -ne $expG1film) { [void]$fails.Add("G1 film mutated: $s") } } else { [void]$fails.Add('G1 film missing') }
if (Test-Path $g1b) { $s=Get-Sha256 $g1b; if ($s -ne $expG1) { [void]$fails.Add("G1 work blend mutated: $s") } }
if (Test-Path $l3b) { $s=Get-Sha256 $l3b; if ($s -ne $expL3) { [void]$fails.Add("L3 work blend mutated: $s") } } else { [void]$fails.Add('L3 work blend missing') }
if (Test-Path $l3e) { $s=Get-Sha256 $l3e; if ($s -ne $expExitL3) { [void]$fails.Add("L3 EXIT mutated: $s") } } else { [void]$fails.Add('L3 EXIT missing') }
if (Test-Path $l3c) { $s=Get-Sha256 $l3c; if ($s -ne $expCam) { [void]$fails.Add("L3 camera_plan mutated: $s") } }
if (Test-Path $l3s) { $s=Get-Sha256 $l3s; if ($s -ne $expSquad) { [void]$fails.Add("L3 squad_timeline mutated: $s") } }
if (Test-Path $l3h) { $s=Get-Sha256 $l3h; if ($s -ne $expHorde) { [void]$fails.Add("L3 horde_plan mutated: $s") } }
if (Test-Path $rg1b) { $s=Get-Sha256 $rg1b; if ($s -ne $expRg1work) { [void]$fails.Add("RG1 work blend mutated: $s") } } else { [void]$fails.Add('RG1 work blend missing') }
if (Test-Path $rg1f) { $s=Get-Sha256 $rg1f; if ($s -ne $expRg1film) { [void]$fails.Add("RG1 film mutated: $s") } } else { [void]$fails.Add('RG1 film missing') }
if (Test-Path $rg1e) { $s=Get-Sha256 $rg1e; if ($s -ne $expExitRg1) { [void]$fails.Add("RG1 EXIT mutated: $s") } } else { [void]$fails.Add('RG1 EXIT missing') }
if (Test-Path $rg1c) { $s=Get-Sha256 $rg1c; if ($s -ne $expCamEnd) { [void]$fails.Add("RG1 camera_end_16s mutated: $s") } } else { [void]$fails.Add('RG1 camera_end_16s missing') }
if (Test-Path $rg2b) { $s=Get-Sha256 $rg2b; if ($s -ne $expRg2work) { [void]$fails.Add("RG2 work blend mutated: $s") } } else { [void]$fails.Add('RG2 work blend missing') }
if (Test-Path $rg2f) { $s=Get-Sha256 $rg2f; if ($s -ne $expRg2film) { [void]$fails.Add("RG2 film mutated: $s") } } else { [void]$fails.Add('RG2 film missing') }
if (Test-Path $rg2e) { $s=Get-Sha256 $rg2e; if ($s -ne $expExitRg2) { [void]$fails.Add("RG2 EXIT mutated: $s") } } else { [void]$fails.Add('RG2 EXIT missing') }
if (Test-Path $wrg1) { $s=Get-Sha256 $wrg1; if ($s -ne $expRg1film) { [void]$fails.Add("W ref RG1 film mutated: $s") } } else { [void]$fails.Add('W ref RG1 film missing') }
if (Test-Path $wrg2) { $s=Get-Sha256 $wrg2; if ($s -ne $expRg2film) { [void]$fails.Add("W ref RG2 film mutated: $s") } } else { [void]$fails.Add('W ref RG2 film missing') }

$res = [ordered]@{ validated_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); session_start=$SessionStart; mother_assembled=$ma; mother_modules=$mm; rg1_film=$(if(Test-Path $rg1f){Get-Sha256 $rg1f}else{'MISSING'}); rg2_film=$(if(Test-Path $rg2f){Get-Sha256 $rg2f}else{'MISSING'}); checked=$checked; fails=$fails; verdict=$(if($fails.Count -eq 0){'PASS'}else{'FAIL'}) }
[IO.File]::WriteAllText((Join-Path $Root ("EXIT_{0}.validation.json" -f $Phase)), ($res | ConvertTo-Json -Depth 5), (New-Object Text.UTF8Encoding $false))
if ($fails.Count -gt 0) {
  if (Test-Path $ex) {
    $bak = $ex + '.bak_' + (Get-Date -Format 'yyyyMMdd_HHmmss')
    Copy-Item -LiteralPath $ex -Destination $bak -Force
    Write-Output ("BACKED_UP_EXIT $bak")
  }
  if ($j) { $j.result = 'FAIL'; $j | Add-Member -NotePropertyName runner_fail_reasons -NotePropertyValue @($fails) -Force; $out = $j }
  else { $out = [ordered]@{ result='FAIL'; stage=$Phase; runner_fail_reasons=@($fails) } }
  [IO.File]::WriteAllText($ex, ($out | ConvertTo-Json -Depth 6), (New-Object Text.UTF8Encoding $false))
  Write-Output ("VALIDATION FAIL: " + ($fails -join ' | '))
} else { Write-Output 'VALIDATION PASS' }
