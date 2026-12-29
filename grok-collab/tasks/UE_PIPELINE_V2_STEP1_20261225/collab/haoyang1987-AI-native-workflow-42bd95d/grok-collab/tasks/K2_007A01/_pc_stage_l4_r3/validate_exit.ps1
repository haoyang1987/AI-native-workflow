# EXIT machine gate validator for K2_007A01 layout L4. Backs up EXIT (timestamp) before any overwrite.
# Gates: stage==L4; evidence exists and SHA matches; new product mtime later than session start;
# mother SHA == locks; L2/L3/RG1/RG2/greybox_full/stitch trees have no writes after session start;
# frozen RG2 work/film, EXIT_RG2, L3 camera_plan/squad/EXIT, 0-26 full film SHA unchanged;
# S07-S10 cam/top/sidebyside + overview present; cam stills 720x900 via PNG header;
# collision_stills hits=0; camera_plan not ORTHO; 26s start camera matches BRIEF lock (delta 0);
# required qa files + STATUS in evidence.
param([string]$Root,[string]$Phase,[string]$SessionStart,[switch]$HasAsk)
$ErrorActionPreference = 'Continue'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expRG2='f5b286bb8123a8df76e6d87086dd4c8118ac78fa3f32813e4962e6b2e4750174'
$expR2Work='1027834c53a5ba7c5d2ae64a6d74bf83c9d2ceedb84f0bb31b034f63cca0fcb1'
$expTimeline='640d45486b15fa1424502d2d17f8015f17816c885f7336b9bb7770be6872df1f'
$expContact='b2ad55e17be7c9c0d2a319512ce8fcdfc897a3ff6ee52811ef140bb95f0ede18'
$expCam='1423b2bef3edadac12df51d34e0e20524afa41b697ab1ada7b08c11dc8411681'
$expSquad='82e98117b09c688b96e5d831f591a56383e327ad1a5cb48f681962420a1a7282'
$expExitL3='9f827a0ce1c39d9e3dc18661307100fe6a6dc56e06898bdf3f291d799f742d84'
$expRG2film='0ee243796a9e2d4dd8bfdec131b2e64534f02be861a643aa1718b44d3d852c61'
$expExitRG2='b61b25b7c559cd4bd35d52f93904b808f111e792b07dee6c1f491173bb6f75ef'
$expFull='2a1c82f0b319922c5ab62d8c0ac9abb04fae84901a1ab2cfb5561d486d05c169'
$lockLoc = @(13.609999656677246, 29.399999618530273, 8.979999542236328)
$lockRot = @(0.7853982448577881, 3.893860878179112e-08, 1.5707964897155762)
$lockLens = 31.799999237060547
$forbidSession = @(
  'unknown','pending',
  '01a1ce77-2661-7480-9d75-71c1dcf90092',
  '01a1d0ab-be05-71d3-bc79-b0525fc38f0d',
  '01a1ee19-a9f5-7932-8bf6-2243aa6d1514',
  '01a1eed3-dd64-7fd2-8993-9d16f4dee059'
)
$Mo='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$L3='C:\Users\Administrator\k2_replica\K2_007A01_layout_l3'
$RG1='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1'
$RG2='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2'
$ST='C:\Users\Administrator\k2_replica\K2_007A01_stitch'
$GF='C:\Users\Administrator\k2_replica\K2_007A01_greybox_full'
$L4R1='C:\Users\Administrator\k2_replica\K2_007A01_layout_l4'
$L4R2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r2'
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
function Almost-Eq([double]$a,[double]$b){ return [Math]::Abs($a-$b) -le 1e-9 }

$ma = Get-Sha256 "$Mo\K2_SCN01_assembled_v3e_r9.blend"; $mm = Get-Sha256 "$Mo\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA) { [void]$fails.Add("mother assembled changed: $ma") }
if ($mm -ne $expM) { [void]$fails.Add("mother modules changed: $mm") }

$j = $null
if (-not (Test-Path $ex)) { [void]$fails.Add('EXIT file missing') } else { try { $j = Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json } catch { [void]$fails.Add('EXIT not valid JSON') } }
if ($j) {
  if ([string]$j.stage -ne 'L4') { [void]$fails.Add("stage=$($j.stage) != L4") }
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
  7..10 | ForEach-Object {
    $n = '{0:D2}' -f $_
    [void]$req.Add("out\S$n`_cam.png")
    [void]$req.Add("out\S$n`_top.png")
    [void]$req.Add("out\compare\S$n`_sidebyside.png")
  }
  foreach ($r in @(
    'out\K2_007A01_l4_overview.png',
    'qa\collision_stills.json',
    'qa\ref_timeline_26-end.json',
    'qa\ref_contact_26-end.png',
    'qa\camera_plan.json',
    'qa\corridor_edits.json',
    'qa\squad_timeline_26-end.json',
    'qa\boss_cta_plan.json',
    'qa\base_sha_before.json',
    'qa\base_sha_after.json',
    'qa\src_copy_sha_before.json',
    'STATUS.md'
  )) { [void]$req.Add($r) }
  foreach ($r in $req) {
    $fullp = Join-Path $Root $r
    if (-not (Test-Path $fullp)) { [void]$fails.Add("required file missing: $r") }
    if (-not ($paths | Where-Object { $_ -ieq $fullp })) { [void]$fails.Add("required evidence not listed: $r") }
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
    if ($txt -notmatch $expRG2) { [void]$fails.Add('src_copy_sha_before lacks locked RG2 work sha') }
    if ($txt -notmatch $expR2Work) { [void]$fails.Add('src_copy_sha_before lacks locked r2 layout work sha') }
  }
  7..10 | ForEach-Object {
    $n = '{0:D2}' -f $_
    $camf = Join-Path $Root ("out\S$n`_cam.png")
    if (Test-Path $camf) {
      $sz = Get-PngSize $camf
      if ($null -eq $sz) { [void]$fails.Add("S$n cam not a valid PNG or IHDR unreadable") }
      elseif ($sz.Width -ne 720 -or $sz.Height -ne 900) { [void]$fails.Add("S$n cam size $($sz.Width)x$($sz.Height) != 720x900") }
    }
  }

  $tlf = Join-Path $Root 'qa\ref_timeline_26-end.json'
  if (Test-Path $tlf) {
    $s=Get-Sha256 $tlf
    if ($s -ne $expTimeline) { [void]$fails.Add("ref_timeline_26-end.json sha $s != lock $expTimeline") }
  }
  $ctf = Join-Path $Root 'qa\ref_contact_26-end.png'
  if (Test-Path $ctf) {
    $s=Get-Sha256 $ctf
    if ($s -ne $expContact) { [void]$fails.Add("ref_contact_26-end.png sha $s != lock $expContact") }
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
      $startCam = $null
      if ($pj.shots) {
        foreach ($sh in @($pj.shots)) {
          if ($sh.start -and $null -ne $sh.start.time_s -and [double]$sh.start.time_s -eq 26) { $startCam = $sh.start; break }
        }
        if (-not $startCam) {
          foreach ($sh in @($pj.shots)) {
            if ([string]$sh.shot -eq 'S07' -and $sh.start) { $startCam = $sh.start; break }
          }
        }
      }
      if (-not $startCam) { [void]$fails.Add('camera_plan missing 26s / S07 start camera') }
      else {
        $ok = $true
        if (-not (Almost-Eq ([double]$startCam.location[0]) $lockLoc[0])) { $ok = $false }
        if (-not (Almost-Eq ([double]$startCam.location[1]) $lockLoc[1])) { $ok = $false }
        if (-not (Almost-Eq ([double]$startCam.location[2]) $lockLoc[2])) { $ok = $false }
        if (-not (Almost-Eq ([double]$startCam.rotation_euler_rad[0]) $lockRot[0])) { $ok = $false }
        if (-not (Almost-Eq ([double]$startCam.rotation_euler_rad[1]) $lockRot[1])) { $ok = $false }
        if (-not (Almost-Eq ([double]$startCam.rotation_euler_rad[2]) $lockRot[2])) { $ok = $false }
        if (-not (Almost-Eq ([double]$startCam.lens_mm) $lockLens)) { $ok = $false }
        if (-not $ok) { [void]$fails.Add('26s start camera delta != 0 versus BRIEF lock') }
      }
    } catch { [void]$fails.Add('camera_plan unreadable or 26s lock check failed') }
  }
  $stfile = Join-Path $Root 'STATUS.md'
  if (Test-Path $stfile) {
    $s = [IO.File]::ReadAllText($stfile,[Text.Encoding]::UTF8)
    if ($s -notmatch '[\u4e00-\u9fff]') { [void]$fails.Add('STATUS has no Chinese (UTF-8 broken?)') }
    if ($s -match '\?{3,}') { [void]$fails.Add('STATUS contains ??? (Chinese lost)') }
  }
}

function Find-NewWrites([string]$tree, [string]$label){
  if (-not (Test-Path $tree)) { return }
  $hits = @()
  Get-ChildItem -LiteralPath $tree -Recurse -File -Force -ErrorAction SilentlyContinue | ForEach-Object {
    if ($_.LastWriteTime -gt $start) { $hits += ($_.FullName + ' mtime=' + $_.LastWriteTime.ToString('s')) }
  }
  if ($hits.Count -gt 0) {
    $show = $hits | Select-Object -First 8
    [void]$fails.Add(("$label tree has {0} write(s) after session start: {1}" -f $hits.Count, ($show -join ' ; ')))
  }
}
Find-NewWrites $L2 'L2'
Find-NewWrites $L3 'L3'
Find-NewWrites $RG1 'RG1'
Find-NewWrites $RG2 'RG2'
Find-NewWrites $ST 'STITCH'
if (Test-Path $GF) { Find-NewWrites $GF 'greybox_full' }
Find-NewWrites $L4R1 'L4_r1'
Find-NewWrites $L4R2 'L4_r2'

$rg2b = Join-Path $RG2 'work\K2_007A01_rerender_rg2.blend'
$rg2f = Join-Path $RG2 'out\K2_007A01_rg2_S05-S06.mp4'
$exrg2 = Join-Path $RG2 'EXIT_RG2.json'
$camf = Join-Path $L3 'qa\camera_plan.json'
$sqf = Join-Path $L3 'qa\squad_timeline.json'
$exl3 = Join-Path $L3 'EXIT_L3.json'
$fullf = Join-Path $ST 'out\K2_007A01_full_0-26.mp4'
if (Test-Path $rg2b) { $s=Get-Sha256 $rg2b; if ($s -ne $expRG2) { [void]$fails.Add("RG2 work blend mutated: $s") } } else { [void]$fails.Add('RG2 work blend missing') }
if (Test-Path $rg2f) { $s=Get-Sha256 $rg2f; if ($s -ne $expRG2film) { [void]$fails.Add("RG2 film mutated: $s") } } else { [void]$fails.Add('RG2 film missing') }
if (Test-Path $exrg2) { $s=Get-Sha256 $exrg2; if ($s -ne $expExitRG2) { [void]$fails.Add("EXIT_RG2 mutated: $s") } }
if (Test-Path $camf) { $s=Get-Sha256 $camf; if ($s -ne $expCam) { [void]$fails.Add("L3 camera_plan mutated: $s") } } else { [void]$fails.Add('L3 camera_plan missing') }
if (Test-Path $sqf) { $s=Get-Sha256 $sqf; if ($s -ne $expSquad) { [void]$fails.Add("L3 squad_timeline mutated: $s") } }
if (Test-Path $exl3) { $s=Get-Sha256 $exl3; if ($s -ne $expExitL3) { [void]$fails.Add("EXIT_L3 mutated: $s") } }
if (Test-Path $fullf) { $s=Get-Sha256 $fullf; if ($s -ne $expFull) { [void]$fails.Add("0-26 full film mutated: $s") } } else { [void]$fails.Add('0-26 full film missing') }

$res = [ordered]@{ validated_at=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); session_start=$SessionStart; mother_assembled=$ma; mother_modules=$mm; rg2_work=$(if(Test-Path $rg2b){Get-Sha256 $rg2b}else{'MISSING'}); rg2_film=$(if(Test-Path $rg2f){Get-Sha256 $rg2f}else{'MISSING'}); full_0_26=$(if(Test-Path $fullf){Get-Sha256 $fullf}else{'MISSING'}); checked=$checked; fails=$fails; verdict=$(if($fails.Count -eq 0){'PASS'}else{'FAIL'}) }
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
