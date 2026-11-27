# Start K2_006A01 STITCH_PHYS only if this task lock is absent. Do not inspect port 9876 or other Blender jobs. Do not kill leftovers.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_stitch_phys'
if (Test-Path "$W\RUNNING.lock") { Write-Output ("LOCK_EXISTS $W\RUNNING.lock - not launching"); exit 1 }
Write-Output 'NO_TASK_LOCK'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$W\_runner\launch.ps1"
exit $LASTEXITCODE
