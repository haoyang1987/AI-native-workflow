# EXIT machine gate validator for K2_007A01 greybox G1. Backs up EXIT before any overwrite.
# Gates: 16.0s±0.08 / 480 frames / 30fps / 720x900 / hits=0; mother unchanged; L2 tree unchanged.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'; $expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expL2='8bbe03d2dfd6ef33f0db4ccbb3893e9917e5d57b54116817cbc05a819e4df6f2'
$expL2exit='b026889f2bac39544f774d9908b33a67d98de4a944d16271d922d9ea194960c5'
$expL2status='cf00dc9d7c76d99aaab0382b4aba70602677057be6a57afd1a1212d54d33b186'
$Mo='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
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
    'out\K2_007A01_g1_S01-S04.mp4',
    'qa\K2_007A01_g1_collision_summary.json',
    'out\K2_007A01_g1_top_S01.png',
    'out\K2_007A01_g1_top_S02.png',
    'out\K2_007A01_g1_top_S03.png',
    'out\K2_007A01_g1_top_S04.png',
    'out\K2_007A01_g1_top_overview.png',
    'out\compare\K2_007A01_g1_S01_sidebyside.png',
    'out\compare\K2_007A01_g1_S02_sidebyside.png',
    'out\compare\K2_007A01_g1_S03_sidebyside.png',
    'out\compare\K2_007A01_g1_S04_sidebyside.png',
    'qa\greybox_review.json',
    'work\K2_007A01_greybox_g1.blend',
    'qa\l2_copy_sha_before.json',
    'qa\base_sha_before.json',
    'qa\base_sha_after.json',
    'STATUS.md'
  )
  foreach ($r in $req) { $full = Join-Path $Root $r; if (-not ($paths | Where-Object { $_ -ieq $full })) { [void]$fails.Add("required evidence not listed: $r") } }
  foreach ($bp in @('qa\base_sha_before.json','qa\base_sha_after.json')) { $f = Join-Path $Root $bp; if (Test-Path $f) { $txt = (Get-Content $f -Raw -Encoding UTF8).ToLower(); if ($txt -notmatch $expA) { [void]$fails.Add("$bp lacks mother assembled sha") } } }
  $l2rec = Join-Path $Root 'qa\l2_copy_sha_before.json'
  if (Test-Path $l2rec) { $txt = (Get-Content $l2rec -Raw -Encoding UTF8).ToLower(); if ($txt -notmatch $expL2) { [void]$fails.Add('l2_copy_sha_before lacks locked L2 sha') } }
  $col = Join-Path $Root 'qa\K2_007A01_g1_collision_summary.json'
  if (Test-Path $col) { try { $cj = Get-Content $col -Raw -Encoding UTF8 | ConvertFrom-Json; $hits = $null; if ($null -ne $cj.hits) { $hits = [int]$cj.hits } elseif ($null -ne $cj.hit_count) { $hits = [int]$cj.hit_count } elseif ($null -ne $cj.illegal_total) { $hits = [int]$cj.illegal_total }; if ($null -eq $hits) { [void]$fails.Add('collision summary missing hits') } elseif ($hits -ne 0) { [void]$fails.Add("collision hits=$hits") } } catch { [void]$fails.Add('collision summary unreadable') } }
  $mp4 = Join-Path $Root 'out\K2_007A01_g1_S01-S04.mp4'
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
        if ($nf -ne 480) { [void]$fails.Add("mp4 frames=$nf != 480") }
        if ([math]::Abs($dur - 16.0) -gt 0.08) { [void]$fails.Add("mp4 duration=$dur != 16.0s") }
        $rate = [string]$st.r_frame_rate
        if ($rate -ne '30/1' -and $rate -ne '30') {
          $avg = [string]$st.avg_frame_rate
          if ($avg -ne '30/1' -and $avg -ne '30') { [void]$fails.Add("mp4 fps=$rate avg=$avg != 30") }
        }
      } catch { [void]$fails.Add('ffprobe parse failed') }
    }
  }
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
