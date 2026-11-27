# EXIT machine gate validator for K2_006A01 greybox G1. Rewrites EXIT_G1.json to FAIL if any check fails.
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
    'out\K2_006A01_g1_L7.mp4',
    'qa\K2_006A01_g1_collision_summary.json',
    'out\K2_006A01_g1_top_S01.png',
    'out\K2_006A01_g1_top_S02.png',
    'out\K2_006A01_g1_top_S03.png',
    'out\K2_006A01_g1_top_overview.png',
    'out\compare\K2_006A01_g1_S01_sidebyside.png',
    'out\compare\K2_006A01_g1_S02_sidebyside.png',
    'out\compare\K2_006A01_g1_S03_sidebyside.png',
    'qa\greybox_review.json',
    'work\K2_006A01_greybox_g1.blend',
    'qa\base_sha_before.json',
    'qa\base_sha_after.json',
    'STATUS.md'
  )
  foreach ($r in $req) { $full = Join-Path $Root $r; if (-not ($paths | Where-Object { $_ -ieq $full })) { [void]$fails.Add("required evidence not listed: $r") } }
  foreach ($bp in @('qa\base_sha_before.json','qa\base_sha_after.json')) { $f = Join-Path $Root $bp; if (Test-Path $f) { $txt = (Get-Content $f -Raw -Encoding UTF8).ToLower(); if ($txt -notmatch $expA) { [void]$fails.Add("$bp lacks mother assembled sha") } } }
  $col = Join-Path $Root 'qa\K2_006A01_g1_collision_summary.json'
  if (Test-Path $col) { try { $cj = Get-Content $col -Raw -Encoding UTF8 | ConvertFrom-Json; $hits = $null; if ($null -ne $cj.hits) { $hits = [int]$cj.hits } elseif ($null -ne $cj.hit_count) { $hits = [int]$cj.hit_count } elseif ($null -ne $cj.illegal_total) { $hits = [int]$cj.illegal_total }; if ($null -eq $hits) { [void]$fails.Add('collision summary missing hits') } elseif ($hits -ne 0) { [void]$fails.Add("collision hits=$hits") } } catch { [void]$fails.Add('collision summary unreadable') } }
  $mp4 = Join-Path $Root 'out\K2_006A01_g1_L7.mp4'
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
$res = [ordered]@{ validated_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); session_start=$SessionStart; mother_assembled=$ma; mother_modules=$mm; checked=$checked; fails=$fails; verdict=$(if($fails.Count -eq 0){'PASS'}else{'FAIL'}) }
[IO.File]::WriteAllText((Join-Path $Root ("EXIT_{0}.validation.json" -f $Phase)), ($res | ConvertTo-Json -Depth 5), (New-Object Text.UTF8Encoding $false))
if ($fails.Count -gt 0) {
  if ($j) { $j.result = 'FAIL'; $j | Add-Member -NotePropertyName runner_fail_reasons -NotePropertyValue @($fails) -Force; $out = $j }
  else { $out = [ordered]@{ result='FAIL'; stage=$Phase; runner_fail_reasons=@($fails) } }
  [IO.File]::WriteAllText($ex, ($out | ConvertTo-Json -Depth 6), (New-Object Text.UTF8Encoding $false))
  Write-Output ("VALIDATION FAIL: " + ($fails -join ' | '))
} else { Write-Output 'VALIDATION PASS' }
