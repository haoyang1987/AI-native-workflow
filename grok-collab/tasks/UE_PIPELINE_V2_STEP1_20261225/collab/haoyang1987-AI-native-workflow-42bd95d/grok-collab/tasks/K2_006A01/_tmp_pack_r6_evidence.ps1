$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6'
$zip='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6_evidence.zip'
if (Test-Path $zip) { Remove-Item -LiteralPath $zip -Force }
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }

Write-Output '=== INDEPENDENT EVIDENCE HASH ==='
$exitPath = Join-Path $W 'EXIT_G1_FLAIL_r6.json'
$e = Get-Content -LiteralPath $exitPath -Raw -Encoding UTF8 | ConvertFrom-Json
$ok=0; $miss=0; $bad=0
foreach ($item in $e.evidence) {
  $p = [string]$item.path
  if ([System.IO.Path]::IsPathRooted($p)) { $abs = $p } else { $abs = Join-Path $W $p }
  $got = Get-Sha256 $abs
  $exp = if ($null -eq $item.sha256) { '' } else { ([string]$item.sha256).ToLower() }
  $exists = Test-Path -LiteralPath $abs
  if (-not $exp) {
    if ($exists) { $bad++; Write-Output ("PRESENT_NO_SHA check={0} got={1}" -f $item.check, $got) }
    else { $miss++; Write-Output ("MISSING_OK check={0}" -f $item.check) }
  } elseif ($got -eq $exp) {
    $ok++; Write-Output ("OK check={0} sha={1}" -f $item.check, $got)
  } else {
    $bad++; Write-Output ("MISMATCH check={0} exists={1} got={2} expect={3}" -f $item.check, $exists, $got, $exp)
  }
}
Write-Output ("HASH_SUMMARY ok={0} missing_ok={1} bad={2}" -f $ok, $miss, $bad)

Write-Output '=== PACK ==='
$include = @(
  'EXIT_G1_FLAIL_r6.json',
  'EXIT_G1_FLAIL_r6.validation.json',
  'EXIT_G1_FLAIL_r6.json.bak_20261116_155707',
  'EXIT_G1_FLAIL_r6.json.bak_20261116_165043',
  'STATUS.md',
  'BRIEF.md',
  'qa',
  'logs',
  'work\K2_006A01_greybox_g1_flail.blend',
  'ref\run_live_playback.py'
)
$stage = Join-Path $env:TEMP 'k2_006a01_r6_pack'
if (Test-Path $stage) { Remove-Item -LiteralPath $stage -Recurse -Force }
New-Item -ItemType Directory -Path $stage | Out-Null
foreach ($rel in $include) {
  $src = Join-Path $W $rel
  $dst = Join-Path $stage $rel
  if (Test-Path -LiteralPath $src) {
    $parent = Split-Path -Parent $dst
    if (-not (Test-Path $parent)) { New-Item -ItemType Directory -Path $parent -Force | Out-Null }
    if ((Get-Item -LiteralPath $src).PSIsContainer) {
      Copy-Item -LiteralPath $src -Destination $dst -Recurse -Force
    } else {
      Copy-Item -LiteralPath $src -Destination $dst -Force
    }
    Write-Output ("PACKED {0}" -f $rel)
  } else {
    Write-Output ("SKIP_MISSING {0}" -f $rel)
  }
}
# do not pack blendcache or _mcp
Compress-Archive -Path (Join-Path $stage '*') -DestinationPath $zip -CompressionLevel Optimal
$zi = Get-Item $zip
Write-Output ('ZIP bytes=' + $zi.Length + ' sha=' + (Get-Sha256 $zip) + ' mtime=' + $zi.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'))
Write-Output '=== PACK DONE ==='
