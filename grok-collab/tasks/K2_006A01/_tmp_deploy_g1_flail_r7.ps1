$ErrorActionPreference = 'Stop'
$expZip = 'ff5a5f2f7f92548ea0e64ece4455a2ad48b87cd8b41c48541a88b1b4339a5e4a'
$zip = 'C:\Users\Administrator\k2_replica\_g1_flail_r7_stage.zip'
$stage = 'C:\Users\Administrator\k2_replica\_g1_flail_r7_stage'
$W = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7'
$R6 = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6'
$trees = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5',
  $R6,
  $W
)
function Get-Sha256([string]$p) {
  $sha = [System.Security.Cryptography.SHA256]::Create()
  $fs = [System.IO.File]::OpenRead($p)
  try { -join ($sha.ComputeHash($fs) | ForEach-Object { $_.ToString('x2') }) }
  finally { $fs.Dispose(); $sha.Dispose() }
}
Write-Output ('HOST={0} NOW={1}' -f $env:COMPUTERNAME, (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'))
# live locks
$liveLocks = @()
foreach ($t in $trees) {
  $lp = Join-Path $t 'RUNNING.lock'
  if (Test-Path -LiteralPath $lp) {
    $liveLocks += $lp
    Write-Output ('LOCK_FOUND {0}' -f $lp)
    Get-Content -LiteralPath $lp -Raw
  }
}
# 9876 / blender
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) {
  $busy | ForEach-Object { Write-Output ('PORT_BUSY state={0} pid={1}' -f $_.State, $_.OwningProcess) }
}
$bl = Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) } }
$codex = Get-CimInstance Win32_Process -Filter "Name='codex.exe' OR Name='Codex.exe'" -ErrorAction SilentlyContinue
if ($codex) { $codex | ForEach-Object { Write-Output ('CODEX_PROC pid={0} ppid={1} cmd={2}' -f $_.ProcessId, $_.ParentProcessId, $_.CommandLine) } }

if ($liveLocks.Count -gt 0) { Write-Output 'BLOCKED_LIVE_LOCK'; exit 3 }
if ($busy) { Write-Output 'BLOCKED_PORT_9876'; exit 3 }
if ($bl) { Write-Output 'BLOCKED_BLENDER'; exit 3 }

# r6 frozen still present (read-only check)
$expR6blend = 'c9e24c716adb8532ce81b53b30a459a81d1221a39993697183efcc21e81de466'
$expR6exit = 'fde83189066359f536a37b08ce95fbe3984ca17e93cdae6feffaed5d0143c092'
$expR6val = '2d6a0248ef141c4dd06ae3502f4c5fcecaca8c8524c91cde5f72769809cc88a4'
$r6b = Join-Path $R6 'work\K2_006A01_greybox_g1_flail.blend'
$r6e = Join-Path $R6 'EXIT_G1_FLAIL_r6.json'
$r6v = Join-Path $R6 'EXIT_G1_FLAIL_r6.validation.json'
if (-not (Test-Path -LiteralPath $r6b)) { Write-Output 'R6_BLEND_MISSING'; exit 2 }
$gotb = Get-Sha256 $r6b
if ($gotb -ne $expR6blend) { Write-Output ('R6_BLEND_MUTATED ' + $gotb); exit 2 }
if (Test-Path -LiteralPath $r6e) {
  $gote = Get-Sha256 $r6e
  if ($gote -ne $expR6exit) { Write-Output ('R6_EXIT_MUTATED ' + $gote); exit 2 }
  Write-Output ('R6_EXIT_OK ' + $gote)
}
if (Test-Path -LiteralPath $r6v) {
  $gotv = Get-Sha256 $r6v
  if ($gotv -ne $expR6val) { Write-Output ('R6_VAL_MUTATED ' + $gotv); exit 2 }
  Write-Output ('R6_VAL_OK ' + $gotv)
}
Write-Output ('R6_BLEND_OK ' + $gotb)
if (Test-Path -LiteralPath (Join-Path $R6 'work\assets\C18')) { Write-Output 'R6_C18_OK' } else { Write-Output 'R6_C18_MISSING'; exit 2 }
if (Test-Path -LiteralPath (Join-Path $R6 'work\blendcache_K2_006A01_greybox_g1_flail')) { Write-Output 'R6_CACHE_OK' } else { Write-Output 'R6_CACHE_MISSING'; exit 2 }

if (Test-Path -LiteralPath $W) { Write-Output ('R7_W_ALREADY_EXISTS ' + $W); exit 3 }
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
# r6 still unchanged after extract (extract is only to stage)
$gotb2 = Get-Sha256 $r6b
if ($gotb2 -ne $expR6blend) { Write-Output ('R6_BLEND_MUTATED_AFTER_EXTRACT ' + $gotb2); exit 2 }
Write-Output 'DEPLOY_STAGE_OK'
exit 0
