# Start 007 RG2 only if port 9876 is free, no Blender, and sibling locks are absent.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2'
$others = @(
  'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\RUNNING.lock'
)
foreach ($p in $others) { if (Test-Path $p) { Write-Output ("LOCK_EXISTS $p - not launching"); exit 1 } }
$lis = Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue
if ($lis) {
  $lis | ForEach-Object { Write-Output ('PORT_BUSY state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) }
  exit 3
}
$bl = Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) }; exit 3 }
Write-Output 'PORT_FREE_NO_LOCK'
& powershell -NoProfile -ExecutionPolicy Bypass -File 'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2\_runner\launch.ps1'
exit $LASTEXITCODE
