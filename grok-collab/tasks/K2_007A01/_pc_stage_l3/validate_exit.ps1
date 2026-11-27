# EXIT machine gate validator for K2_007A01 layout L3. Backs up EXIT (timestamp) before any overwrite.
# Gates: stage==L3; evidence exists and SHA matches; new product mtime later than session start;
# mother SHA == locks; G1/G2/L2 trees have no writes after session start; G1/G2 films and G2 work copy SHA unchanged;
# S01-S06 cam/top/sidebyside + overview present; cam stills 720x900 via PNG header;
# collision_stills hits=0; camera_plan not ORTHO; required qa files + STATUS in evidence.
# Chinese STATUS check and EXIT backup logic inherited from G2 validator.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expG2='51c235352017ca3fba1b5a20accc2367dcbfe223273cc3498e1dbef723a27a6d'
$expG2film='e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15'
$expG1film='182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b'
$expG1='9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92'
$forbidSession = @(
  'unknown','pending',
  '01a1cd63-aa7c-7803-829b-23ebe248bf1a',
  '01a1cdb0-ed28-7ce3-a1af-302a55bfdf1d',
  '01a1cdf2-68ae-7600-b96c-0c2a97c53a80'
)
$Mo='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$G1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
$ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
$start = [DateTimeOffset]::Parse($SessionStart).LocalDateTime
$fails = New-Object System.Collections.ArrayList; $checked = New-Object System.Collections.ArrayList
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
function Get-PngSize($f){
  $fs = $null
  try {
    $fs = [IO.File]::OpenRead($f)
    $buf = New-Object byte[] 24
    $n = $fs.Read($buf, 0, 24)
    if ($n -lt 24) { return $null }
    $sig = [byte[]](137,80,78,71,13,10,26,10)
    for ($i=0; $i -lt 8; $i++) { if ($buf[$i] -ne $sig[$i]) { return $null } }
    $type = [Text.Encoding]::ASCII.GetString($buf, 12, 4)
    if ($type -ne 'IHDR') { return $null }
    $w = ([int]$buf[16] -shl 24) -bor ([int]$buf[17] -shl 16) -bor ([int]$buf[18] -shl 8) -bor [int]$buf[19]
    $h = ([int]$buf[20] -shl 24) -bor ([int]$buf[21] -shl 16) -bor ([int]$buf[22] -shl 8) -bor [int]$buf[23]
    return @{ Width=$w; Height=$h }
  } catch { return $null } finally { if ($fs) { $fs.Close() } }
}
function Test-HasOrtho($obj){
  if ($null -eq $obj) { return $false }
  if ($obj -is [string]) { return $false }
  if ($obj -is [System.Management.Automation.PSCustomObject] -or $obj -is [System.Management.Automation.PSObject]) {
    foreach ($p in $obj.PSObject.Properties) {
      $n = [string]$p.Name
      $v = $p.Value
      if ($n -match '(?i)ortho') {
        if ($v -eq $true -or [string]$v -eq 'true') { return $true }
        if ([string]$v -match '(?i)^(ORTHO|ORTHOGRAPHIC)$') { return $true }
      }
      if ($n -match '(?i)^(type|camera_type|projection|mode|camera_mode)$') {
        if ([string]$v -match '(?i)ORTHO') { return $true }
      }
      if (Test-HasOrtho $v) { return $true }
    }
  } elseif ($obj -is [System.Collections.IEnumerable] -and $obj -isnot [string]) {
    foreach ($i in @($obj)) { if (Test-HasOrtho $i) { return $true } }
  }
  return $false
}

$ma = Get-Sha256 "$Mo\K2_SCN01_assembled_v3e_r9.blend"; $mm = Get-Sha256 "$Mo\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA) { [void]$fails.Add("mother assembled changed: $ma") }
if ($mm -ne $expM) { [void]$fails.Add("mother modules changed: $mm") }

$j = $null
if (-not (Test-Path $ex)) { [void]$fails.Add('EXIT file missing') } else { try { $j = Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json } catch { [void]$fails.Add('EXIT not valid JSON') } }
if ($j) {
  if ([string]$j.stage -ne 'L3') { [void]$fails.Add("stage=$($j.stage) != L3") }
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
  1..6 | ForEach-Object {
    $n = '{0:D2}' -f $_
    [void]$req.Add("out\S$n`_cam.png")
    [void]$req.Add("out\S$n`_top.png")
    [void]$req.Add("out\compare\S$n`_sidebyside.png")
  }
  foreach ($r in @(
    'out\K2_007A01_l3_overview.png',
    'qa\collision_stills.json',
    'qa\ref_timeline.json',
    'qa\ref_contact_0-26.png',
    'qa\camera_plan.json',
    'qa\corridor_edits.json',
    'qa\horde_plan.json',
    'qa\squad_timeline.json',
    'qa\base_sha_before.json',
    'qa\base_sha_after.json',
    'qa\src_copy_sha_before.json',
    'STATUS.md'
  )) { [void]$req.Add($r) }
  foreach ($r in $req) {
    $full = Join-Path $Root $r
    if (-not (Test-Path $full)) { [void]$fails.Add("required file missing: $r") }
    if (-not ($paths | Where-Object { $_ -ieq $full })) { [void]$fails.Add("required evidence not listed: $r") }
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
    if ($txt -notmatch $expG2) { [void]$fails.Add('src_copy_sha_before lacks locked G2 work sha') }
  }
  1..6 | ForEach-Object {
    $n = '{0:D2}' -f $_
    $cam = Join-Path $Root ("out\S$n`_cam.png")
    if (Test-Path $cam) {
      $sz = Get-PngSize $cam
      if ($null -eq $sz) { [void]$fails.Add("S$n cam not a valid PNG or IHDR unreadable") }
      elseif ($sz.Width -ne 720 -or $sz.Height -ne 900) { [void]$fails.Add("S$n cam size $($sz.Width)x$($sz.Height) != 720x900") }
    }
  }
  $col = Join-Path $Root 'qa\collision_stills.json'
  if (Test-Path $col) {
    try {
      $cj = Get-Content $col -Raw -Encoding UTF8 | ConvertFrom-Json
      $hits = $null
      if ($null -ne $cj.hits) { $hits = [int]$cj.hits }
      elseif ($null -ne $cj.hit_count) { $hits = [int]$cj.hit_count }
      elseif ($null -ne $cj.illegal_total) { $hits = [int]$cj.illegal_total }
      if ($null -eq $hits) { [void]$fails.Add('collision_stills missing hits') }
      elseif ($hits -ne 0) { [void]$fails.Add("collision hits=$hits") }
    } catch { [void]$fails.Add('collision_stills unreadable') }
  }
  $cp = Join-Path $Root 'qa\camera_plan.json'
  if (Test-Path $cp) {
    try {
      $pj = Get-Content $cp -Raw -Encoding UTF8 | ConvertFrom-Json
      if (Test-HasOrtho $pj) { [void]$fails.Add('camera_plan marks ORTHO (perspective required)') }
    } catch { [void]$fails.Add('camera_plan unreadable') }
  }
  $stfile = Join-Path $Root 'STATUS.md'
  if (Test-Path $stfile) {
    $s = [IO.File]::ReadAllText($stfile,[Text.Encoding]::UTF8)
    if ($s -notmatch '[\u4e00-\u9fff]') { [void]$fails.Add('STATUS has no Chinese (UTF-8 broken?)') }
    if ($s -match '\?{3,}') { [void]$fails.Add('STATUS contains ??? (Chinese lost)') }
  }
}

# G1 / G2 / L2 trees must have no new writes after session start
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

# Frozen films and G2 work copy
$g2b = Join-Path $G2 'work\K2_007A01_greybox_g2.blend'
$g2f = Join-Path $G2 'out\K2_007A01_g2_S05-S06.mp4'
$g1f = Join-Path $G1 'out\K2_007A01_g1_S01-S04.mp4'
if (Test-Path $g2b) { $s=Get-Sha256 $g2b; if ($s -ne $expG2) { [void]$fails.Add("G2 work blend mutated: $s") } } else { [void]$fails.Add('G2 work blend missing') }
if (Test-Path $g2f) { $s=Get-Sha256 $g2f; if ($s -ne $expG2film) { [void]$fails.Add("G2 film mutated: $s") } } else { [void]$fails.Add('G2 film missing') }
if (Test-Path $g1f) { $s=Get-Sha256 $g1f; if ($s -ne $expG1film) { [void]$fails.Add("G1 film mutated: $s") } } else { [void]$fails.Add('G1 film missing') }
$g1b = Join-Path $G1 'work\K2_007A01_greybox_g1.blend'
if (Test-Path $g1b) { $s=Get-Sha256 $g1b; if ($s -ne $expG1) { [void]$fails.Add("G1 work blend mutated: $s") } }

$res = [ordered]@{ validated_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); session_start=$SessionStart; mother_assembled=$ma; mother_modules=$mm; g2_work=$(if(Test-Path $g2b){Get-Sha256 $g2b}else{'MISSING'}); g2_film=$(if(Test-Path $g2f){Get-Sha256 $g2f}else{'MISSING'}); g1_film=$(if(Test-Path $g1f){Get-Sha256 $g1f}else{'MISSING'}); checked=$checked; fails=$fails; verdict=$(if($fails.Count -eq 0){'PASS'}else{'FAIL'}) }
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
