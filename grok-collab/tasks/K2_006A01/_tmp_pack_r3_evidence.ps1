$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3'
$zip='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3_evidence.zip'
if (Test-Path $zip) { Remove-Item -LiteralPath $zip -Force }
# Pack evidence (exclude _mcp runtime, large exec logs optional but include host snapshots and EXIT)
$include = @(
  'EXIT_G1_FLAIL_r3.json','EXIT_G1_FLAIL_r3.validation.json','EXIT_G1_FLAIL_r3.json.bak_20261114_155911','STATUS.md',
  'out','qa','logs','work\K2_006A01_greybox_g1_flail.blend'
)
$stage = Join-Path $env:TEMP 'k2_006a01_r3_pack'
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
# Frozen SHA recheck
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$rows = @(
  @('MOTHER_ASSEMBLED','C:\Users\Administrator\k2_scn01\v3e_r9_build\assembled.blend','9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'),
  @('MOTHER_MODULES','C:\Users\Administrator\k2_scn01\v3e_r9_build\modules.blend','17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'),
  @('G1P_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\work\K2_006A01_greybox_g1_phys.blend','3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'),
  @('G1P_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\out\K2_006A01_g1_phys_L7.mp4','80e3d7eefd240f2b9fa8b24a11e86195be183ce3fe0f1e820a5a8bf39a0b8823')
)
# fix typo possibility - I'll also search actual mother paths if missing
Write-Output '=== FROZEN ==='
foreach ($r in $rows) {
  $got = Get-Sha256 $r[1]
  $ok = if ($got -eq $r[2]) { 'OK' } else { 'CHECK' }
  Write-Output ("{0} {1} {2} path={3}" -f $r[0], $ok, $got, $r[1])
}
# Also hash known exact r2/r1 again plus G1_PHYS EXIT if present
$more = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\EXIT_G1_PHYS.json',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\EXIT_G1_PHYS_G5.json',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\K2_006A01_greybox_g1_flail.blend'
)
foreach ($p in $more) { Write-Output ("EXTRA {0} {1}" -f $p, (Get-Sha256 $p)) }
Add-Type -AssemblyName System.IO.Compression.FileSystem
[System.IO.Compression.ZipFile]::CreateFromDirectory($stage, $zip)
$zi = Get-Item $zip
Write-Output ("ZIP bytes={0} sha={1} path={2}" -f $zi.Length, (Get-Sha256 $zip), $zip)
# list packed
Write-Output '=== PACKED ==='
[System.IO.Compression.ZipFile]::OpenRead($zip).Entries | ForEach-Object { Write-Output ("{0} {1}" -f $_.Length, $_.FullName) } | Out-Null
# actually print
$z = [System.IO.Compression.ZipFile]::OpenRead($zip)
try { foreach ($e in $z.Entries) { Write-Output ("{0} {1}" -f $e.Length, $e.FullName) } } finally { $z.Dispose() }
Write-Output 'PACK_DONE'
