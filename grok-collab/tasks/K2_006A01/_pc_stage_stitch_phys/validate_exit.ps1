# EXIT machine gate validator for K2_006A01 STITCH_PHYS (0-40s concat). Backs up EXIT (timestamp) before any overwrite.
# Gates (BRIEF §4): evidence exists and SHA matches; mtime later than session start
# (source films are exempt from freshness and must keep locked SHA);
# mother SHA == locks; G1/G2/G3 PHYS trees have no writes after session start and frozen SHAs hold;
# mp4 40.0s+/-0.08 / 1200 frames / 30fps / 800x1000 / H.264 High / no audio;
# seams record 9.000s and 24.000s and three source SHAs. Any miss -> FAIL.
# This stage does not require G5 or seam_contact.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expG1film='80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'
$expG2film='0c5b845c4734b3124ff7f6a1093a751d18b191153ad7127feb23922ebd682237'
$expG3film='043a94f720d0a47fc7e5aa2752b910b60495c38da5d1c213a18822aa4579b39a'
$expExitG1='db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c'
$expExitG1G5='58dc182cd86394d752f59f0e845a9a3d3cd40214b5067afde26e5c019688656c'
$expExitG2='dce5f537df70ad07aa657b315cb242d0b4731b76f81a36308fcecf0dc16e3d88'
$expExitG3='b7ccb1af4b3d85d4ac97cb283abf301263a342ec4ec00f05fe0c989a876e0fe4'
$expExitG3G5='a9462731a52a3e9335d0c80dd1b358b1f15a250bb699459198a6072a29342d9f'
$expG1blend='3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'
$expG2blend='b0f288932903bc92e86982678b711ffafc108e2e4eb6f98e6b447f6c6fc66ece'
$expG3blend='6287ef7918a1236900429972d95a8a5d3269974f8ee53ac253ad84512b92cb3c'
$forbidSession = @(
  'unknown','pending',
  '01a1cd90-ea40-7052-940b-faa91d4be9e1',
  '01a1d427-6b87-7762-8011-300dd92734bc',
  '01a1d495-2825-7cf1-bef7-dd49dc2db98a',
  '01a1d4f8-7005-7180-9965-20a2f116f3bb',
  '01a1d0ab-be05-71d3-bc79-b0525fc38f0d'
)
$Mo='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$G1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
$G2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys'
$G3='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys'
$ffprobeCandidates = @(
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe',
  'ffprobe'
)
$ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
$start = [DateTimeOffset]::Parse($SessionStart).LocalDateTime
$fails = New-Object System.Collections.ArrayList; $checked = New-Object System.Collections.ArrayList
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
function Is-SourceFilm([string]$p, [string]$sha){
  $pl = $p.ToLower()
  if ($sha -eq $expG1film -or $sha -eq $expG2film -or $sha -eq $expG3film) { return $true }
  if ($pl -match 'k2_006a01_g1_phys_l7\.mp4$') { return $true }
  if ($pl -match 'k2_006a01_g2_phys_l10\.mp4$') { return $true }
  if ($pl -match 'k2_006a01_g3_phys_l11\.mp4$') { return $true }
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
        if ($row.actual -ne $expG1film -and $row.actual -ne $expG2film -and $row.actual -ne $expG3film) { [void]$fails.Add("source film sha unexpected $p $($row.actual)") }
        else { $row.ok = $true; $sourceShas.Add($row.actual) }
      }
      elseif (-not $row.fresh) { [void]$fails.Add("stale (older than session) $p") }
      else { $row.ok = $true }
    }
    [void]$checked.Add($row)
  }
  $req = @(
    'out\K2_006A01_full_0-40.mp4',
    'qa\ffprobe_full.json',
    'qa\stitch_seams.json',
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
  if ($uniqSrc -notcontains $expG1film) { [void]$fails.Add('EXIT evidence missing unchanged G1 source film sha 80e3d7ee...') }
  if ($uniqSrc -notcontains $expG2film) { [void]$fails.Add('EXIT evidence missing unchanged G2 source film sha 0c5b845c...') }
  if ($uniqSrc -notcontains $expG3film) { [void]$fails.Add('EXIT evidence missing unchanged G3 source film sha 043a94f7...') }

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
      if ($stxt -notmatch $expG1film) { [void]$fails.Add('stitch_seams.json lacks G1 source sha') }
      if ($stxt -notmatch $expG2film) { [void]$fails.Add('stitch_seams.json lacks G2 source sha') }
      if ($stxt -notmatch $expG3film) { [void]$fails.Add('stitch_seams.json lacks G3 source sha') }
      if ($stxt -notmatch '(^|[^\d])9\.0+') { [void]$fails.Add('stitch_seams.json lacks 9.000s cut timestamp') }
      if ($stxt -notmatch '(^|[^\d])24\.0+') { [void]$fails.Add('stitch_seams.json lacks 24.000s cut timestamp') }
    } catch { [void]$fails.Add("stitch_seams.json unreadable: $_") }
  }

  $mp4 = Join-Path $Root 'out\K2_006A01_full_0-40.mp4'
  if (Test-Path $mp4) {
    $ffprobe = $null
    foreach ($c in $ffprobeCandidates) { if ($c -eq 'ffprobe') { $cmd = Get-Command ffprobe -ErrorAction SilentlyContinue; if ($cmd) { $ffprobe = $cmd.Source; break } } elseif (Test-Path $c) { $ffprobe = $c; break } }
    if (-not $ffprobe) { [void]$fails.Add('ffprobe not found') }
    else {
      $raw = & $ffprobe -v error -select_streams v:0 -show_entries stream=width,height,nb_frames,r_frame_rate,avg_frame_rate,codec_name,profile -show_entries format=duration,nb_streams -of json $mp4 2>&1 | Out-String
      $araw = & $ffprobe -v error -select_streams a -show_entries stream=codec_type -of json $mp4 2>&1 | Out-String
      try {
        $pj = $raw | ConvertFrom-Json
        $st = $pj.streams[0]
        $dur = [double]$pj.format.duration
        $w = [int]$st.width; $h = [int]$st.height
        $nf = 0; if ($st.nb_frames) { $nf = [int]$st.nb_frames }
        if ($nf -eq 0) {
          $craw = & $ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of default=nk=1:nw=1 $mp4 2>&1 | Out-String
          $craw = $craw.Trim()
          if ($craw -match '^\d+$') { $nf = [int]$craw }
        }
        if ($w -ne 800 -or $h -ne 1000) { [void]$fails.Add("mp4 size ${w}x${h} != 800x1000") }
        if ($nf -ne 1200) { [void]$fails.Add("mp4 frames=$nf != 1200") }
        if ([math]::Abs($dur - 40.0) -gt 0.08) { [void]$fails.Add("mp4 duration=$dur != 40.0s") }
        $rate = [string]$st.r_frame_rate
        if ($rate -ne '30/1' -and $rate -ne '30') {
          $avg = [string]$st.avg_frame_rate
          if ($avg -ne '30/1' -and $avg -ne '30') { [void]$fails.Add("mp4 fps=$rate avg=$avg != 30") }
        }
        $codec = [string]$st.codec_name
        if ($codec -and ($codec -ne 'h264')) { [void]$fails.Add("mp4 codec=$codec != h264") }
        $prof = [string]$st.profile
        if ($prof -and ($prof -notmatch '(?i)^High')) { [void]$fails.Add("mp4 profile=$prof != High") }
      } catch { [void]$fails.Add('ffprobe parse failed') }
      try {
        $aj = $araw | ConvertFrom-Json
        if ($aj.streams -and @($aj.streams).Count -gt 0) { [void]$fails.Add('mp4 has an audio track (must be none)') }
      } catch { }
    }
  }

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
Find-NewWrites $G1 'G1_PHYS'
Find-NewWrites $G2 'G2_PHYS'
Find-NewWrites $G3 'G3_PHYS'

$g1b = Join-Path $G1 'work\K2_006A01_greybox_g1_phys.blend'
$g1f = Join-Path $G1 'out\K2_006A01_g1_phys_L7.mp4'
$g1e = Join-Path $G1 'EXIT_G1_PHYS.json'
$g1e5 = Join-Path $G1 'EXIT_G1_PHYS_G5.json'
$g2b = Join-Path $G2 'work\K2_006A01_greybox_g2_phys.blend'
$g2f = Join-Path $G2 'out\K2_006A01_g2_phys_L10.mp4'
$g2e = Join-Path $G2 'EXIT_G2_PHYS.json'
$g3b = Join-Path $G3 'work\K2_006A01_greybox_g3_phys.blend'
$g3f = Join-Path $G3 'out\K2_006A01_g3_phys_L11.mp4'
$g3e = Join-Path $G3 'EXIT_G3_PHYS.json'
$g3e5 = Join-Path $G3 'EXIT_G3_PHYS_G5.json'
$wg1 = Join-Path $Root 'ref\K2_006A01_g1_phys_L7.mp4'
$wg2 = Join-Path $Root 'ref\K2_006A01_g2_phys_L10.mp4'
$wg3 = Join-Path $Root 'ref\K2_006A01_g3_phys_L11.mp4'
if (Test-Path $g1b) { $s=Get-Sha256 $g1b; if ($s -ne $expG1blend) { [void]$fails.Add("G1 work blend mutated: $s") } } else { [void]$fails.Add('G1 work blend missing') }
if (Test-Path $g1f) { $s=Get-Sha256 $g1f; if ($s -ne $expG1film) { [void]$fails.Add("G1 film mutated: $s") } } else { [void]$fails.Add('G1 film missing') }
if (Test-Path $g1e) { $s=Get-Sha256 $g1e; if ($s -ne $expExitG1) { [void]$fails.Add("G1 EXIT mutated: $s") } } else { [void]$fails.Add('G1 EXIT missing') }
if (Test-Path $g1e5) { $s=Get-Sha256 $g1e5; if ($s -ne $expExitG1G5) { [void]$fails.Add("G1 EXIT_G5 mutated: $s") } } else { [void]$fails.Add('G1 EXIT_G5 missing') }
if (Test-Path $g2b) { $s=Get-Sha256 $g2b; if ($s -ne $expG2blend) { [void]$fails.Add("G2 work blend mutated: $s") } } else { [void]$fails.Add('G2 work blend missing') }
if (Test-Path $g2f) { $s=Get-Sha256 $g2f; if ($s -ne $expG2film) { [void]$fails.Add("G2 film mutated: $s") } } else { [void]$fails.Add('G2 film missing') }
if (Test-Path $g2e) { $s=Get-Sha256 $g2e; if ($s -ne $expExitG2) { [void]$fails.Add("G2 EXIT mutated: $s") } } else { [void]$fails.Add('G2 EXIT missing') }
if (Test-Path $g3b) { $s=Get-Sha256 $g3b; if ($s -ne $expG3blend) { [void]$fails.Add("G3 work blend mutated: $s") } } else { [void]$fails.Add('G3 work blend missing') }
if (Test-Path $g3f) { $s=Get-Sha256 $g3f; if ($s -ne $expG3film) { [void]$fails.Add("G3 film mutated: $s") } } else { [void]$fails.Add('G3 film missing') }
if (Test-Path $g3e) { $s=Get-Sha256 $g3e; if ($s -ne $expExitG3) { [void]$fails.Add("G3 EXIT mutated: $s") } } else { [void]$fails.Add('G3 EXIT missing') }
if (Test-Path $g3e5) { $s=Get-Sha256 $g3e5; if ($s -ne $expExitG3G5) { [void]$fails.Add("G3 EXIT_G5 mutated: $s") } } else { [void]$fails.Add('G3 EXIT_G5 missing') }
if (Test-Path $wg1) { $s=Get-Sha256 $wg1; if ($s -ne $expG1film) { [void]$fails.Add("W ref G1 film mutated: $s") } } else { [void]$fails.Add('W ref G1 film missing') }
if (Test-Path $wg2) { $s=Get-Sha256 $wg2; if ($s -ne $expG2film) { [void]$fails.Add("W ref G2 film mutated: $s") } } else { [void]$fails.Add('W ref G2 film missing') }
if (Test-Path $wg3) { $s=Get-Sha256 $wg3; if ($s -ne $expG3film) { [void]$fails.Add("W ref G3 film mutated: $s") } } else { [void]$fails.Add('W ref G3 film missing') }

$res = [ordered]@{ validated_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); session_start=$SessionStart; mother_assembled=$ma; mother_modules=$mm; g1_film=$(if(Test-Path $g1f){Get-Sha256 $g1f}else{'MISSING'}); g2_film=$(if(Test-Path $g2f){Get-Sha256 $g2f}else{'MISSING'}); g3_film=$(if(Test-Path $g3f){Get-Sha256 $g3f}else{'MISSING'}); checked=$checked; fails=$fails; verdict=$(if($fails.Count -eq 0){'PASS'}else{'FAIL'}) }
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
