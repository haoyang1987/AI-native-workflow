# Start G3_PHYS_G5 only if W has no lock and no Blender (desktop needed for ffplay). No MCP needed; port 9876 may be free or not — we do not start a host. Do not kill leftovers.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys'
if (Test-Path "$W\RUNNING.lock") { Write-Output 'LOCK_EXISTS_G3_PHYS_G5'; exit 1 }
$bl = Get-CimInstance Win32_Process -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'blender' }
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0} - not launching (desktop needed for G5 playback)' -f $_.ProcessId) }; exit 1 }
Write-Output 'NO_LOCK_NO_BLENDER'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$W\_runner\launch.ps1"
exit $LASTEXITCODE
