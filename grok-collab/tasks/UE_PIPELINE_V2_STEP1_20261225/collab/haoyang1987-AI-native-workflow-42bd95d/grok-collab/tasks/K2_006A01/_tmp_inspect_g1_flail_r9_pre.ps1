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
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9'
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

$R8='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
$expB='e9e717bd8b35231f536c25387e13265c94fa780d7432833a923801a47432be68'
$expE='ae6f6fee89386e4397287704ca294024efc3d262401f33a7478ecea815396b94'
$expV='946cacbc3e7152ca11bf80e02db108efede797d4cbdd79cad1e384b332889314'
$expA='09949375e7176f492c21ae2532fd232e4772dcb7899e9d3fb5321cb1f96f5399'
$expR7e='036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce'
$r8b=Join-Path $R8 'work\K2_006A01_greybox_g1_flail.blend'
$r8e=Join-Path $R8 'EXIT_G1_FLAIL_r8.json'
$r8v=Join-Path $R8 'EXIT_G1_FLAIL_r8.validation.json'
$r8a=Join-Path $R8 'ASK_G1_FLAIL_r8.json'
$gotb=Get-Sha256 $r8b; Write-Output ('R8_BLEND {0} {1}' -f ($(if($gotb-eq$expB){'OK'}else{'MISMATCH'}), $gotb))
$gote=Get-Sha256 $r8e; Write-Output ('R8_EXIT {0} {1}' -f ($(if($gote-eq$expE){'OK'}else{'MISMATCH'}), $gote))
$gotv=Get-Sha256 $r8v; Write-Output ('R8_VAL {0} {1}' -f ($(if($gotv-eq$expV){'OK'}else{'MISMATCH'}), $gotv))
$gota=Get-Sha256 $r8a; Write-Output ('R8_ASK {0} {1}' -f ($(if($gota-eq$expA){'OK'}else{'MISMATCH'}), $gota))
$r7e=Get-Sha256 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7\EXIT_G1_FLAIL_r7.json'
Write-Output ('R7_EXIT {0} {1}' -f ($(if($r7e-eq$expR7e){'OK'}else{'MISMATCH'}), $r7e))
Write-Output ('R8_C18 {0}' -f (Test-Path (Join-Path $R8 'work\assets\C18')))
Write-Output ('R8_CACHE {0}' -f (Test-Path (Join-Path $R8 'work\blendcache_K2_006A01_greybox_g1_flail')))
Write-Output ('R9_W_EXISTS {0}' -f (Test-Path 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9'))
Write-Output ('R9_STAGE_EXISTS {0}' -f (Test-Path 'C:\Users\Administrator\k2_replica\_g1_flail_r9_stage'))
$zip='C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip'
$exe='C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
Write-Output ('BLENDER_EXE {0}' -f (Test-Path $exe))
Write-Output ('ZIP_SHA {0}' -f (Get-Sha256 $zip))
foreach ($id in 20640,36816) {
  $p=Get-Process -Id $id -ErrorAction SilentlyContinue
  if ($p) { Write-Output ('LEFTOVER_ALIVE pid={0} name={1}' -f $id,$p.Name) } else { Write-Output ('LEFTOVER_DEAD pid={0}' -f $id) }
}
# r8 session processes from last header
$r8pids=@(50664,41840,52900,37416,51304)
foreach ($id in $r8pids) {
  $p=Get-Process -Id $id -ErrorAction SilentlyContinue
  if ($p) { Write-Output ('R8_PID_STILL_ALIVE pid={0} name={1}' -f $id,$p.Name) } else { Write-Output ('R8_PID_DEAD pid={0}' -f $id) }
}
if ($live -gt 0) { Write-Output 'PREFLIGHT_BLOCKED_LIVE_LOCK'; exit 3 }
if ($busy) { Write-Output 'PREFLIGHT_BLOCKED_PORT'; exit 3 }
if ($bl) { Write-Output 'PREFLIGHT_BLOCKED_BLENDER'; exit 3 }
if ($gotb -ne $expB -or $gote -ne $expE -or $gotv -ne $expV -or $gota -ne $expA) { Write-Output 'PREFLIGHT_BLOCKED_R8_SHA'; exit 2 }
if ($r7e -ne $expR7e) { Write-Output 'PREFLIGHT_BLOCKED_R7_SHA'; exit 2 }
if (-not (Test-Path (Join-Path $R8 'work\assets\C18'))) { Write-Output 'PREFLIGHT_BLOCKED_R8_C18'; exit 2 }
if (-not (Test-Path (Join-Path $R8 'work\blendcache_K2_006A01_greybox_g1_flail'))) { Write-Output 'PREFLIGHT_BLOCKED_R8_CACHE'; exit 2 }
Write-Output 'PREFLIGHT_OK'
exit 0
