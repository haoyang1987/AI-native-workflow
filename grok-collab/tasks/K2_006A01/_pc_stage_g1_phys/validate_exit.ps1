# EXIT machine gate validator for K2_006A01 greybox G1_PHYS. Rewrites EXIT_G1_PHYS.json to FAIL if any check fails.
# Backs up EXIT before any overwrite. Does not relax 800x1000 / 270 frames / 9.0s / 30fps / hits=0 / no straight-down ORTHO.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'; $expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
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
  if ($j.stage -and ([string]$j.stage -ne 'G1_PHYS')) { [void]$fails.Add("EXIT stage=$($j.stage) != G1_PHYS") }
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
    'out\K2_006A01_g1_phys_L7.mp4',
    'qa\K2_006A01_g1_phys_collision_summary.json',
    'out\K2_006A01_g1_phys_top_S01.png',
    'out\K2_006A01_g1_phys_top_S02.png',
    'out\K2_006A01_g1_phys_top_S03.png',
    'out\K2_006A01_g1_phys_top_overview.png',
    'out\compare\K2_006A01_g1_phys_S01_sidebyside.png',
    'out\compare\K2_006A01_g1_phys_S02_sidebyside.png',
    'out\compare\K2_006A01_g1_phys_S03_sidebyside.png',
    'qa\greybox_review.json',
    'qa\camera_vs_ref.json',
    'work\K2_006A01_greybox_g1_phys.blend',
    'qa\base_sha_before.json',
    'qa\base_sha_after.json',
    'STATUS.md'
  )
  foreach ($r in $req) { $full = Join-Path $Root $r; if (-not ($paths | Where-Object { $_ -ieq $full })) { [void]$fails.Add("required evidence not listed: $r") } }
  foreach ($bp in @('qa\base_sha_before.json','qa\base_sha_after.json')) { $f = Join-Path $Root $bp; if (Test-Path $f) { $txt = (Get-Content $f -Raw -Encoding UTF8).ToLower(); if ($txt -notmatch $expA) { [void]$fails.Add("$bp lacks mother assembled sha") } } }
  $col = Join-Path $Root 'qa\K2_006A01_g1_phys_collision_summary.json'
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
  $mp4 = Join-Path $Root 'out\K2_006A01_g1_phys_L7.mp4'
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
        if ($w -ne 800 -or $h -ne 1000) { [void]$fails.Add("mp4 size ${w}x${h} != 800x1000") }
        if ($nf -ne 270) { [void]$fails.Add("mp4 frames=$nf != 270") }
        if ([math]::Abs($dur - 9.0) -gt 0.08) { [void]$fails.Add("mp4 duration=$dur != 9.0s") }
        $rate = [string]$st.r_frame_rate
        if ($rate -ne '30/1' -and $rate -ne '30') {
          $avg = [string]$st.avg_frame_rate
          if ($avg -ne '30/1' -and $avg -ne '30') { [void]$fails.Add("mp4 fps=$rate avg=$avg != 30") }
        }
      } catch { [void]$fails.Add('ffprobe parse failed') }
    }
  }
  $st = Join-Path $Root 'STATUS.md'
  if (Test-Path $st) { $s = [IO.File]::ReadAllText($st,[Text.Encoding]::UTF8); if ($s -notmatch '[\u4e00-\u9fff]') { [void]$fails.Add('STATUS has no Chinese (UTF-8 broken?)') }; if ($s -match '\?{3,}') { [void]$fails.Add('STATUS contains ??? (Chinese lost)') } }
}

# Old G1, G2, G3 trees must stay untouched
$g1root = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
$expG1blend='c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3'
$expG1exit='cc7ec20af0d001b8f249311b5587e25ec63b73624e51454174b8d5df5ba78399'
$expG1mp4='045c162b59936ea0d7e3dc4c4cc1b2c68d22147675232b0bca62fd68ac0df7c7'
$g1b = Join-Path $g1root 'work\K2_006A01_greybox_g1.blend'
$g1e = Join-Path $g1root 'EXIT_G1.json'
$g1m = Join-Path $g1root 'out\K2_006A01_g1_L7.mp4'
if (Test-Path $g1b) { $s=Get-Sha256 $g1b; if ($s -ne $expG1blend) { [void]$fails.Add("G1 blend mutated: $s") } } else { [void]$fails.Add('G1 blend missing (unexpected)') }
if (Test-Path $g1e) { $s=Get-Sha256 $g1e; if ($s -ne $expG1exit) { [void]$fails.Add("G1 EXIT mutated: $s") } }
if (Test-Path $g1m) { $s=Get-Sha256 $g1m; if ($s -ne $expG1mp4) { [void]$fails.Add("G1 mp4 mutated: $s") } }

$g2root = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
$expG2blend='cc1dc6758047debbaf0f1a4b5b0bf5784d3a7cadb140ea357e223518eb8e0991'
$expG2exit='169591213c57f3169b11e9df77e3efd7a5ef3eeab4b265c0034cf3abf552c767'
$expG2mp4='1b8ad5b70aad47d21e104c292d07461db89392d15869214ab0391c46a27323cb'
$g2b = Join-Path $g2root 'work\K2_006A01_greybox_g2.blend'
$g2e = Join-Path $g2root 'EXIT_G2.json'
$g2m = Join-Path $g2root 'out\K2_006A01_g2_L10.mp4'
if (Test-Path $g2b) { $s=Get-Sha256 $g2b; if ($s -ne $expG2blend) { [void]$fails.Add("G2 blend mutated: $s") } } else { [void]$fails.Add('G2 blend missing (unexpected)') }
if (Test-Path $g2e) { $s=Get-Sha256 $g2e; if ($s -ne $expG2exit) { [void]$fails.Add("G2 EXIT mutated: $s") } }
if (Test-Path $g2m) { $s=Get-Sha256 $g2m; if ($s -ne $expG2mp4) { [void]$fails.Add("G2 mp4 mutated: $s") } }

$g3root = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3'
$expG3blend='f2b31dcec0883848ee4249d606869601a952d8ca76fddb0c64e51f1c23b02313'
$expG3exit='1ec02b3b5a6f0b9afbd79dfc3839bc7423ba51878b609a51b1379bf001f344c0'
$expG3mp4='fbf5f9fdfa4264e39f94048e7efb1d2246937e208c8f028e46053ed61b947afd'
$g3b = Join-Path $g3root 'work\K2_006A01_greybox_g3.blend'
$g3e = Join-Path $g3root 'EXIT_G3.json'
$g3m = Join-Path $g3root 'out\K2_006A01_g3_L11.mp4'
if (Test-Path $g3b) { $s=Get-Sha256 $g3b; if ($s -ne $expG3blend) { [void]$fails.Add("G3 blend mutated: $s") } } else { [void]$fails.Add('G3 blend missing (unexpected)') }
if (Test-Path $g3e) { $s=Get-Sha256 $g3e; if ($s -ne $expG3exit) { [void]$fails.Add("G3 EXIT mutated: $s") } }
if (Test-Path $g3m) { $s=Get-Sha256 $g3m; if ($s -ne $expG3mp4) { [void]$fails.Add("G3 mp4 mutated: $s") } }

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
