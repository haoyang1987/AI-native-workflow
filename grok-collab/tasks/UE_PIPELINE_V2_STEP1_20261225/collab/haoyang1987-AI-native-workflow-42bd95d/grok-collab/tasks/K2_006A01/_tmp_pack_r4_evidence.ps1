
$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4'
$zip='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4_evidence.zip'
if (Test-Path $zip) { Remove-Item -LiteralPath $zip -Force }
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }

Write-Output '=== EXIT HEAD ==='
$exitPath = Join-Path $W 'EXIT_G1_FLAIL_r4.json'
$raw = Get-Content -LiteralPath $exitPath -Raw -Encoding UTF8
# print compact summary via ConvertFrom-Json
$e = $raw | ConvertFrom-Json
Write-Output ('result=' + $e.result)
Write-Output ('session=' + $e.session)
Write-Output ('stage=' + $e.stage)
if ($e.PSObject.Properties.Name -contains 'failures') { Write-Output ('failures=' + ($e.failures | ConvertTo-Json -Compress -Depth 6)) }
if ($e.PSObject.Properties.Name -contains 'reason') { Write-Output ('reason=' + $e.reason) }
if ($e.PSObject.Properties.Name -contains 'GATE_WHY') { Write-Output ('GATE_WHY=' + $e.GATE_WHY) }
if ($e.PSObject.Properties.Name -contains 'why') { Write-Output ('why=' + $e.why) }
Write-Output ('top_keys=' + ($e.PSObject.Properties.Name -join ','))
Write-Output '=== EVIDENCE LIST ==='
if ($e.evidence) {
  $i=0
  foreach ($item in $e.evidence) {
    $i++
    $p = [string]$item.path
    $abs = if ($p -match '^[A-Za-z]:\\') { $p } else { Join-Path $W $p }
    $got = Get-Sha256 $abs
    $exp = ([string]$item.sha256).ToLower()
    $ok = if ($got -eq $exp) { 'OK' } else { 'MISMATCH_OR_MISSING' }
    Write-Output ("EV {0} check={1} listed={2} exists={3} got={4} expect={5} {6}" -f $i, $item.check, $p, (Test-Path -LiteralPath $abs), $got, $exp, $ok)
  }
}

Write-Output '=== VALIDATION HEAD ==='
$vPath = Join-Path $W 'EXIT_G1_FLAIL_r4.validation.json'
$v = Get-Content -LiteralPath $vPath -Raw -Encoding UTF8 | ConvertFrom-Json
Write-Output ('val_keys=' + ($v.PSObject.Properties.Name -join ','))
Write-Output ('verdict=' + $v.verdict)
if ($v.PSObject.Properties.Name -contains 'result') { Write-Output ('val_result=' + $v.result) }
if ($v.PSObject.Properties.Name -contains 'fails') { Write-Output ('fails=' + ($v.fails | ConvertTo-Json -Compress -Depth 8)) }
if ($v.PSObject.Properties.Name -contains 'failures') { Write-Output ('val_failures=' + ($v.failures | ConvertTo-Json -Compress -Depth 8)) }
if ($v.PSObject.Properties.Name -contains 'GATE_WHY') { Write-Output ('val_GATE_WHY=' + $v.GATE_WHY) }
if ($v.timestamp) { Write-Output ('val_timestamp=' + $v.timestamp) }
if ($v.checked_at) { Write-Output ('val_checked_at=' + $v.checked_at) }

Write-Output '=== DONE FLAG / VALIDATE.out / runner_stdout ==='
Get-Content -LiteralPath (Join-Path $W 'logs\RUNNER_G1_FLAIL_r4_DONE.flag') -Raw -ErrorAction SilentlyContinue
Write-Output '--- VALIDATE.out.log ---'
Get-Content -LiteralPath (Join-Path $W 'logs\VALIDATE.out.log') -Raw -ErrorAction SilentlyContinue
Write-Output '--- runner_stdout.log ---'
Get-Content -LiteralPath (Join-Path $W 'logs\runner_stdout.log') -Raw -ErrorAction SilentlyContinue

Write-Output '=== out dir ==='
$out = Join-Path $W 'out'
if (Test-Path $out) { Get-ChildItem $out -Recurse -File -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ('OUT ' + $_.FullName.Substring($W.Length+1) + ' ' + $_.Length) } } else { Write-Output 'NO_OUT_DIR' }

Write-Output '=== PACK ==='
$include = @(
  'EXIT_G1_FLAIL_r4.json',
  'EXIT_G1_FLAIL_r4.validation.json',
  'EXIT_G1_FLAIL_r4.json.bak_20261115_124633',
  'EXIT_G1_FLAIL_r4.json.bak_20261115_124732',
  'STATUS.md',
  'BRIEF.md',
  'out',
  'qa',
  'logs',
  'work\K2_006A01_greybox_g1_flail.blend'
)
$stage = Join-Path $env:TEMP 'k2_006a01_r4_pack'
if (Test-Path $stage) { Remove-Item -LiteralPath $stage -Recurse -Force }
New-Item -ItemType Directory -Path $stage | Out-Null
foreach ($rel in $include) {
  $src = Join-Path $W $rel
  $dst = Join-Path $stage $rel
  if (Test-Path -LiteralPath $src) {
    $parent = Split-Path $dst -Parent
    if (-not (Test-Path $parent)) { New-Item -ItemType Directory -Path $parent -Force | Out-Null }
    Copy-Item -LiteralPath $src -Destination $dst -Recurse -Force
  } else {
    Write-Output ("MISSING_SRC " + $rel)
  }
}
Add-Type -AssemblyName System.IO.Compression.FileSystem
[System.IO.Compression.ZipFile]::CreateFromDirectory($stage, $zip)
$zi = Get-Item $zip
Write-Output ("ZIP bytes={0} sha={1} path={2}" -f $zi.Length, (Get-Sha256 $zip), $zip)
$z = [System.IO.Compression.ZipFile]::OpenRead($zip)
try { foreach ($ent in $z.Entries) { Write-Output ("PACKED {0} {1}" -f $ent.Length, $ent.FullName) } } finally { $z.Dispose() }
Write-Output 'PACK_DONE'
