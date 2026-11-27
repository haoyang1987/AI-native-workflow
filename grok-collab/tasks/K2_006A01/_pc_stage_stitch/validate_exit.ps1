# EXIT machine gate validator for K2_006A01 STITCH. Backs up EXIT before any overwrite.
# Gates: 40.0s±0.08 / 1200 frames / 30fps / 800x1000 / no audio; source SHAs unchanged; mother unchanged.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'; $expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expG1='045c162b59936ea0d7e3dc4c4cc1b2c68d22147675232b0bca62fd68ac0df7c7'
$expG2='1b8ad5b70aad47d21e104c292d07461db89392d15869214ab0391c46a27323cb'
$expG3='fbf5f9fdfa4264e39f94048e7efb1d2246937e208c8f028e46053ed61b947afd'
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
      $isSrc = ($p -match 'K2_006A01_g[123]_L') -or ($p -match 'greybox_g[123].*mp4')
      if ($row.actual -ne ([string]$e.sha256).ToLower()) { [void]$fails.Add("sha mismatch $p") }
      elseif ((-not $row.fresh) -and (-not $isSrc)) { [void]$fails.Add("stale (older than session) $p") }
      else { $row.ok = $true }
    }
    [void]$checked.Add($row)
  }
  $req = @(
    'out\K2_006A01_full_0-40.mp4',
    'qa\ffprobe_full.json',
    'qa\stitch_seams.json',
    'ref\K2_006A01_g1_L7.mp4',
    'ref\K2_006A01_g2_L10.mp4',
    'ref\K2_006A01_g3_L11.mp4',
    'qa\base_sha_before.json',
    'qa\base_sha_after.json',
    'STATUS.md'
  )
  foreach ($r in $req) { $full = Join-Path $Root $r; if (-not ($paths | Where-Object { $_ -ieq $full })) { [void]$fails.Add("required evidence not listed: $r") } }
  foreach ($bp in @('qa\base_sha_before.json','qa\base_sha_after.json')) { $f = Join-Path $Root $bp; if (Test-Path $f) { $txt = (Get-Content $f -Raw -Encoding UTF8).ToLower(); if ($txt -notmatch $expA) { [void]$fails.Add("$bp lacks mother assembled sha") } } }
  foreach ($pair in @(@('ref\K2_006A01_g1_L7.mp4',$expG1), @('ref\K2_006A01_g2_L10.mp4',$expG2), @('ref\K2_006A01_g3_L11.mp4',$expG3))) {
    $f = Join-Path $Root $pair[0]
    if (Test-Path $f) { $s=Get-Sha256 $f; if ($s -ne $pair[1]) { [void]$fails.Add("source copy mutated $($pair[0]) $s") } } else { [void]$fails.Add("source copy missing $($pair[0])") }
  }
  # Original trees must stay untouched
  $origs = @(
    @('C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\out\K2_006A01_g1_L7.mp4',$expG1,'G1 mp4'),
    @('C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\out\K2_006A01_g2_L10.mp4',$expG2,'G2 mp4'),
    @('C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\out\K2_006A01_g3_L11.mp4',$expG3,'G3 mp4')
  )
  foreach ($o in $origs) {
    if (Test-Path $o[0]) { $s=Get-Sha256 $o[0]; if ($s -ne $o[1]) { [void]$fails.Add("$($o[2]) mutated: $s") } } else { [void]$fails.Add("$($o[2]) missing") }
  }
  $g1b='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\work\K2_006A01_greybox_g1.blend'
  $g2b='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\work\K2_006A01_greybox_g2.blend'
  $g3b='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\work\K2_006A01_greybox_g3.blend'
  if (Test-Path $g1b) { $s=Get-Sha256 $g1b; if ($s -ne 'c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3') { [void]$fails.Add("G1 blend mutated: $s") } }
  if (Test-Path $g2b) { $s=Get-Sha256 $g2b; if ($s -ne 'cc1dc6758047debbaf0f1a4b5b0bf5784d3a7cadb140ea357e223518eb8e0991') { [void]$fails.Add("G2 blend mutated: $s") } }
  if (Test-Path $g3b) { $s=Get-Sha256 $g3b; if ($s -ne 'f2b31dcec0883848ee4249d606869601a952d8ca76fddb0c64e51f1c23b02313') { [void]$fails.Add("G3 blend mutated: $s") } }

  $seams = Join-Path $Root 'qa\stitch_seams.json'
  if (Test-Path $seams) {
    try {
      $sj = Get-Content $seams -Raw -Encoding UTF8 | ConvertFrom-Json
      $ok9=$false; $ok24=$false
      foreach ($sm in @($sj.seams)) {
        $t = [double]$sm.t
        if ([math]::Abs($t - 9.0) -le 0.001) { $ok9=$true }
        if ([math]::Abs($t - 24.0) -le 0.001) { $ok24=$true }
      }
      if (-not $ok9) { [void]$fails.Add('stitch_seams missing 9.000s cut') }
      if (-not $ok24) { [void]$fails.Add('stitch_seams missing 24.000s cut') }
    } catch { [void]$fails.Add('stitch_seams unreadable') }
  }

  $mp4 = Join-Path $Root 'out\K2_006A01_full_0-40.mp4'
  if (Test-Path $mp4) {
    $ffprobe = $null
    foreach ($c in $ffprobeCandidates) { if ($c -eq 'ffprobe') { $cmd = Get-Command ffprobe -ErrorAction SilentlyContinue; if ($cmd) { $ffprobe = $cmd.Source; break } } elseif (Test-Path $c) { $ffprobe = $c; break } }
    if (-not $ffprobe) { [void]$fails.Add('ffprobe not found') }
    else {
      $raw = & $ffprobe -v error -select_streams v:0 -show_entries stream=width,height,nb_frames,r_frame_rate,avg_frame_rate,codec_name -show_entries format=duration -of json $mp4 2>&1 | Out-String
      try {
        $pj = $raw | ConvertFrom-Json
        $st = $pj.streams[0]
        $dur = [double]$pj.format.duration
        $w = [int]$st.width; $h = [int]$st.height
        $nf = 0; if ($st.nb_frames) { $nf = [int]$st.nb_frames }
        if ($w -ne 800 -or $h -ne 1000) { [void]$fails.Add("mp4 size ${w}x${h} != 800x1000") }
        if ($nf -ne 1200) { [void]$fails.Add("mp4 frames=$nf != 1200") }
        if ([math]::Abs($dur - 40.0) -gt 0.08) { [void]$fails.Add("mp4 duration=$dur != 40.0s") }
        $rate = [string]$st.r_frame_rate
        if ($rate -ne '30/1' -and $rate -ne '30') {
          $avg = [string]$st.avg_frame_rate
          if ($avg -ne '30/1' -and $avg -ne '30') { [void]$fails.Add("mp4 fps=$rate avg=$avg != 30") }
        }
      } catch { [void]$fails.Add('ffprobe parse failed') }
      $aout = & $ffprobe -v error -select_streams a -show_entries stream=codec_type -of csv=p=0 $mp4 2>&1 | Out-String
      if ($aout -and ($aout.Trim().Length -gt 0)) { [void]$fails.Add('mp4 has audio track') }
    }
  }
  $stfile = Join-Path $Root 'STATUS.md'
  if (Test-Path $stfile) { $s = [IO.File]::ReadAllText($stfile,[Text.Encoding]::UTF8); if ($s -notmatch '[\u4e00-\u9fff]') { [void]$fails.Add('STATUS has no Chinese (UTF-8 broken?)') }; if ($s -match '\?{3,}') { [void]$fails.Add('STATUS contains ??? (Chinese lost)') } }
}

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
