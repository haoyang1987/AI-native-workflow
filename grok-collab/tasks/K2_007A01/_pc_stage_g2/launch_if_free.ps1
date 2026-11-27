$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
$G1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$Phys='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
if (Test-Path "$W\RUNNING.lock") { Write-Output 'G2_LOCK_EXISTS'; exit 1 }
if (Test-Path "$G1\RUNNING.lock") { Write-Output 'G1_LOCK_EXISTS'; exit 1 }
if (Test-Path "$Phys\RUNNING.lock") { Write-Output 'PHYS_LOCK_EXISTS'; exit 1 }
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT_BUSY state={0} pid={1}' -f $_.State,$_.OwningProcess) }; exit 3 }
$bl = Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) }; exit 3 }
Write-Output 'PORT_FREE_NO_LOCK'
& powershell -NoProfile -ExecutionPolicy Bypass -File 'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2\_runner\launch.ps1'
exit $LASTEXITCODE
