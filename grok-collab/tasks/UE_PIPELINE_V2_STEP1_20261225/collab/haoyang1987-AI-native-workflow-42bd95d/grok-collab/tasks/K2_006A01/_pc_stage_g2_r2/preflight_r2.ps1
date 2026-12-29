$ErrorActionPreference = 'Continue'
function Get-Sha256([string]$Path) {
  if (-not (Test-Path -LiteralPath $Path)) { return 'MISSING' }
  return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLower()
}

Write-Output ('NOW=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))

foreach ($p in @(38004, 2424, 34896)) {
  $proc = Get-Process -Id $p -ErrorAction SilentlyContinue
  if ($proc) {
    Write-Output ('ALIVE pid={0} name={1} start={2}' -f $proc.Id, $proc.ProcessName, $proc.StartTime)
  } else {
    Write-Output ('DEAD pid={0}' -f $p)
  }
}

$bl = Get-Process -Name 'blender','Blender' -ErrorAction SilentlyContinue
if ($bl) {
  $bl | ForEach-Object { Write-Output ('BLENDER pid={0} start={1} path={2}' -f $_.Id, $_.StartTime, $_.Path) }
} else {
  Write-Output 'NO_BLENDER'
}

try {
  $listen = Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue
  if ($listen) {
    $listen | ForEach-Object { Write-Output ('PORT9876_BUSY owpid={0}' -f $_.OwningProcess) }
  } else {
    Write-Output 'PORT9876_FREE'
  }
} catch {
  Write-Output ('PORT9876_CHECK_ERR ' + $_.Exception.Message)
}

# leftover named processes of interest (do not kill)
Get-Process -Name 'powershell','cmd','codex','node','python' -ErrorAction SilentlyContinue |
  Where-Object { $_.Id -in @(38004,2424,34896) -or $_.ProcessName -match 'blender|codex' } |
  ForEach-Object { Write-Output ('PROC pid={0} name={1} start={2}' -f $_.Id, $_.ProcessName, $_.StartTime) }

$W = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
$G1 = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
$MOTHER = 'C:\Users\Administrator\k2_scn01\v3e_r9_build'

Write-Output ('W_EXISTS=' + (Test-Path -LiteralPath $W))
Write-Output ('G1_EXISTS=' + (Test-Path -LiteralPath $G1))

$lockW = Join-Path $W 'RUNNING.lock'
Write-Output ('W_LOCK=' + (Test-Path -LiteralPath $lockW))
if (Test-Path -LiteralPath $lockW) { Get-Content -LiteralPath $lockW -Raw }

$done = Join-Path $W 'logs\RUNNER_G2_DONE.flag'
$exitp = Join-Path $W 'EXIT_G2.json'
$valp = Join-Path $W 'EXIT_G2.validation.json'
$statp = Join-Path $W 'STATUS.md'
$askp = Join-Path $W 'ASK_G2.json'
$cap = Join-Path $W 'logs\CAPACITY_EXHAUSTED.flag'

foreach ($f in @($done,$exitp,$valp,$statp,$askp,$cap)) {
  if (Test-Path -LiteralPath $f) {
    $i = Get-Item -LiteralPath $f
    Write-Output ('PRESENT {0} bytes={1} mtime={2} sha={3}' -f $f, $i.Length, $i.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), (Get-Sha256 $f))
  } else {
    Write-Output ('MISSING {0}' -f $f)
  }
}

# key artifacts
$arts = @(
  'out\K2_006A01_g2_L10.mp4',
  'qa\K2_006A01_g2_collision_summary.json',
  'out\K2_006A01_g2_top_S04.png',
  'out\K2_006A01_g2_top_S05.png',
  'out\K2_006A01_g2_top_S06.png',
  'out\K2_006A01_g2_top_overview.png',
  'out\compare\K2_006A01_g2_S04_sidebyside.png',
  'out\compare\K2_006A01_g2_S05_sidebyside.png',
  'out\compare\K2_006A01_g2_S06_sidebyside.png',
  'qa\greybox_review.json',
  'work\K2_006A01_greybox_g2.blend',
  'qa\base_sha_before.json',
  'qa\base_sha_after.json',
  'STATUS.md'
)
Write-Output '---ARTIFACTS---'
foreach ($rel in $arts) {
  $p = Join-Path $W $rel
  if (Test-Path -LiteralPath $p) {
    $i = Get-Item -LiteralPath $p
    Write-Output ('OK {0} bytes={1} mtime={2} sha={3}' -f $rel, $i.Length, $i.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), (Get-Sha256 $p))
  } else {
    Write-Output ('MISS {0}' -f $rel)
  }
}

# mother + G1 locks
$assembled = Join-Path $MOTHER 'assembled.blend'
$modules = Join-Path $MOTHER 'modules.blend'
# try common names if needed later
Write-Output '---MOTHER_G1---'
# We'll print whatever exists under known paths from prior runs
$candidates = @(
  'C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_v3e_r9_assembled.blend',
  'C:\Users\Administrator\k2_scn01\v3e_r9_build\assembled.blend',
  'C:\Users\Administrator\k2_replica\K2_SCN01_v3e_r9\assembled.blend'
)
# also search a known SHA file if pre had it
Get-ChildItem -LiteralPath 'C:\Users\Administrator\k2_scn01' -ErrorAction SilentlyContinue | Select-Object -First 5 Name | ForEach-Object { Write-Output ('SCN01_CHILD ' + $_.Name) }

$g1blend = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\work\K2_006A01_greybox_g1.blend'
$g1exit = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\EXIT_G1.json'
$g1mp4 = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\out\K2_006A01_g1_L7.mp4'
foreach ($p in @($g1blend,$g1exit,$g1mp4)) {
  Write-Output ('G1 {0} sha={1}' -f $p, (Get-Sha256 $p))
}

# validate script location
$valScripts = @(
  (Join-Path $W 'validate_exit.ps1'),
  (Join-Path $W '_runner\validate_exit.ps1'),
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\_runner\validate_exit.ps1'
)
foreach ($p in $valScripts) {
  Write-Output ('VALSCRIPT {0} exists={1} sha={2}' -f $p, (Test-Path -LiteralPath $p), (Get-Sha256 $p))
}

# list W top
if (Test-Path -LiteralPath $W) {
  Get-ChildItem -LiteralPath $W -Force | ForEach-Object { Write-Output ('WITEM {0} {1}' -f $_.Mode, $_.Name) }
  $logs = Join-Path $W 'logs'
  if (Test-Path -LiteralPath $logs) {
    Get-ChildItem -LiteralPath $logs -Force | ForEach-Object { Write-Output ('LOG {0} bytes={1} mtime={2}' -f $_.Name, $_.Length, $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss')) }
  }
}
