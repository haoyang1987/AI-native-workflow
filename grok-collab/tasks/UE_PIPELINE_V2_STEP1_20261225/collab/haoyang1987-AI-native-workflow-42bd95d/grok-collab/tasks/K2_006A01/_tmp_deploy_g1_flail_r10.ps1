$ErrorActionPreference = 'Stop'
$stage = 'C:\Users\Administrator\k2_replica\_g1_flail_r10_stage'
$W = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
$R9 = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9'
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
  $R9,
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

$expR9blend = '517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10'
$expR9exit = 'baf6953d5b727ff729482ee56aadad9baa50e86a80ec04084c6de4c3553dd579'
$expR9val = '165ea9dbf986938a197e213bda43bbb3091c35d1647be9ead90fa9a09e7db935'
$expR9ask = '30e642dd014900385269692363200625e72fc071b11ec0b8894b0cb44613ed4a'
$pairs = @(
  @((Join-Path $R9 'work\K2_006A01_greybox_g1_flail.blend'), $expR9blend, 'R9_BLEND'),
  @((Join-Path $R9 'EXIT_G1_FLAIL_r9.json'), $expR9exit, 'R9_EXIT'),
  @((Join-Path $R9 'EXIT_G1_FLAIL_r9.validation.json'), $expR9val, 'R9_VAL'),
  @((Join-Path $R9 'ASK_G1_FLAIL_r9.json'), $expR9ask, 'R9_ASK')
)
foreach ($c in $pairs) {
  $got = Get-Sha256 $c[0]
  if ($got -ne $c[1]) { Write-Output ('{0}_MUTATED {1}' -f $c[2], $got); exit 2 }
  Write-Output ('{0}_OK {1}' -f $c[2], $got)
}
if (Test-Path -LiteralPath (Join-Path $R9 'work\assets\C18')) { Write-Output 'R9_C18_OK' } else { Write-Output 'R9_C18_MISSING'; exit 2 }
if (Test-Path -LiteralPath (Join-Path $R9 'work\blendcache_K2_006A01_greybox_g1_flail')) { Write-Output 'R9_CACHE_OK' } else { Write-Output 'R9_CACHE_MISSING'; exit 2 }
if (Test-Path -LiteralPath (Join-Path $R9 'RUNNING.lock')) { Write-Output 'R9_LIVE_LOCK_STILL_PRESENT'; exit 3 }
if (Test-Path -LiteralPath (Join-Path $R9 'RUNNING.lock.g1_flail_r9_collected.bak')) { Write-Output 'R9_LOCK_BAK_PRESENT' }
if (Test-Path -LiteralPath $W) { Write-Output ('R10_W_ALREADY_EXISTS ' + $W); exit 3 }
if (-not (Test-Path -LiteralPath $stage)) { Write-Output ('STAGE_MISSING ' + $stage); exit 2 }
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
$gotb2 = Get-Sha256 (Join-Path $R9 'work\K2_006A01_greybox_g1_flail.blend')
if ($gotb2 -ne $expR9blend) { Write-Output ('R9_BLEND_MUTATED_AFTER_STAGE {0}' -f $gotb2); exit 2 }
Write-Output 'DEPLOY_STAGE_OK'
exit 0
