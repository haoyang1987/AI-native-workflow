# Start G1_PHYS_G5 only if W has no lock, sibling locks are gone, no Blender, and port 9876 is free.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
$others = @(
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\RUNNING.lock'
)
if (Test-Path "$W\RUNNING.lock") { Write-Output 'LOCK_EXISTS_006_PHYS'; exit 1 }
foreach ($p in $others) { if (Test-Path $p) { Write-Output ("LOCK_EXISTS $p - not launching"); exit 1 } }
$lis = Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue
if ($lis) { Write-Output 'PORT_9876_BUSY - not launching (desktop/MCP may still be occupied)'; exit 1 }
$bl = Get-CimInstance Win32_Process -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'blender' }
if ($bl) { Write-Output 'BLENDER_RUNNING - not launching'; exit 1 }
Write-Output 'PORT_FREE_NO_LOCK'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$W\_runner\launch.ps1"
exit $LASTEXITCODE
