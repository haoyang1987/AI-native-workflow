# EXIT machine gate validator for K2_007A01 rerender RG2. Backs up EXIT (timestamp) before any overwrite.
# Gates (BRIEF §5): evidence exists and SHA matches; mtime later than session start;
# mother SHA == locks; L2/L3/G1/G2/RG1 trees have no writes after session start and frozen SHAs hold;
# mp4 10.0s+/-0.08 / 300 frames / 30fps / 720x900; collision hits=0; horde_wall_hits=0;
# g5 silent_playback.performed=true and wall_clock_sec >= 10.0;
# frame 481 camera delta vs camera_end_16s = 0; camera_cut_count=0;
# squad 4 people until frame 651, then 7. Any miss -> FAIL.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expSrc='c7c796e05353c1f546da7c7b0acf9af71e917a8b01950e4e92f5620e2aa001d0'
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
$expExitRg1='6ce55548de41547ad55526e63dc22c1eee4fa849bd0cd713ffe9a0ab45906699'
$expRg1film='8f3a4aed5adb31d9c5972aa3cee10f5039addd772a9e9e6db58efc6904b333bf'
$lockLoc = @(24.309999465942383, 29.399999618530273, 8.979999542236328)
$lockRot = @(0.7853982448577881, 3.893860878179112e-08, 1.5707964897155762)
$lockLens = 31.799999237060547
$forbidSession = @(
  'unknown','pending',
  '01a1cd63-aa7c-7803-829b-23ebe248bf1a',
  '01a1cdb0-ed28-7ce3-a1af-302a55bfdf1d',
  '01a1cdf2-68ae-7600-b96c-0c2a97c53a80',
  '01a1ce59-8163-7ca3-b36d-5bfd21738796',
  '01a1ce77-2661-7480-9d75-71c1dcf90092',
  '01a1cee6-5aa6-7d22-9cfb-79363352b744'
)
$Mo='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$L3='C:\Users\Administrator\k2_replica\K2_007A01_layout_l3'
$G1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
$RG1='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1'
$ffprobeCandidates = @(
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe',
  'ffprobe'
)
$ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
$start = [DateTimeOffset]::Parse($SessionStart).LocalDateTime
$fails = New-Object System.Collections.ArrayList; $checked = New-Object System.Collections.ArrayList
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
function Get-Prop($obj, [string[]]$names) {
  if (-not $obj) { return $null }
  foreach ($n in $names) {
    if ($obj.PSObject.Properties.Name -contains $n) { return $obj.$n }
  }
  return $null
}
function Get-Num($v) {
  if ($null -eq $v) { return $null }
  try { return [double]$v } catch { return $null }
}

$ma = Get-Sha256 "$Mo\K2_SCN01_assembled_v3e_r9.blend"; $mm = Get-Sha256 "$Mo\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA) { [void]$fails.Add("mother assembled changed: $ma") }
if ($mm -ne $expM) { [void]$fails.Add("mother modules changed: $mm") }

$j = $null
if (-not (Test-Path $ex)) { [void]$fails.Add('EXIT file missing') } else { try { $j = Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json } catch { [void]$fails.Add('EXIT not valid JSON') } }
if ($j) {
  if ([string]$j.stage -ne 'RG2') { [void]$fails.Add("stage=$($j.stage) != RG2") }
  if ($j.result -ne 'PASS') { [void]$fails.Add("codex result=$($j.result)") }
  if ($HasAsk) { [void]$fails.Add('open ASK in this session') }
  $sess = [string]$j.session
  if (-not $sess -or ($forbidSession -contains $sess.ToLower())) { [void]$fails.Add("session invalid: $sess") }
  $paths = @()
  foreach ($e in @($j.evidence)) {
    $p = [string]$e.path; $paths += $p
    $row = [ordered]@{ check=$e.check; path=$p; claimed=$e.sha256; actual=$null; fresh=$null; ok=$false }
    if (-not (Test-Path $p)) { [void]$fails.Add("missing $p") }
    else {
      $row.actual = Get-Sha256 $p; $row.fresh = ((Get-Item $p).LastWriteTime -gt $start)
      if ($row.actual -ne ([string]$e.sha256).ToLower()) { [void]$fails.Add("sha mismatch $p") }
      elseif (-not $row.fresh) { [void]$fails.Add("stale (older than session) $p") }
      else { $row.ok = $true }
    }
    [void]$checked.Add($row)
  }
  $req = New-Object System.Collections.ArrayList
  foreach ($r in @(
    'out\K2_007A01_rg2_S05-S06.mp4',
    'qa\K2_007A01_rg2_collision_summary.json',
    'qa\camera_vs_l3.json',
    'qa\squad_vs_l3.json',
    'out\K2_007A01_rg2_top_S05.png',
    'out\K2_007A01_rg2_top_S06.png',
    'out\K2_007A01_rg2_top_overview.png',
    'out\compare\K2_007A01_rg2_S05_sidebyside.png',
    'out\compare\K2_007A01_rg2_S06_sidebyside.png',
    'qa\greybox_review.json',
    'qa\g5_playback.json',
    'qa\base_sha_before.json',
    'qa\base_sha_after.json',
    'qa\src_copy_sha_before.json',
    'work\K2_007A01_rerender_rg2.blend',
    'STATUS.md'
  )) { [void]$req.Add($r) }
  foreach ($r in $req) {
    $full = Join-Path $Root $r
    if (-not (Test-Path $full)) { [void]$fails.Add("required file missing: $r") }
    if (-not ($paths | Where-Object { $_ -ieq $full })) { [void]$fails.Add("required evidence not listed: $r") }
  }
  # per-frame collision CSV
  $csvHits = @($paths | Where-Object { $_ -match '(?i)collision.*\.csv$' -or $_ -match '(?i)per[_-]?frame.*\.csv$' })
  $qaCsv = @(Get-ChildItem -LiteralPath (Join-Path $Root 'qa') -Filter '*.csv' -ErrorAction SilentlyContinue)
  if ($csvHits.Count -eq 0) {
    $local = @($qaCsv | Where-Object { $_.Name -match '(?i)collision|per[_-]?frame' })
    if ($local.Count -eq 0) { [void]$fails.Add('collision per-frame CSV missing') }
    else { [void]$fails.Add('collision per-frame CSV not listed in EXIT evidence') }
  } else {
    foreach ($c in $csvHits) { if (-not (Test-Path -LiteralPath $c)) { [void]$fails.Add("missing csv $c") } }
  }
  foreach ($bp in @('qa\base_sha_before.json','qa\base_sha_after.json')) {
    $f = Join-Path $Root $bp
    if (Test-Path $f) {
      $txt = (Get-Content $f -Raw -Encoding UTF8).ToLower()
      if ($txt -notmatch $expA) { [void]$fails.Add("$bp lacks mother assembled sha") }
      if ($txt -notmatch $expM) { [void]$fails.Add("$bp lacks mother modules sha") }
    }
  }
  $srcrec = Join-Path $Root 'qa\src_copy_sha_before.json'
  if (Test-Path $srcrec) {
    $txt = (Get-Content $srcrec -Raw -Encoding UTF8).ToLower()
    if ($txt -notmatch $expSrc) { [void]$fails.Add('src_copy_sha_before lacks locked RG1 work sha') }
  }
  $col = Join-Path $Root 'qa\K2_007A01_rg2_collision_summary.json'
  if (Test-Path $col) {
    try {
      $cj = Get-Content $col -Raw -Encoding UTF8 | ConvertFrom-Json
      $hits = $null
      if ($null -ne $cj.hits) { $hits = [int]$cj.hits }
      elseif ($null -ne $cj.hit_count) { $hits = [int]$cj.hit_count }
      elseif ($null -ne $cj.illegal_total) { $hits = [int]$cj.illegal_total }
      if ($null -eq $hits) { [void]$fails.Add('collision summary missing hits') }
      elseif ($hits -ne 0) { [void]$fails.Add("collision hits=$hits") }
      $hw = $null
      foreach ($n in @('horde_wall_hits','hordeWallHits','horde_wall_hit_count')) {
        if ($cj.PSObject.Properties.Name -contains $n) { $hw = [int]$cj.$n; break }
      }
      if ($null -eq $hw) { [void]$fails.Add('collision summary missing horde_wall_hits') }
      elseif ($hw -ne 0) { [void]$fails.Add("horde_wall_hits=$hw") }
    } catch { [void]$fails.Add('collision summary unreadable') }
  }
  $camf = Join-Path $Root 'qa\camera_vs_l3.json'
  if (Test-Path $camf) {
    try {
      $cv = Get-Content $camf -Raw -Encoding UTF8 | ConvertFrom-Json
      $cuts = Get-Prop $cv @('camera_cut_count','cut_count','cuts')
      if ($null -eq $cuts) { [void]$fails.Add('camera_vs_l3 missing camera_cut_count') }
      elseif ([int]$cuts -ne 0) { [void]$fails.Add("camera_cut_count=$cuts != 0") }
      $samples = @()
      foreach ($n in @('samples','frames','points','comparisons')) {
        if ($cv.PSObject.Properties.Name -contains $n) { $samples = @($cv.$n); break }
      }
      $s481 = $null
      foreach ($s in $samples) {
        $fr = Get-Num (Get-Prop $s @('frame','frame_number','scene_frame'))
        $ts = Get-Num (Get-Prop $s @('time_s','t','time','seconds'))
        if (($null -ne $fr -and [int]$fr -eq 481) -or ($null -ne $ts -and [math]::Abs($ts - 16.0) -lt 0.02)) { $s481 = $s; break }
      }
      if (-not $s481) { [void]$fails.Add('camera_vs_l3 missing frame 481 / 16.000s sample') }
      else {
        $eps = 1e-9
        $dloc = Get-Num (Get-Prop $s481 @('location_delta_norm_m','location_delta_m_norm','delta_loc_norm'))
        $drot = Get-Num (Get-Prop $s481 @('rotation_max_abs_deg','rotation_delta_deg','delta_rot_deg'))
        $dlens = Get-Num (Get-Prop $s481 @('lens_delta_mm','delta_lens_mm'))
        if ($null -ne $dloc -and [math]::Abs($dloc) -gt $eps) { [void]$fails.Add("frame 481 location_delta_norm_m=$dloc != 0") }
        if ($null -ne $drot -and [math]::Abs($drot) -gt $eps) { [void]$fails.Add("frame 481 rotation_delta=$drot != 0") }
        if ($null -ne $dlens -and [math]::Abs($dlens) -gt $eps) { [void]$fails.Add("frame 481 lens_delta_mm=$dlens != 0") }
        $actual = Get-Prop $s481 @('actual','camera','value')
        if (-not $actual) { $actual = $s481 }
        $loc = Get-Prop $actual @('location','loc','position')
        $rot = Get-Prop $actual @('rotation_euler_rad','rotation','rotation_euler')
        $lens = Get-Num (Get-Prop $actual @('lens_mm','lens'))
        if ($loc) {
          $arr = @($loc)
          if ($arr.Count -ge 3) {
            for ($i=0; $i -lt 3; $i++) {
              $dv = [math]::Abs((Get-Num $arr[$i]) - $lockLoc[$i])
              if ($dv -gt $eps) { [void]$fails.Add("frame 481 location[$i] delta=$dv != 0") }
            }
          } else { [void]$fails.Add('frame 481 actual location incomplete') }
        } elseif ($null -eq $dloc) { [void]$fails.Add('frame 481 missing location actual/delta') }
        if ($rot) {
          $arr = @($rot)
          if ($arr.Count -ge 3) {
            for ($i=0; $i -lt 3; $i++) {
              $dv = [math]::Abs((Get-Num $arr[$i]) - $lockRot[$i])
              if ($dv -gt $eps) { [void]$fails.Add("frame 481 rotation[$i] delta=$dv != 0") }
            }
          } else { [void]$fails.Add('frame 481 actual rotation incomplete') }
        } elseif ($null -eq $drot) { [void]$fails.Add('frame 481 missing rotation actual/delta') }
        if ($null -ne $lens) {
          $dv = [math]::Abs($lens - $lockLens)
          if ($dv -gt $eps) { [void]$fails.Add("frame 481 lens_mm delta=$dv != 0") }
        } elseif ($null -eq $dlens) { [void]$fails.Add('frame 481 missing lens actual/delta') }
      }
    } catch { [void]$fails.Add("camera_vs_l3 unreadable: $_") }
  }
  $sqf = Join-Path $Root 'qa\squad_vs_l3.json'
  if (Test-Path $sqf) {
    try {
      $sv = Get-Content $sqf -Raw -Encoding UTF8 | ConvertFrom-Json
      $events = @()
      foreach ($n in @('events_actual','events','samples','points','counts')) {
        if ($sv.PSObject.Properties.Name -contains $n) { $events = @($sv.$n); break }
      }
      $countAt = @{}
      foreach ($ev in $events) {
        $fr = Get-Num (Get-Prop $ev @('frame','frame_number','scene_frame'))
        $cnt = Get-Num (Get-Prop $ev @('count','headcount','people','n'))
        if ($null -ne $fr -and $null -ne $cnt) { $countAt[[int]$fr] = [int]$cnt }
      }
      $c481 = $null
      if ($countAt.ContainsKey(481)) { $c481 = $countAt[481] }
      else {
        $c481 = Get-Num (Get-Prop $sv @('count_at_frame_481','count_start','start_count'))
        if ($null -eq $c481) {
          $before = @($countAt.Keys | Where-Object { $_ -le 481 } | Sort-Object)
          if ($before.Count -gt 0) { $c481 = $countAt[$before[-1]] }
        }
      }
      $c651 = $null
      if ($countAt.ContainsKey(651)) { $c651 = $countAt[651] }
      else { $c651 = Get-Num (Get-Prop $sv @('count_at_frame_651','count_after_add','end_count')) }
      if ($null -eq $c481) { [void]$fails.Add('squad_vs_l3 missing count at frame 481') }
      elseif ([int]$c481 -ne 4) { [void]$fails.Add("squad count at frame 481=$c481 != 4") }
      if ($null -eq $c651) { [void]$fails.Add('squad_vs_l3 missing count at frame 651') }
      elseif ([int]$c651 -ne 7) { [void]$fails.Add("squad count at frame 651=$c651 != 7") }
      $early7 = @($countAt.Keys | Where-Object { $_ -lt 651 -and $countAt[$_] -ge 7 } | Sort-Object)
      if ($early7.Count -gt 0) { [void]$fails.Add("squad reached 7 before frame 651 at frame=$($early7[0])") }
    } catch { [void]$fails.Add("squad_vs_l3 unreadable: $_") }
  }
  $mp4 = Join-Path $Root 'out\K2_007A01_rg2_S05-S06.mp4'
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
        if ($nf -ne 300) { [void]$fails.Add("mp4 frames=$nf != 300") }
        if ([math]::Abs($dur - 10.0) -gt 0.08) { [void]$fails.Add("mp4 duration=$dur != 10.0s") }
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
      $muted = $false
      foreach ($n in @('muted','silent','mute')) {
        if ($sp.PSObject.Properties.Name -contains $n -and ($sp.$n -eq $true -or [string]$sp.$n -eq 'true')) { $muted = $true }
        if ($pj2.PSObject.Properties.Name -contains $n -and ($pj2.$n -eq $true -or [string]$pj2.$n -eq 'true')) { $muted = $true }
      }
      if (-not $muted) { [void]$fails.Add('g5_playback muted/silent not true') }
      $shots = @()
      foreach ($n in @('start_screenshot','end_screenshot','screenshot_start','screenshot_end','start_image','end_image')) {
        $v = $null
        if ($sp.PSObject.Properties.Name -contains $n) { $v = [string]$sp.$n }
        elseif ($pj2.PSObject.Properties.Name -contains $n) { $v = [string]$pj2.$n }
        if ($v) { $shots += $v }
      }
      if ($pj2.screenshots) { foreach ($s in @($pj2.screenshots)) { if ($s.path) { $shots += [string]$s.path } elseif ($s -is [string]) { $shots += [string]$s } } }
      if ($sp.screenshots) { foreach ($s in @($sp.screenshots)) { if ($s.path) { $shots += [string]$s.path } elseif ($s -is [string]) { $shots += [string]$s } } }
      if ($pj2.start_capture -and $pj2.start_capture.path) { $shots += [string]$pj2.start_capture.path }
      if ($pj2.end_capture -and $pj2.end_capture.path) { $shots += [string]$pj2.end_capture.path }
      $shots = @($shots | Select-Object -Unique)
      if ($shots.Count -lt 2) { [void]$fails.Add('g5_playback needs start and end screenshots') }
      foreach ($s in $shots) {
        $fp = $s
        if (-not [IO.Path]::IsPathRooted($fp)) { $fp = Join-Path $Root $fp }
        if (-not (Test-Path -LiteralPath $fp)) { [void]$fails.Add("missing screenshot $fp") }
        elseif ((Get-Item -LiteralPath $fp).LastWriteTime -le $start) { [void]$fails.Add("stale screenshot $fp") }
        elseif (-not ($paths | Where-Object { $_ -ieq $fp })) { [void]$fails.Add("screenshot not listed in EXIT evidence: $fp") }
      }
      if (-not $performed) { [void]$fails.Add('g5 silent_playback.performed is not true') }
      if ($wall -lt 10.0) { [void]$fails.Add("wall_clock_sec=$wall < 10.0") }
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
if (Test-Path $g2b) { $s=Get-Sha256 $g2b; if ($s -ne $expG2) { [void]$fails.Add("G2 work blend mutated: $s") } } else { [void]$fails.Add('G2 work blend missing') }
if (Test-Path $g2f) { $s=Get-Sha256 $g2f; if ($s -ne $expG2film) { [void]$fails.Add("G2 film mutated: $s") } } else { [void]$fails.Add('G2 film missing') }
if (Test-Path $g1f) { $s=Get-Sha256 $g1f; if ($s -ne $expG1film) { [void]$fails.Add("G1 film mutated: $s") } } else { [void]$fails.Add('G1 film missing') }
if (Test-Path $g1b) { $s=Get-Sha256 $g1b; if ($s -ne $expG1) { [void]$fails.Add("G1 work blend mutated: $s") } }
if (Test-Path $l3b) { $s=Get-Sha256 $l3b; if ($s -ne $expL3) { [void]$fails.Add("L3 work blend mutated: $s") } } else { [void]$fails.Add('L3 work blend missing') }
if (Test-Path $l3e) { $s=Get-Sha256 $l3e; if ($s -ne $expExitL3) { [void]$fails.Add("L3 EXIT mutated: $s") } } else { [void]$fails.Add('L3 EXIT missing') }
if (Test-Path $l3c) { $s=Get-Sha256 $l3c; if ($s -ne $expCam) { [void]$fails.Add("L3 camera_plan mutated: $s") } }
if (Test-Path $l3s) { $s=Get-Sha256 $l3s; if ($s -ne $expSquad) { [void]$fails.Add("L3 squad_timeline mutated: $s") } }
if (Test-Path $l3h) { $s=Get-Sha256 $l3h; if ($s -ne $expHorde) { [void]$fails.Add("L3 horde_plan mutated: $s") } }
if (Test-Path $rg1b) { $s=Get-Sha256 $rg1b; if ($s -ne $expSrc) { [void]$fails.Add("RG1 work blend mutated: $s") } } else { [void]$fails.Add('RG1 work blend missing') }
if (Test-Path $rg1f) { $s=Get-Sha256 $rg1f; if ($s -ne $expRg1film) { [void]$fails.Add("RG1 film mutated: $s") } } else { [void]$fails.Add('RG1 film missing') }
if (Test-Path $rg1e) { $s=Get-Sha256 $rg1e; if ($s -ne $expExitRg1) { [void]$fails.Add("RG1 EXIT mutated: $s") } } else { [void]$fails.Add('RG1 EXIT missing') }
if (Test-Path $rg1c) { $s=Get-Sha256 $rg1c; if ($s -ne $expCamEnd) { [void]$fails.Add("RG1 camera_end_16s mutated: $s") } } else { [void]$fails.Add('RG1 camera_end_16s missing') }

$res = [ordered]@{ validated_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); session_start=$SessionStart; mother_assembled=$ma; mother_modules=$mm; l3_work=$(if(Test-Path $l3b){Get-Sha256 $l3b}else{'MISSING'}); rg1_work=$(if(Test-Path $rg1b){Get-Sha256 $rg1b}else{'MISSING'}); g2_film=$(if(Test-Path $g2f){Get-Sha256 $g2f}else{'MISSING'}); g1_film=$(if(Test-Path $g1f){Get-Sha256 $g1f}else{'MISSING'}); checked=$checked; fails=$fails; verdict=$(if($fails.Count -eq 0){'PASS'}else{'FAIL'}) }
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
