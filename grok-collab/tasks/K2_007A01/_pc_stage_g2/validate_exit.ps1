# EXIT machine gate validator for K2_007A01 greybox G2. Backs up EXIT before any overwrite.
# Gates: 10.0s+/-0.08 / 300 frames / 30fps / 720x900 / hits=0; horde not narrow queue;
# mother / L2 / G1 tree unchanged; G5 ffplay wall_clock >= 10.0s for PASS.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expL2='8bbe03d2dfd6ef33f0db4ccbb3893e9917e5d57b54116817cbc05a819e4df6f2'
$expL2exit='b026889f2bac39544f774d9908b33a67d98de4a944d16271d922d9ea194960c5'
$expL2status='cf00dc9d7c76d99aaab0382b4aba70602677057be6a57afd1a1212d54d33b186'
$expG1='9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92'
$expFilm='182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b'
$expG1r2='757ff0cc3f11cb6b88f6896dbdbf03254f1750f606ad199c7e4a2c49ea86a403'
$forbidSession = @('unknown','01a1cd63-aa7c-7803-829b-23ebe248bf1a','01a1cdb0-ed28-7ce3-a1af-302a55bfdf1d')
$Mo='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$G1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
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
  if ($j.stage -and ([string]$j.stage -ne 'G2') -and ($Phase -eq 'G2')) { [void]$fails.Add("stage=$($j.stage) != G2") }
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
  $req = @(
    'out\K2_007A01_g2_S05-S06.mp4',
    'qa\K2_007A01_g2_collision_summary.json',
    'out\K2_007A01_g2_top_S05.png',
    'out\K2_007A01_g2_top_S06.png',
    'out\K2_007A01_g2_top_overview.png',
    'out\K2_007A01_g2_horde_top.png',
    'out\compare\K2_007A01_g2_S05_sidebyside.png',
    'out\compare\K2_007A01_g2_S06_sidebyside.png',
    'qa\horde_formation.json',
    'qa\camera_vs_g1_end.json',
    'qa\greybox_review.json',
    'qa\g5_playback.json',
    'work\K2_007A01_greybox_g2.blend',
    'qa\g1_copy_sha_before.json',
    'qa\base_sha_before.json',
    'qa\base_sha_after.json',
    'STATUS.md'
  )
  foreach ($r in $req) { $full = Join-Path $Root $r; if (-not ($paths | Where-Object { $_ -ieq $full })) { [void]$fails.Add("required evidence not listed: $r") } }
  foreach ($bp in @('qa\base_sha_before.json','qa\base_sha_after.json')) {
    $f = Join-Path $Root $bp
    if (Test-Path $f) {
      $txt = (Get-Content $f -Raw -Encoding UTF8).ToLower()
      if ($txt -notmatch $expA) { [void]$fails.Add("$bp lacks mother assembled sha") }
    }
  }
  $g1rec = Join-Path $Root 'qa\g1_copy_sha_before.json'
  if (Test-Path $g1rec) { $txt = (Get-Content $g1rec -Raw -Encoding UTF8).ToLower(); if ($txt -notmatch $expG1) { [void]$fails.Add('g1_copy_sha_before lacks locked G1 blend sha') } }
  $col = Join-Path $Root 'qa\K2_007A01_g2_collision_summary.json'
  if (Test-Path $col) { try { $cj = Get-Content $col -Raw -Encoding UTF8 | ConvertFrom-Json; $hits = $null; if ($null -ne $cj.hits) { $hits = [int]$cj.hits } elseif ($null -ne $cj.hit_count) { $hits = [int]$cj.hit_count } elseif ($null -ne $cj.illegal_total) { $hits = [int]$cj.illegal_total }; if ($null -eq $hits) { [void]$fails.Add('collision summary missing hits') } elseif ($hits -ne 0) { [void]$fails.Add("collision hits=$hits") } } catch { [void]$fails.Add('collision summary unreadable') } }
  $hf = Join-Path $Root 'qa\horde_formation.json'
  if (Test-Path $hf) {
    try {
      $hj = Get-Content $hf -Raw -Encoding UTF8 | ConvertFrom-Json
      $narrow = $null
      if ($hj.PSObject.Properties.Name -contains 'is_narrow_queue') { $narrow = $hj.is_narrow_queue }
      if ($null -eq $narrow) { [void]$fails.Add('horde_formation missing is_narrow_queue') }
      elseif ($narrow -eq $true -or [string]$narrow -eq 'true') { [void]$fails.Add('horde_formation.is_narrow_queue=true') }
    } catch { [void]$fails.Add('horde_formation unreadable') }
  } else { [void]$fails.Add('qa\horde_formation.json missing') }
  $cv = Join-Path $Root 'qa\camera_vs_g1_end.json'
  if (Test-Path $cv) {
    try {
      $cj2 = Get-Content $cv -Raw -Encoding UTF8 | ConvertFrom-Json
      $ortho = $null
      foreach ($n in @('is_straight_down_ortho','straight_down_ortho','is_ortho')) {
        if ($cj2.PSObject.Properties.Name -contains $n) { $ortho = $cj2.$n; break }
        if ($cj2.film -and $cj2.film.PSObject.Properties.Name -contains $n) { $ortho = $cj2.film.$n; break }
      }
      if ($ortho -eq $true -or [string]$ortho -eq 'true') { [void]$fails.Add('camera_vs_g1_end marks straight-down ORTHO') }
    } catch { [void]$fails.Add('camera_vs_g1_end unreadable') }
  }
  $mp4 = Join-Path $Root 'out\K2_007A01_g2_S05-S06.mp4'
  if (Test-Path $mp4) {
    $ffprobe = $null
    foreach ($c in $ffprobeCandidates) { if ($c -eq 'ffprobe') { $cmd = Get-Command ffprobe -ErrorAction SilentlyContinue; if ($cmd) { $ffprobe = $cmd.Source; break } } elseif (Test-Path $c) { $ffprobe = $c; break } }
    if (-not $ffprobe) { [void]$fails.Add('ffprobe not found') }
    else {
      $raw = & $ffprobe -v error -select_streams v:0 -show_entries stream=width,height,nb_frames,r_frame_rate,avg_frame_rate -show_entries format=duration -of json $mp4 2>&1 | Out-String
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
      } catch { [void]$fails.Add('ffprobe parse failed') }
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
      $shots = @($shots | Select-Object -Unique)
      if ($shots.Count -lt 2) { [void]$fails.Add('g5_playback needs start and end screenshots') }
      foreach ($s in $shots) {
        $fp = $s
        if (-not [IO.Path]::IsPathRooted($fp)) { $fp = Join-Path $Root $fp }
        if (-not (Test-Path -LiteralPath $fp)) { [void]$fails.Add("missing screenshot $fp") }
        elseif ((Get-Item -LiteralPath $fp).LastWriteTime -le $start) { [void]$fails.Add("stale screenshot $fp") }
        elseif (-not ($paths | Where-Object { $_ -ieq $fp })) { [void]$fails.Add("screenshot not listed in EXIT evidence: $fp") }
      }
      if ($performed -and $wall -lt 10.0) { [void]$fails.Add("wall_clock_sec=$wall < 10.0") }
      if ($j.result -eq 'PASS') {
        if (-not $performed) { [void]$fails.Add('PASS requires silent_playback.performed=true') }
        if ($wall -lt 10.0) { [void]$fails.Add('PASS requires wall-clock playback >= 10.0s') }
      }
    } catch { [void]$fails.Add("g5_playback unreadable: $_") }
  } else { [void]$fails.Add('qa\g5_playback.json missing') }
  $stfile = Join-Path $Root 'STATUS.md'
  if (Test-Path $stfile) { $s = [IO.File]::ReadAllText($stfile,[Text.Encoding]::UTF8); if ($s -notmatch '[\u4e00-\u9fff]') { [void]$fails.Add('STATUS has no Chinese (UTF-8 broken?)') }; if ($s -match '\?{3,}') { [void]$fails.Add('STATUS contains ??? (Chinese lost)') } }
}

# L2 tree must stay untouched
$l2b = Join-Path $L2 'work\K2_007A01_layout_l2_copy.blend'
$l2e = Join-Path $L2 'EXIT_L2.json'
$l2s = Join-Path $L2 'STATUS.md'
if (Test-Path $l2b) { $s=Get-Sha256 $l2b; if ($s -ne $expL2) { [void]$fails.Add("L2 blend mutated: $s") } } else { [void]$fails.Add('L2 blend missing') }
if (Test-Path $l2e) { $s=Get-Sha256 $l2e; if ($s -ne $expL2exit) { [void]$fails.Add("L2 EXIT mutated: $s") } } else { [void]$fails.Add('L2 EXIT missing') }
if (Test-Path $l2s) { $s=Get-Sha256 $l2s; if ($s -ne $expL2status) { [void]$fails.Add("L2 STATUS mutated: $s") } }

# G1 tree must stay untouched (do not rerender 0-16s)
$g1b = Join-Path $G1 'work\K2_007A01_greybox_g1.blend'
$g1f = Join-Path $G1 'out\K2_007A01_g1_S01-S04.mp4'
$g1e = Join-Path $G1 'EXIT_G1_r2.json'
if (Test-Path $g1b) { $s=Get-Sha256 $g1b; if ($s -ne $expG1) { [void]$fails.Add("G1 blend mutated: $s") } } else { [void]$fails.Add('G1 blend missing') }
if (Test-Path $g1f) { $s=Get-Sha256 $g1f; if ($s -ne $expFilm) { [void]$fails.Add("G1 film mutated: $s") } } else { [void]$fails.Add('G1 film missing') }
if (Test-Path $g1e) { $s=Get-Sha256 $g1e; if ($s -ne $expG1r2) { [void]$fails.Add("G1 EXIT_r2 mutated: $s") } }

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
