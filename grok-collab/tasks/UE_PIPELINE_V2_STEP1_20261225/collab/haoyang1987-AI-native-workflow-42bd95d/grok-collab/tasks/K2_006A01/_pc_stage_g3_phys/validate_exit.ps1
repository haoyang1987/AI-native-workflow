# EXIT machine gate validator for K2_006A01 greybox G3_PHYS. Rewrites EXIT_G3_PHYS.json to FAIL if any check fails.
# Backs up EXIT (timestamp) before any overwrite. Does not relax:
# evidence exists and SHA matches; mtime later than session start; mother SHA == locks;
# old G1/G1_PHYS/G2/G2_PHYS/G3 lock SHAs unchanged; collision hits=0;
# mp4 16.0s+/-0.08 / 480 frames / 30fps / 800x1000 / H.264 / no audio;
# film camera is not straight-down ORTHO (camera_vs_ref);
# 28 required evidence items (BRIEF §4);
# g5 silent_playback.performed=true and wall_clock_sec >= 16.0. Any miss -> FAIL.
# Note: runner finally re-runs this validator and may overwrite validation.json; that is expected.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$Mo='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$ffprobeCandidates = @(
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe',
  'ffprobe'
)
$ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
$start = [DateTimeOffset]::Parse($SessionStart).LocalDateTime
$fails = New-Object System.Collections.ArrayList; $checked = New-Object System.Collections.ArrayList
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma = Get-Sha256 "$Mo\K2_SCN01_assembled_v3e_r9.blend"; $mm = Get-Sha256 "$Mo\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA) { [void]$fails.Add("mother assembled changed: $ma") }
if ($mm -ne $expM) { [void]$fails.Add("mother modules changed: $mm") }
$j = $null
if (-not (Test-Path $ex)) { [void]$fails.Add('EXIT file missing') } else { try { $j = Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json } catch { [void]$fails.Add('EXIT not valid JSON') } }
if ($j) {
  if ($j.result -ne 'PASS') { [void]$fails.Add("codex result=$($j.result)") }
  if ($HasAsk) { [void]$fails.Add('open ASK in this session') }
  if ($j.stage -and ([string]$j.stage -ne 'G3_PHYS')) { [void]$fails.Add("EXIT stage=$($j.stage) != G3_PHYS") }
  $paths = @(); $checks = @()
  foreach ($e in @($j.evidence)) {
    $p = [string]$e.path; $paths += $p; $checks += [string]$e.check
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
  $req = @(
    @{check='mp4'; path='out\K2_006A01_g3_phys_L11.mp4'},
    @{check='collision'; path='qa\K2_006A01_g3_phys_collision_summary.json'},
    @{check='collision_csv'; path='qa\K2_006A01_g3_phys_collision_frames.csv'},
    @{check='top_S07'; path='out\K2_006A01_g3_phys_top_S07.png'},
    @{check='top_S08'; path='out\K2_006A01_g3_phys_top_S08.png'},
    @{check='top_S09'; path='out\K2_006A01_g3_phys_top_S09.png'},
    @{check='top_overview'; path='out\K2_006A01_g3_phys_top_overview.png'},
    @{check='compare_S07'; path='out\compare\K2_006A01_g3_phys_S07_sidebyside.png'},
    @{check='compare_S08'; path='out\compare\K2_006A01_g3_phys_S08_sidebyside.png'},
    @{check='compare_S09'; path='out\compare\K2_006A01_g3_phys_S09_sidebyside.png'},
    @{check='greybox_review'; path='qa\greybox_review.json'},
    @{check='camera_vs_ref'; path='qa\camera_vs_ref.json'},
    @{check='g5_playback'; path='qa\g5_playback.json'},
    @{check='base_sha_before'; path='qa\base_sha_before.json'},
    @{check='base_sha_after'; path='qa\base_sha_after.json'},
    @{check='physics_events'; path='qa\physics_events.json'},
    @{check='physics_bake_summary'; path='qa\physics_bake_summary.json'},
    @{check='physics_replay_check'; path='qa\physics_replay_check.json'},
    @{check='frame_consistency'; path='qa\frame_consistency.json'},
    @{check='camera_visual_review'; path='qa\camera_visual_review.json'},
    @{check='input_locks'; path='qa\input_locks.json'},
    @{check='c18_asset_search'; path='qa\c18_asset_search.json'},
    @{check='work_blend'; path='work\K2_006A01_greybox_g3_phys.blend'},
    @{check='STATUS'; path='STATUS.md'},
    @{check='keyframe_contact'; path='qa\keyframe_contact.png'},
    @{check='small_screen'; path='qa\small_screen_contact.png'},
    @{check='g5_start'; path='qa\g5_playback\start.png'},
    @{check='g5_end'; path='qa\g5_playback\end.png'}
  )
  if ($req.Count -ne 28) { [void]$fails.Add("internal: required evidence count=$($req.Count) != 28") }
  foreach ($r in $req) {
    $full = Join-Path $Root $r.path
    if (-not (Test-Path $full)) { [void]$fails.Add("required file missing: $($r.path)") }
    if (-not ($paths | Where-Object { $_ -ieq $full })) { [void]$fails.Add("required evidence not listed: $($r.path)") }
    if (-not ($checks | Where-Object { $_ -eq $r.check })) { [void]$fails.Add("required evidence check missing: $($r.check)") }
  }
  foreach ($bp in @('qa\base_sha_before.json','qa\base_sha_after.json')) {
    $f = Join-Path $Root $bp
    if (Test-Path $f) {
      $txt = (Get-Content $f -Raw -Encoding UTF8).ToLower()
      if ($txt -notmatch $expA) { [void]$fails.Add("$bp lacks mother assembled sha") }
      if ($txt -notmatch $expM) { [void]$fails.Add("$bp lacks mother modules sha") }
    }
  }
  $col = Join-Path $Root 'qa\K2_006A01_g3_phys_collision_summary.json'
  if (Test-Path $col) { try { $cj = Get-Content $col -Raw -Encoding UTF8 | ConvertFrom-Json; $hits = $null; if ($null -ne $cj.hits) { $hits = [int]$cj.hits } elseif ($null -ne $cj.hit_count) { $hits = [int]$cj.hit_count } elseif ($null -ne $cj.illegal_total) { $hits = [int]$cj.illegal_total }; if ($null -eq $hits) { [void]$fails.Add('collision summary missing hits') } elseif ($hits -ne 0) { [void]$fails.Add("collision hits=$hits") } } catch { [void]$fails.Add('collision summary unreadable') } }
  $cam = Join-Path $Root 'qa\camera_vs_ref.json'
  if (Test-Path $cam) {
    try {
      $cv = Get-Content $cam -Raw -Encoding UTF8 | ConvertFrom-Json
      $cls = [string]$cv.film_camera_class
      $ortho = $cv.is_straight_down_ortho
      if ([string]::IsNullOrWhiteSpace($cls)) { [void]$fails.Add('camera_vs_ref missing film_camera_class') }
      elseif ($cls -match '(?i)ortho') { [void]$fails.Add("film_camera_class=$cls is ortho") }
      if ($null -eq $ortho) { [void]$fails.Add('camera_vs_ref missing is_straight_down_ortho') }
      elseif ([bool]$ortho) { [void]$fails.Add('camera_vs_ref is_straight_down_ortho=true') }
      if ($cv.PSObject.Properties.Name -contains 'shots' -and $cv.shots) {
        foreach ($sh in @($cv.shots)) {
          $sc = [string]$sh.film_camera_class
          if ($sc -and ($sc -match '(?i)ortho')) { [void]$fails.Add("shot $($sh.id) film_camera_class=$sc is ortho") }
          if ($null -ne $sh.is_straight_down_ortho -and [bool]$sh.is_straight_down_ortho) { [void]$fails.Add("shot $($sh.id) is_straight_down_ortho=true") }
        }
      }
    } catch { [void]$fails.Add('camera_vs_ref unreadable') }
  }
  $mp4 = Join-Path $Root 'out\K2_006A01_g3_phys_L11.mp4'
  if (Test-Path $mp4) {
    $ffprobe = $null
    foreach ($c in $ffprobeCandidates) { if ($c -eq 'ffprobe') { $cmd = Get-Command ffprobe -ErrorAction SilentlyContinue; if ($cmd) { $ffprobe = $cmd.Source; break } } elseif (Test-Path $c) { $ffprobe = $c; break } }
    if (-not $ffprobe) { [void]$fails.Add('ffprobe not found') }
    else {
      $raw = & $ffprobe -v error -select_streams v:0 -show_entries stream=width,height,nb_frames,r_frame_rate,avg_frame_rate,codec_name -show_entries format=duration -of json $mp4 2>&1 | Out-String
      $araw = & $ffprobe -v error -select_streams a -show_entries stream=codec_type -of json $mp4 2>&1 | Out-String
      try {
        $pj = $raw | ConvertFrom-Json
        $st = $pj.streams[0]
        $dur = [double]$pj.format.duration
        $w = [int]$st.width; $h = [int]$st.height
        $nf = 0; if ($st.nb_frames) { $nf = [int]$st.nb_frames }
        if ($w -ne 800 -or $h -ne 1000) { [void]$fails.Add("mp4 size ${w}x${h} != 800x1000") }
        if ($nf -ne 480) { [void]$fails.Add("mp4 frames=$nf != 480") }
        if ([math]::Abs($dur - 16.0) -gt 0.08) { [void]$fails.Add("mp4 duration=$dur != 16.0s") }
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
      if ($wall -lt 16.0) { [void]$fails.Add("wall_clock_sec=$wall < 16.0") }
    } catch { [void]$fails.Add("g5_playback unreadable: $_") }
  } else { [void]$fails.Add('qa\g5_playback.json missing') }

  $stfile = Join-Path $Root 'STATUS.md'
  if (Test-Path $stfile) { $s = [IO.File]::ReadAllText($stfile,[Text.Encoding]::UTF8); if ($s -notmatch '[\u4e00-\u9fff]') { [void]$fails.Add('STATUS has no Chinese (UTF-8 broken?)') }; if ($s -match '\?{3,}') { [void]$fails.Add('STATUS contains ??? (Chinese lost)') } }
}

function Check-Frozen([string]$path, [string]$exp, [string]$label) {
  if (-not (Test-Path $path)) { [void]$fails.Add("$label missing (unexpected): $path"); return }
  $s = Get-Sha256 $path
  if ($s -ne $exp) { [void]$fails.Add("$label mutated: $s") }
}

$g1root = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
Check-Frozen (Join-Path $g1root 'work\K2_006A01_greybox_g1.blend') 'c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3' 'G1 blend'
Check-Frozen (Join-Path $g1root 'EXIT_G1.json') 'cc7ec20af0d001b8f249311b5587e25ec63b73624e51454174b8d5df5ba78399' 'G1 EXIT'
Check-Frozen (Join-Path $g1root 'out\K2_006A01_g1_L7.mp4') '045c162b59936ea0d7e3dc4c4cc1b2c68d22147675232b0bca62fd68ac0df7c7' 'G1 mp4'

$g1proot = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
Check-Frozen (Join-Path $g1proot 'work\K2_006A01_greybox_g1_phys.blend') '3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23' 'G1_PHYS blend'
Check-Frozen (Join-Path $g1proot 'EXIT_G1_PHYS.json') 'db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c' 'G1_PHYS EXIT'
Check-Frozen (Join-Path $g1proot 'EXIT_G1_PHYS_G5.json') '58dc182cd86394d752f59f0e845a9a3d3cd40214b5067afde26e5c019688656c' 'G1_PHYS EXIT_G5'
Check-Frozen (Join-Path $g1proot 'out\K2_006A01_g1_phys_L7.mp4') '80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823' 'G1_PHYS film'
Check-Frozen (Join-Path $g1proot 'qa\camera_vs_ref.json') 'a487f6ebeaa0a58a5ad52d0a2c6f6db67d847c5c83c6189daf4109a4e084f2ca' 'G1_PHYS camera_vs_ref'

$g2root = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
Check-Frozen (Join-Path $g2root 'work\K2_006A01_greybox_g2.blend') 'cc1dc6758047debbaf0f1a4b5b0bf5784d3a7cadb140ea357e223518eb8e0991' 'G2 blend'
Check-Frozen (Join-Path $g2root 'EXIT_G2.json') '169591213c57f3169b11e9df77e3efd7a5ef3eeab4b265c0034cf3abf552c767' 'G2 EXIT'
Check-Frozen (Join-Path $g2root 'out\K2_006A01_g2_L10.mp4') '1b8ad5b70aad47d21e104c292d07461db89392d15869214ab0391c46a27323cb' 'G2 mp4'

# G2_PHYS: EXIT/film/work = official locks. Live validation.json is runner_final ea1ac261 (overwritten at 18:55); freeze that current value.
$g2proot = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys'
Check-Frozen (Join-Path $g2proot 'work\K2_006A01_greybox_g2_phys.blend') 'b0f288932903bc92e86982678b711ffafc108e2e4eb6f98e6b447f6c6fc66ece' 'G2_PHYS blend'
Check-Frozen (Join-Path $g2proot 'EXIT_G2_PHYS.json') 'dce5f537df70ad07aa657b315cb242d0b4731b76f81a36308fcecf0dc16e3d88' 'G2_PHYS EXIT'
Check-Frozen (Join-Path $g2proot 'out\K2_006A01_g2_phys_L10.mp4') '0c5b845c4734b3124ff7f6a1093a751d18b191153ad7127feb23922ebd682237' 'G2_PHYS film'
Check-Frozen (Join-Path $g2proot 'EXIT_G2_PHYS.validation.json') 'ea1ac261dc33df8942a322e083d5e663794f485dc449572a38f5965f861aed66' 'G2_PHYS validation live (runner_final)'

$g3root = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3'
Check-Frozen (Join-Path $g3root 'work\K2_006A01_greybox_g3.blend') 'f2b31dcec0883848ee4249d606869601a952d8ca76fddb0c64e51f1c23b02313' 'G3 blend'
Check-Frozen (Join-Path $g3root 'EXIT_G3.json') '1ec02b3b5a6f0b9afbd79dfc3839bc7423ba51878b609a51b1379bf001f344c0' 'G3 EXIT'
Check-Frozen (Join-Path $g3root 'out\K2_006A01_g3_L11.mp4') 'fbf5f9fdfa4264e39f94048e7efb1d2246937e208c8f028e46053ed61b947afd' 'G3 mp4'

$res = [ordered]@{ validated_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); session_start=$SessionStart; mother_assembled=$ma; mother_modules=$mm; checked=$checked; fails=$fails; verdict=$(if($fails.Count -eq 0){'PASS'}else{'FAIL'}) }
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
