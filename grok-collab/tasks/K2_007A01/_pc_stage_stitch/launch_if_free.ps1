# Start 007 STITCH only if this task lock is absent. Do not inspect port 9876 or other Blender jobs.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_stitch'
if (Test-Path "$W\RUNNING.lock") { Write-Output ("LOCK_EXISTS $W\RUNNING.lock - not launching"); exit 1 }
Write-Output 'NO_TASK_LOCK'
& powershell -NoProfile -ExecutionPolicy Bypass -File 'C:\Users\Administrator\k2_replica\K2_007A01_stitch\_runner\launch.ps1'
exit $LASTEXITCODE
