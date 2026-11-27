# EXIT machine gate validator for K2_006A01 greybox G3_PHYS_G5.
# Rewrites EXIT_G3_PHYS_G5.json to FAIL if any check fails. NEVER touches
# EXIT_G3_PHYS.json or EXIT_G3_PHYS.validation.json (original official FAIL).
# 28 required evidence items. Frozen 22 items: SHA must match locks, stale mtime OK.
# Fresh 6 items (g5_playback, g5_start, g5_end, STATUS, base_sha_before, base_sha_after):
# must exist, SHA match EXIT listing, mtime later than session start.
# g5: performed=true, muted, wall>=16.0, real end.png, no -autoexit,
# script_sha256_before/after match locks. Any miss -> FAIL.
# Note: runner finally re-runs this validator and may overwrite EXIT_G3_PHYS_G5.validation.json; that is expected.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expFilm='043a94f720d0a47fc7e5aa2752b910b60495c38da5d1c213a18822aa4579b39a'
$expBlend='6287ef7918a1236900429972d95a8a5d3269974f8ee53ac253ad84512b92cb3c'
$expOrigExit='b7ccb1af4b3d85d4ac97cb283abf301263a342ec4ec00f05fe0c989a876e0fe4'
$expOrigVal='f33f7085a07f308dc1bfac4222ea69c995c2e7c8e3a609c7351f9cd12340370e'
$expScriptBefore='16d52274fa11865673369bc8943995461edbdedec02f20f57476c390ffd052c3'
$expScriptAfter='11a1773f7b05982c9b6d35b106a781914898ac984c7b312de32e37de6e9b92fb'
$Mo='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$ffprobeCandidates = @(
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe',
  'ffprobe'
)
$forbidSessions = @('unknown','01a1d495-2825-7cf1-bef7-dd49dc2db98a','01a1d427-6b87-7762-8011-300dd92734bc','01a1cd90-ea40-7052-940b-faa91d4be9e1')
if ($Phase -ne 'G3_PHYS_G5') { Write-Output "unexpected phase $Phase"; exit 2 }
$ex = Join-Path $Root 'EXIT_G3_PHYS_G5.json'
$origEx = Join-Path $Root 'EXIT_G3_PHYS.json'
$origVal = Join-Path $Root 'EXIT_G3_PHYS.validation.json'
if ($ex -eq $origEx) { throw 'refusing to validate original EXIT_G3_PHYS.json' }
$start = [DateTimeOffset]::Parse($SessionStart).LocalDateTime
$fails = New-Object System.Collections.ArrayList; $checked = New-Object System.Collections.ArrayList
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
function Assert-SafeTarget([string]$p){
  $leaf = [IO.Path]::GetFileName($p)
  if ($leaf -eq 'EXIT_G3_PHYS.json' -or $leaf -eq 'EXIT_G3_PHYS.validation.json') { throw "refusing to write original $leaf" }
}

$ma = Get-Sha256 "$Mo\K2_SCN01_assembled_v3e_r9.blend"; $mm = Get-Sha256 "$Mo\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA) { [void]$fails.Add("mother assembled changed: $ma") }
if ($mm -ne $expM) { [void]$fails.Add("mother modules changed: $mm") }

$frozenItems = @(
  @{check='mp4'; path='out\K2_006A01_g3_phys_L11.mp4'; sha='043a94f720d0a47fc7e5aa2752b910b60495c38da5d1c213a18822aa4579b39a'},
  @{check='collision'; path='qa\K2_006A01_g3_phys_collision_summary.json'; sha='9d78fef9b8109b78cbe4495317c6ee297c53b98d3490579ebcd11befa7940f8f'},
  @{check='collision_csv'; path='qa\K2_006A01_g3_phys_collision_frames.csv'; sha='ebe3c3ede6644ef5c52427315095621cd59670e24718180e73593e2df77dd8b0'},
  @{check='top_S07'; path='out\K2_006A01_g3_phys_top_S07.png'; sha='13bb1312707dc13d2ab50785a650c0a8b1bb1bee70af9083bc9f8fdaa88de4aa'},
  @{check='top_S08'; path='out\K2_006A01_g3_phys_top_S08.png'; sha='7b4edd22f0e6160479088b10af05b5b4bf8edad931b0b0a9b31a13371e2e4b1d'},
  @{check='top_S09'; path='out\K2_006A01_g3_phys_top_S09.png'; sha='3fa3a6d77dcb8e335170ff5be084997da96101805700f9f8375972dc2e82eda4'},
  @{check='top_overview'; path='out\K2_006A01_g3_phys_top_overview.png'; sha='cc454f623847b1d2b2d0773d57a33348a24aca7b1171213500d5b5f68cb92a97'},
  @{check='compare_S07'; path='out\compare\K2_006A01_g3_phys_S07_sidebyside.png'; sha='e05111fb4a599833a045fcb4651554a734d5e487be13c0a6e9f1ba7f77ba39be'},
  @{check='compare_S08'; path='out\compare\K2_006A01_g3_phys_S08_sidebyside.png'; sha='e2500c1edd48aa77053939277b27e8d04ac401238b54dc15ab75fb4099cce4ca'},
  @{check='compare_S09'; path='out\compare\K2_006A01_g3_phys_S09_sidebyside.png'; sha='f1232e0fce4e29ae9e9c379f0d51bf26b7961b410e0350c3a29dc4c39b6e6ed8'},
  @{check='greybox_review'; path='qa\greybox_review.json'; sha='a2a1f9d31cd026b3720d0eea852866bd37676ed26798bbe0b1ddfdfd4f966d54'},
  @{check='camera_vs_ref'; path='qa\camera_vs_ref.json'; sha='ffbd7047ba6ad22ed9b452d5f5f3598dc40ba7726c5214d9ddcc75e26592e1b9'},
  @{check='physics_events'; path='qa\physics_events.json'; sha='74e9d7b7e5b23cfca49f5efd58380f82c9cac76646bb5707e092f533471411dc'},
  @{check='physics_bake_summary'; path='qa\physics_bake_summary.json'; sha='c35e87cbed0a2edd814709a76557e549f0e478658c9dcd843b6ba05e5c8776e9'},
  @{check='physics_replay_check'; path='qa\physics_replay_check.json'; sha='d52222419c5f4b7d476884845b38bc1073d43db203088689052c5daffed267ff'},
  @{check='frame_consistency'; path='qa\frame_consistency.json'; sha='2113d53ebf6c1cd6902e7ae9ef4e4766eca1e88e4191b35315ff5cffdb2ee2f2'},
  @{check='camera_visual_review'; path='qa\camera_visual_review.json'; sha='0280eea292391433909671964823db86252c5b2bc265eb462da631eef6145354'},
  @{check='input_locks'; path='qa\input_locks.json'; sha='d04355e3b9533c7ee0a9dfc7f5c7dd5de77894dd1e213917f0903edf4311df81'},
  @{check='c18_asset_search'; path='qa\c18_asset_search.json'; sha='dc7ad2ebea6b5caf3eec1cd99a978d7c9519ecead55a9f6cf6ef69675b8d6858'},
  @{check='work_blend'; path='work\K2_006A01_greybox_g3_phys.blend'; sha='6287ef7918a1236900429972d95a8a5d3269974f8ee53ac253ad84512b92cb3c'},
  @{check='keyframe_contact'; path='qa\keyframe_contact.png'; sha='ac82ccd524570cc04ee709de9eee72008af453dd449dd3d5a894474faf8b7dff'},
  @{check='small_screen'; path='qa\small_screen_contact.png'; sha='a422fcb63b5721db5c6f2e98003918eae8d1d5c18a70ed257ae5d87439632795'}
)
$freshItems = @(
  @{check='g5_playback'; path='qa\g5_playback.json'},
  @{check='g5_start'; path='qa\g5_playback\start.png'},
  @{check='g5_end'; path='qa\g5_playback\end.png'},
  @{check='STATUS'; path='STATUS.md'},
  @{check='base_sha_before'; path='qa\base_sha_before.json'},
  @{check='base_sha_after'; path='qa\base_sha_after.json'}
)
$freshNames = @('g5_playback','g5_start','g5_end','STATUS','base_sha_before','base_sha_after')
$frozenByCheck = @{}
foreach ($it in $frozenItems) { $frozenByCheck[$it.check] = $it }
$req = @()
foreach ($it in $frozenItems) { $req += $it }
foreach ($it in $freshItems) { $req += $it }
if ($req.Count -ne 28) { [void]$fails.Add("internal: required evidence count=$($req.Count) != 28") }

function Test-RealPng([string]$p,[string]$label){
  if (-not (Test-Path -LiteralPath $p)) { [void]$fails.Add("$label missing $p"); return $false }
  $fi = Get-Item -LiteralPath $p
  if ($fi.Length -lt 10240) { [void]$fails.Add("$label too small bytes=$($fi.Length)") }
  $b = [IO.File]::ReadAllBytes($p)
  if ($b.Length -lt 8 -or $b[0] -ne 0x89 -or $b[1] -ne 0x50 -or $b[2] -ne 0x4E -or $b[3] -ne 0x47) {
    [void]$fails.Add("$label is not a real PNG")
    return $false
  }
  return $true
}

$j = $null
if (-not (Test-Path $ex)) { [void]$fails.Add('EXIT file missing') } else { try { $j = Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json } catch { [void]$fails.Add('EXIT not valid JSON') } }
if ($j) {
  if ($j.result -ne 'PASS') { [void]$fails.Add("codex result=$($j.result)") }
  if ($HasAsk) { [void]$fails.Add('open ASK in this session') }
  if (-not $j.stage -or ([string]$j.stage -ne 'G3_PHYS_G5')) { [void]$fails.Add("EXIT stage=$($j.stage) != G3_PHYS_G5") }
  if (-not $j.session) { [void]$fails.Add('EXIT session missing') }
  elseif ($forbidSessions -contains ([string]$j.session).ToLower() -or $forbidSessions -contains [string]$j.session) { [void]$fails.Add("forbidden session $($j.session)") }
  $paths = @(); $checks = @()
  foreach ($e in @($j.evidence)) {
    $p = [string]$e.path; $paths += $p; $checks += [string]$e.check
    $row = [ordered]@{ check=$e.check; path=$p; claimed=$e.sha256; actual=$null; fresh=$null; ok=$false }
    $ck = [string]$e.check
    $isFresh = $freshNames -contains $ck
    if (-not (Test-Path -LiteralPath $p)) { [void]$fails.Add("missing $p") }
    else {
      $row.actual = Get-Sha256 $p
      $row.fresh = ((Get-Item -LiteralPath $p).LastWriteTime -gt $start)
      $claimed = ([string]$e.sha256).ToLower()
      if (-not $claimed) { [void]$fails.Add("evidence $($e.check) missing sha256") }
      elseif ($row.actual -ne $claimed) { [void]$fails.Add("sha mismatch $p") }
      elseif ($isFresh -and -not $row.fresh) { [void]$fails.Add("stale (older than session) $p") }
      else { $row.ok = $true }
      if ($frozenByCheck.ContainsKey($ck)) {
        $lock = $frozenByCheck[$ck].sha.ToLower()
        if ($row.actual -and $row.actual -ne $lock) { [void]$fails.Add("frozen $($ck) mutated: listed_or_actual=$($row.actual) lock=$lock") }
      }
    }
    [void]$checked.Add($row)
  }
  foreach ($r in $req) {
    $full = Join-Path $Root $r.path
    if (-not (Test-Path -LiteralPath $full)) { [void]$fails.Add("required file missing: $($r.path)") }
    if (-not ($paths | Where-Object { $_ -ieq $full })) { [void]$fails.Add("required evidence not listed: $($r.path)") }
    if (-not ($checks | Where-Object { $_ -eq $r.check })) { [void]$fails.Add("required evidence check missing: $($r.check)") }
  }
  foreach ($it in $frozenItems) {
    $full = Join-Path $Root $it.path
    if (Test-Path -LiteralPath $full) {
      $got = Get-Sha256 $full
      if ($got -ne $it.sha.ToLower()) { [void]$fails.Add("frozen file $($it.check) sha=$got != lock=$($it.sha)") }
      else { [void]$checked.Add("frozen $($it.check) $got") }
    }
  }
  foreach ($bp in @('qa\base_sha_before.json','qa\base_sha_after.json')) {
    $f = Join-Path $Root $bp
    if (Test-Path $f) {
      $txt = (Get-Content $f -Raw -Encoding UTF8).ToLower()
      if ($txt -notmatch $expA) { [void]$fails.Add("$bp lacks mother assembled sha") }
      if ($txt -notmatch $expM) { [void]$fails.Add("$bp lacks mother modules sha") }
      if ($txt -notmatch $expFilm) { [void]$fails.Add("$bp lacks frozen film sha") }
      if ($txt -notmatch $expBlend) { [void]$fails.Add("$bp lacks frozen blend sha") }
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
      if ($cv.shots) {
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
      $argvBlob = ''
      if ($pj2.argv) { $argvBlob = (@($pj2.argv) -join ' ') }
      $blob = ((([string]$player) + ' ' + ([string]$cmd) + ' ' + $argvBlob).ToLower())
      if (-not $player -and -not $cmd) { [void]$fails.Add('g5_playback missing player name/command') }
      elseif ($blob -notmatch 'ffplay') { [void]$fails.Add('g5_playback player is not ffplay') }
      if ($blob -match '-autoexit') { [void]$fails.Add('g5 command still contains -autoexit') }
      if ($blob -notmatch '-an' -or $blob -notmatch '-volume\s+0' -or $blob -notmatch '-sync\s+video' -or $blob -notmatch '-noframedrop') {
        [void]$fails.Add('g5 command missing required mute/sync flags')
      }
      $muted = $false
      foreach ($n in @('muted','silent','mute')) {
        if ($sp.PSObject.Properties.Name -contains $n -and ($sp.$n -eq $true -or [string]$sp.$n -eq 'true')) { $muted = $true }
        if ($pj2.PSObject.Properties.Name -contains $n -and ($pj2.$n -eq $true -or [string]$pj2.$n -eq 'true')) { $muted = $true }
      }
      if (-not $muted) { [void]$fails.Add('g5_playback muted/silent not true') }
      $sb = $null; $sa = $null
      if ($pj2.PSObject.Properties.Name -contains 'script_sha256_before') { $sb = ([string]$pj2.script_sha256_before).ToLower() }
      if ($pj2.PSObject.Properties.Name -contains 'script_sha256_after') { $sa = ([string]$pj2.script_sha256_after).ToLower() }
      if ($sb -ne $expScriptBefore) { [void]$fails.Add("g5_playback script_sha256_before=$sb != $expScriptBefore") }
      if ($sa -ne $expScriptAfter) { [void]$fails.Add("g5_playback script_sha256_after=$sa != $expScriptAfter") }
      $scriptNow = Get-Sha256 (Join-Path $Root 'ref\run_live_playback.py')
      if ($scriptNow -ne $expScriptAfter) { [void]$fails.Add("live script sha=$scriptNow != after lock $expScriptAfter") }
      $ss = $null; $es = $null
      foreach ($n in @('start_screenshot','screenshot_start','start_image')) {
        $v = $null
        if ($sp.PSObject.Properties.Name -contains $n) { $v = $sp.$n }
        elseif ($pj2.PSObject.Properties.Name -contains $n) { $v = $pj2.$n }
        if ($v -is [string] -and $v) { $ss = [string]$v; break }
        elseif ($v -and $v.path) { $ss = [string]$v.path; break }
      }
      foreach ($n in @('end_screenshot','screenshot_end','end_image')) {
        $v = $null
        if ($sp.PSObject.Properties.Name -contains $n) { $v = $sp.$n }
        elseif ($pj2.PSObject.Properties.Name -contains $n) { $v = $pj2.$n }
        if ($v -is [string] -and $v) { $es = [string]$v; break }
        elseif ($v -and $v.path) { $es = [string]$v.path; break }
      }
      if ($pj2.start_capture -and $pj2.start_capture.path -and -not $ss) { $ss = [string]$pj2.start_capture.path }
      if ($pj2.end_capture -and $pj2.end_capture.path -and -not $es) { $es = [string]$pj2.end_capture.path }
      if (-not $ss -or -not $es) { [void]$fails.Add('g5_playback needs start and end screenshots') }
      else {
        if (-not [IO.Path]::IsPathRooted($ss)) { $ss = Join-Path $Root $ss }
        if (-not [IO.Path]::IsPathRooted($es)) { $es = Join-Path $Root $es }
        if ((Test-Path -LiteralPath $ss) -and ((Get-Item -LiteralPath $ss).LastWriteTime -le $start)) { [void]$fails.Add("stale screenshot $ss") }
        if ((Test-Path -LiteralPath $es) -and ((Get-Item -LiteralPath $es).LastWriteTime -le $start)) { [void]$fails.Add("stale screenshot $es") }
        [void](Test-RealPng $ss 'g5_start')
        [void](Test-RealPng $es 'g5_end')
        if ((Test-Path -LiteralPath $ss) -and (Test-Path -LiteralPath $es)) {
          $hs = Get-Sha256 $ss; $he = Get-Sha256 $es
          if ($hs -eq $he) { [void]$fails.Add('start and end screenshots have the same SHA (not a real end capture)') }
          [void]$checked.Add("start_shot $hs")
          [void]$checked.Add("end_shot $he")
        }
      }
      if (-not $performed) { [void]$fails.Add('g5 silent_playback.performed is not true') }
      if ($wall -lt 16.0) { [void]$fails.Add("wall_clock_sec=$wall < 16.0") }
      [void]$checked.Add("g5 performed=$performed muted=$muted wall=$wall")
    } catch { [void]$fails.Add("g5_playback unreadable: $_") }
  } else { [void]$fails.Add('qa\g5_playback.json missing') }

  $stfile = Join-Path $Root 'STATUS.md'
  if (Test-Path $stfile) {
    $s = [IO.File]::ReadAllText($stfile,[Text.Encoding]::UTF8)
    if ($s -notmatch '[\u4e00-\u9fff]') { [void]$fails.Add('STATUS has no Chinese (UTF-8 broken?)') }
    if ($s -match '\?{3,}') { [void]$fails.Add('STATUS contains ??? (Chinese lost)') }
  } else { [void]$fails.Add('STATUS.md missing') }
}

function Check-Frozen([string]$path, [string]$exp, [string]$label) {
  if (-not (Test-Path $path)) { [void]$fails.Add("$label missing (unexpected): $path"); return }
  $s = Get-Sha256 $path
  if ($s -ne $exp) { [void]$fails.Add("$label mutated: $s") }
  else { [void]$checked.Add("$label $s") }
}

# This tree: original official FAIL EXIT/validation and frozen film/blend must be untouched
Check-Frozen $origEx $expOrigExit 'orig_EXIT_G3_PHYS'
Check-Frozen $origVal $expOrigVal 'orig_validation_G3_PHYS'
Check-Frozen (Join-Path $Root 'out\K2_006A01_g3_phys_L11.mp4') $expFilm 'this_tree_film'
Check-Frozen (Join-Path $Root 'work\K2_006A01_greybox_g3_phys.blend') $expBlend 'this_tree_blend'
Check-Frozen (Join-Path $Root 'ref\run_live_playback.py') $expScriptAfter 'playback_script_after'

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

$g2proot = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys'
Check-Frozen (Join-Path $g2proot 'work\K2_006A01_greybox_g2_phys.blend') 'b0f288932903bc92e86982678b711ffafc108e2e4eb6f98e6b447f6c6fc66ece' 'G2_PHYS blend'
Check-Frozen (Join-Path $g2proot 'EXIT_G2_PHYS.json') 'dce5f537df70ad07aa657b315cb242d0b4731b76f81a36308fcecf0dc16e3d88' 'G2_PHYS EXIT'
Check-Frozen (Join-Path $g2proot 'out\K2_006A01_g2_phys_L10.mp4') '0c5b845c4734b3124ff7f6a1093a751d18b191153ad7127feb23922ebd682237' 'G2_PHYS film'
Check-Frozen (Join-Path $g2proot 'EXIT_G2_PHYS.validation.json') 'ea1ac261dc33df8942a322e083d5e663794f485dc449572a38f5965f861aed66' 'G2_PHYS validation live (runner_final)'

$g3root = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3'
Check-Frozen (Join-Path $g3root 'work\K2_006A01_greybox_g3.blend') 'f2b31dcec0883848ee4249d606869601a952d8ca76fddb0c64e51f1c23b02313' 'G3 blend'
Check-Frozen (Join-Path $g3root 'EXIT_G3.json') '1ec02b3b5a6f0b9afbd79dfc3839bc7423ba51878b609a51b1379bf001f344c0' 'G3 EXIT'
Check-Frozen (Join-Path $g3root 'out\K2_006A01_g3_L11.mp4') 'fbf5f9fdfa4264e39f94048e7efb1d2246937e208c8f028e46053ed61b947afd' 'G3 mp4'

$valPath = Join-Path $Root 'EXIT_G3_PHYS_G5.validation.json'
Assert-SafeTarget $valPath
Assert-SafeTarget $ex
$res = [ordered]@{ validated_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); session_start=$SessionStart; mother_assembled=$ma; mother_modules=$mm; film=$expFilm; blend=$expBlend; orig_exit=$expOrigExit; script_before=$expScriptBefore; script_after=$expScriptAfter; checked=$checked; fails=$fails; verdict=$(if($fails.Count -eq 0){'PASS'}else{'FAIL'}) }
[IO.File]::WriteAllText($valPath, ($res | ConvertTo-Json -Depth 6), (New-Object Text.UTF8Encoding $false))
if ($fails.Count -gt 0) {
  if (Test-Path $ex) {
    Assert-SafeTarget $ex
    $bak = $ex + '.bak_' + (Get-Date -Format 'yyyyMMdd_HHmmss')
    Assert-SafeTarget $bak
    Copy-Item -LiteralPath $ex -Destination $bak -Force
    Write-Output ("BACKED_UP_EXIT $bak")
  }
  if ($j) { $j.result = 'FAIL'; $j | Add-Member -NotePropertyName runner_fail_reasons -NotePropertyValue @($fails) -Force; $out = $j }
  else { $out = [ordered]@{ result='FAIL'; stage=$Phase; runner_fail_reasons=@($fails) } }
  Assert-SafeTarget $ex
  [IO.File]::WriteAllText($ex, ($out | ConvertTo-Json -Depth 8), (New-Object Text.UTF8Encoding $false))
  Write-Output ("VALIDATION FAIL: " + ($fails -join ' | '))
} else { Write-Output 'VALIDATION PASS' }
