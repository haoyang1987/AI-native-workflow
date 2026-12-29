$ErrorActionPreference='Continue'
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT_BUSY state={0} pid={1}' -f $_.State,$_.OwningProcess) }; exit 3 }
$bl = Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) }; exit 3 }
Write-Output 'PORT_FREE_NO_BLENDER_DYNAMIC_LAUNCH'
& powershell -NoProfile -ExecutionPolicy Bypass -File 'C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726\_runner\launch.ps1'
exit $LASTEXITCODE
