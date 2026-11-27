$ErrorActionPreference='Continue'
function Get-Sha256([string]$p) {
  if (-not (Test-Path -LiteralPath $p)) { return 'MISSING' }
  $sha = [System.Security.Cryptography.SHA256]::Create()
  $fs = [System.IO.File]::OpenRead($p)
  try { -join ($sha.ComputeHash($fs) | ForEach-Object { $_.ToString('x2') }) }
  finally { $fs.Dispose(); $sha.Dispose() }
}
Write-Output ('HOST={0} NOW={1}' -f $env:COMPUTERNAME, (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'))
$trees=@(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
)
$live=0
foreach ($t in $trees) {
  $lp=Join-Path $t 'RUNNING.lock'
  $exists=Test-Path -LiteralPath $t
  Write-Output ('TREE exists={0} lock={1} {2}' -f $exists, (Test-Path -LiteralPath $lp), $t)
  if (Test-Path -LiteralPath $lp) {
    $live++
    Write-Output '--- LOCK ---'
    Get-Content -LiteralPath $lp -Raw
  }
}
$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT_BUSY state={0} pid={1}' -f $_.State,$_.OwningProcess) } } else { Write-Output 'PORT_9876_FREE' }
$bl=Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) } } else { Write-Output 'NO_BLENDER' }
$codex=Get-CimInstance Win32_Process -Filter "Name='codex.exe'" -ErrorAction SilentlyContinue
if ($codex) { $codex | ForEach-Object { Write-Output ('CODEX_PROC pid={0} ppid={1} cmd={2}' -f $_.ProcessId,$_.ParentProcessId,$_.CommandLine) } } else { Write-Output 'NO_CODEX_EXE' }

$R7='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7'
$expB='78b11bea815866381f9209848211c01e75a4ff2ec270f745b5eef0581bd103ab'
$expE='036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce'
$expV='396f2bd3b2145cd3bcab308cd7a54ba7a1b972aba2cdc2041e9f13f6c5344044'
$r7b=Join-Path $R7 'work\K2_006A01_greybox_g1_flail.blend'
$r7e=Join-Path $R7 'EXIT_G1_FLAIL_r7.json'
$r7v=Join-Path $R7 'EXIT_G1_FLAIL_r7.validation.json'
$gotb=Get-Sha256 $r7b; Write-Output ('R7_BLEND {0} {1}' -f ($(if($gotb-eq$expB){'OK'}else{'MISMATCH'}), $gotb))
$gote=Get-Sha256 $r7e; Write-Output ('R7_EXIT {0} {1}' -f ($(if($gote-eq$expE){'OK'}else{'MISMATCH'}), $gote))
$gotv=Get-Sha256 $r7v; Write-Output ('R7_VAL {0} {1}' -f ($(if($gotv-eq$expV){'OK'}else{'MISMATCH'}), $gotv))
Write-Output ('R7_C18 {0}' -f (Test-Path (Join-Path $R7 'work\assets\C18')))
Write-Output ('R7_CACHE {0}' -f (Test-Path (Join-Path $R7 'work\blendcache_K2_006A01_greybox_g1_flail')))
Write-Output ('R8_W_EXISTS {0}' -f (Test-Path 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'))
Write-Output ('R8_STAGE_EXISTS {0}' -f (Test-Path 'C:\Users\Administrator\k2_replica\_g1_flail_r8_stage'))
$zip='C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip'
$exe='C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
Write-Output ('BLENDER_EXE {0}' -f (Test-Path $exe))
Write-Output ('ZIP_SHA {0}' -f (Get-Sha256 $zip))
# leftover known
foreach ($id in 20640,36816) {
  $p=Get-Process -Id $id -ErrorAction SilentlyContinue
  if ($p) { Write-Output ('LEFTOVER_ALIVE pid={0} name={1}' -f $id,$p.Name) } else { Write-Output ('LEFTOVER_DEAD pid={0}' -f $id) }
}
# r7 session processes should be dead
$r7pids=@(31240,45036,48640,51656,33348)
foreach ($id in $r7pids) {
  $p=Get-Process -Id $id -ErrorAction SilentlyContinue
  if ($p) { Write-Output ('R7_PID_STILL_ALIVE pid={0} name={1}' -f $id,$p.Name) } else { Write-Output ('R7_PID_DEAD pid={0}' -f $id) }
}
if ($live -gt 0) { Write-Output 'PREFLIGHT_BLOCKED_LIVE_LOCK'; exit 3 }
if ($busy) { Write-Output 'PREFLIGHT_BLOCKED_PORT'; exit 3 }
if ($bl) { Write-Output 'PREFLIGHT_BLOCKED_BLENDER'; exit 3 }
if ($gotb -ne $expB -or $gote -ne $expE -or $gotv -ne $expV) { Write-Output 'PREFLIGHT_BLOCKED_R7_SHA'; exit 2 }
if (-not (Test-Path (Join-Path $R7 'work\assets\C18'))) { Write-Output 'PREFLIGHT_BLOCKED_R7_C18'; exit 2 }
if (-not (Test-Path (Join-Path $R7 'work\blendcache_K2_006A01_greybox_g1_flail'))) { Write-Output 'PREFLIGHT_BLOCKED_R7_CACHE'; exit 2 }
Write-Output 'PREFLIGHT_OK'
exit 0
