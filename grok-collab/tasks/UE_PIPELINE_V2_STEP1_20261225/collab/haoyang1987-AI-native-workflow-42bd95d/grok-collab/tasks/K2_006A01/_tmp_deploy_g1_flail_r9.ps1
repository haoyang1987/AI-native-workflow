$ErrorActionPreference = 'Stop'
$expZip = '73716cc6b16ff0741b99612b1d7c6dee339c6f619c6d7c43d526ae210fd9be61'
$zip = 'C:\Users\Administrator\k2_replica\_g1_flail_r9_stage.zip'
$stage = 'C:\Users\Administrator\k2_replica\_g1_flail_r9_stage'
$W = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9'
$R8 = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
$R7 = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7'
$trees = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6',
  $R7,
  $R8,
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

$expR8blend = 'e9e717bd8b35231f536c25387e13265c94fa780d7432833a923801a47432be68'
$expR8exit = 'ae6f6fee89386e4397287704ca294024efc3d262401f33a7478ecea815396b94'
$expR8val = '946cacbc3e7152ca11bf80e02db108efede797d4cbdd79cad1e384b332889314'
$expR8ask = '09949375e7176f492c21ae2532fd232e4772dcb7899e9d3fb5321cb1f96f5399'
$expR7blend = '78b11bea815866381f9209848211c01e75a4ff2ec270f745b5eef0581bd103ab'
$expR7exit = '036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce'
$expR7val = '396f2bd3b2145cd3bcab308cd7a54ba7a1b972aba2cdc2041e9f13f6c5344044'
$r8b = Join-Path $R8 'work\K2_006A01_greybox_g1_flail.blend'
$r8e = Join-Path $R8 'EXIT_G1_FLAIL_r8.json'
$r8v = Join-Path $R8 'EXIT_G1_FLAIL_r8.validation.json'
$r8a = Join-Path $R8 'ASK_G1_FLAIL_r8.json'
$r7b = Join-Path $R7 'work\K2_006A01_greybox_g1_flail.blend'
$r7e = Join-Path $R7 'EXIT_G1_FLAIL_r7.json'
$r7v = Join-Path $R7 'EXIT_G1_FLAIL_r7.validation.json'
if (-not (Test-Path -LiteralPath $r8b)) { Write-Output 'R8_BLEND_MISSING'; exit 2 }
$gotb = Get-Sha256 $r8b
if ($gotb -ne $expR8blend) { Write-Output ('R8_BLEND_MUTATED ' + $gotb); exit 2 }
$gote = Get-Sha256 $r8e; if ($gote -ne $expR8exit) { Write-Output ('R8_EXIT_MUTATED ' + $gote); exit 2 }
$gotv = Get-Sha256 $r8v; if ($gotv -ne $expR8val) { Write-Output ('R8_VAL_MUTATED ' + $gotv); exit 2 }
$gota = Get-Sha256 $r8a; if ($gota -ne $expR8ask) { Write-Output ('R8_ASK_MUTATED ' + $gota); exit 2 }
Write-Output ('R8_BLEND_OK ' + $gotb)
Write-Output ('R8_EXIT_OK ' + $gote)
Write-Output ('R8_VAL_OK ' + $gotv)
Write-Output ('R8_ASK_OK ' + $gota)
if (Test-Path -LiteralPath (Join-Path $R8 'work\assets\C18')) { Write-Output 'R8_C18_OK' } else { Write-Output 'R8_C18_MISSING'; exit 2 }
if (Test-Path -LiteralPath (Join-Path $R8 'work\blendcache_K2_006A01_greybox_g1_flail')) { Write-Output 'R8_CACHE_OK' } else { Write-Output 'R8_CACHE_MISSING'; exit 2 }
$got7b = Get-Sha256 $r7b; if ($got7b -ne $expR7blend) { Write-Output ('R7_BLEND_MUTATED ' + $got7b); exit 2 }
$got7e = Get-Sha256 $r7e; if ($got7e -ne $expR7exit) { Write-Output ('R7_EXIT_MUTATED ' + $got7e); exit 2 }
$got7v = Get-Sha256 $r7v; if ($got7v -ne $expR7val) { Write-Output ('R7_VAL_MUTATED ' + $got7v); exit 2 }
Write-Output ('R7_BLEND_OK ' + $got7b)
Write-Output ('R7_EXIT_OK ' + $got7e)
Write-Output ('R7_VAL_OK ' + $got7v)
# leftover bak is OK; live lock already checked
if (Test-Path -LiteralPath (Join-Path $R8 'RUNNING.lock')) { Write-Output 'R8_LIVE_LOCK_STILL_PRESENT'; exit 3 }
if (Test-Path -LiteralPath (Join-Path $R8 'RUNNING.lock.g1_flail_r8_collected.bak')) { Write-Output 'R8_LOCK_BAK_PRESENT' }

if (Test-Path -LiteralPath $W) { Write-Output ('R9_W_ALREADY_EXISTS ' + $W); exit 3 }
if (-not (Test-Path -LiteralPath $zip)) { Write-Output ('ZIP_MISSING ' + $zip); exit 2 }
$zsha2 = Get-Sha256 $zip
if ($zsha2 -ne $expZip) { Write-Output ('ZIP_SHA_MISMATCH ' + $zsha2); exit 2 }
Write-Output ('ZIP_OK ' + $zsha2)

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
$gotb2 = Get-Sha256 $r8b
if ($gotb2 -ne $expR8blend) { Write-Output ('R8_BLEND_MUTATED_AFTER_EXTRACT ' + $gotb2); exit 2 }
$gote2 = Get-Sha256 $r8e
if ($gote2 -ne $expR8exit) { Write-Output ('R8_EXIT_MUTATED_AFTER_EXTRACT ' + $gote2); exit 2 }
Write-Output 'DEPLOY_STAGE_OK'
exit 0
