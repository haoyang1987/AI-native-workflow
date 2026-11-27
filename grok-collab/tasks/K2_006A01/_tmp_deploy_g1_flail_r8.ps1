$ErrorActionPreference = 'Stop'
$expZip = 'd8a45d1d25d494fa3cf3b84caf9a82b981a936e22e1d0380793c0d14c137831a'
$zip = 'C:\Users\Administrator\k2_replica\_g1_flail_r8_stage.zip'
$stage = 'C:\Users\Administrator\k2_replica\_g1_flail_r8_stage'
$W = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
$R7 = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7'
$trees = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6',
  $R7,
  $W
)
function Get-Sha256([string]$p) {
  $sha = [System.Security.Cryptography.SHA256]::Create()
  $fs = [System.IO.File]::OpenRead($p)
  try { -join ($sha.ComputeHash($fs) | ForEach-Object { $_.ToString('x2') }) }
  finally { $fs.Dispose(); $sha.Dispose() }
}
Write-Output ('HOST={0} NOW={1}' -f $env:COMPUTERNAME, (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'))
$liveLocks = @()
foreach ($t in $trees) {
  $lp = Join-Path $t 'RUNNING.lock'
  if (Test-Path -LiteralPath $lp) {
    $liveLocks += $lp
    Write-Output ('LOCK_FOUND {0}' -f $lp)
    Get-Content -LiteralPath $lp -Raw
  }
}
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT_BUSY state={0} pid={1}' -f $_.State, $_.OwningProcess) } }
$bl = Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) } }
if ($liveLocks.Count -gt 0) { Write-Output 'BLOCKED_LIVE_LOCK'; exit 3 }
if ($busy) { Write-Output 'BLOCKED_PORT_9876'; exit 3 }
if ($bl) { Write-Output 'BLOCKED_BLENDER'; exit 3 }

$expR7blend = '78b11bea815866381f9209848211c01e75a4ff2ec270f745b5eef0581bd103ab'
$expR7exit = '036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce'
$expR7val = '396f2bd3b2145cd3bcab308cd7a54ba7a1b972aba2cdc2041e9f13f6c5344044'
$r7b = Join-Path $R7 'work\K2_006A01_greybox_g1_flail.blend'
$r7e = Join-Path $R7 'EXIT_G1_FLAIL_r7.json'
$r7v = Join-Path $R7 'EXIT_G1_FLAIL_r7.validation.json'
if (-not (Test-Path -LiteralPath $r7b)) { Write-Output 'R7_BLEND_MISSING'; exit 2 }
$gotb = Get-Sha256 $r7b
if ($gotb -ne $expR7blend) { Write-Output ('R7_BLEND_MUTATED ' + $gotb); exit 2 }
$gote = Get-Sha256 $r7e; if ($gote -ne $expR7exit) { Write-Output ('R7_EXIT_MUTATED ' + $gote); exit 2 }
$gotv = Get-Sha256 $r7v; if ($gotv -ne $expR7val) { Write-Output ('R7_VAL_MUTATED ' + $gotv); exit 2 }
Write-Output ('R7_BLEND_OK ' + $gotb)
Write-Output ('R7_EXIT_OK ' + $gote)
Write-Output ('R7_VAL_OK ' + $gotv)
if (Test-Path -LiteralPath (Join-Path $R7 'work\assets\C18')) { Write-Output 'R7_C18_OK' } else { Write-Output 'R7_C18_MISSING'; exit 2 }
if (Test-Path -LiteralPath (Join-Path $R7 'work\blendcache_K2_006A01_greybox_g1_flail')) { Write-Output 'R7_CACHE_OK' } else { Write-Output 'R7_CACHE_MISSING'; exit 2 }

if (Test-Path -LiteralPath $W) { Write-Output ('R8_W_ALREADY_EXISTS ' + $W); exit 3 }
if (-not (Test-Path -LiteralPath $zip)) { Write-Output ('ZIP_MISSING ' + $zip); exit 2 }
$zsha = Get-Sha256 $zip
if ($zsha -ne $expZip) { Write-Output ('ZIP_SHA_MISMATCH ' + $zsha); exit 2 }
Write-Output ('ZIP_OK ' + $zsha)

if (Test-Path -LiteralPath $stage) {
  Write-Output ('STAGE_EXISTS_REMOVE ' + $stage)
  Remove-Item -LiteralPath $stage -Recurse -Force
}
New-Item -ItemType Directory -Force $stage | Out-Null
Add-Type -AssemblyName System.IO.Compression.FileSystem
[System.IO.Compression.ZipFile]::ExtractToDirectory($zip, $stage)
$sums = Join-Path $stage 'SHA256SUMS.txt'
if (-not (Test-Path -LiteralPath $sums)) { Write-Output 'SHA256SUMS_MISSING'; exit 2 }
$fail = 0
Get-Content -LiteralPath $sums | ForEach-Object {
  $line = $_.Trim()
  if (-not $line) { return }
  $parts = $line -split '\s+'
  if ($parts.Count -lt 2) { return }
  $exp = $parts[0]
  $name = $parts[-1].TrimStart('*')
  $fp = Join-Path $stage $name
  if (-not (Test-Path -LiteralPath $fp)) { Write-Output ('STAGE_MISSING ' + $name); $script:fail++; return }
  $got = Get-Sha256 $fp
  if ($got -ne $exp) { Write-Output ('STAGE_SHA_MISMATCH ' + $name + ' ' + $got); $script:fail++ }
  else { Write-Output ('STAGE_OK ' + $name) }
}
if ($fail -ne 0) { Write-Output ('STAGE_VERIFY_FAIL ' + $fail); exit 2 }
$gotb2 = Get-Sha256 $r7b
if ($gotb2 -ne $expR7blend) { Write-Output ('R7_BLEND_MUTATED_AFTER_EXTRACT ' + $gotb2); exit 2 }
Write-Output 'DEPLOY_STAGE_OK'
exit 0
