# Start G1_r2 only if W has no lock, 006 PHYS lock is gone, and port 9876 is free.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$W6='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
if (Test-Path "$W\RUNNING.lock") { Write-Output 'LOCK_EXISTS_007'; exit 1 }
if (Test-Path "$W6\RUNNING.lock") { Write-Output 'LOCK_EXISTS_006_PHYS - not launching'; exit 1 }
$lis = Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue
if ($lis) { Write-Output 'PORT_9876_BUSY - not launching (desktop/MCP may still be occupied)'; exit 1 }
Write-Output 'PORT_FREE_NO_LOCK'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$W\_runner\launch.ps1"
exit $LASTEXITCODE
