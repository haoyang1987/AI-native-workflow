# Graceful stop via STOP file (never kills). Reports if host still alive after 30s.
param([string]$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2')
$state=Join-Path $W '_mcp\state'
if (-not (Test-Path "$state\host_ready.json")) { Write-Output 'NO_HOST'; exit 0 }
$r = Get-Content "$state\host_ready.json" -Raw | ConvertFrom-Json
New-Item "$state\STOP" -ItemType File -Force | Out-Null
for($i=0;$i -lt 60;$i++){ if(-not (Get-Process -Id $r.pid -ErrorAction SilentlyContinue)){ Write-Output "HOST_STOPPED pid=$($r.pid)"; exit 0 }; Start-Sleep -Milliseconds 500 }
Write-Output "HOST_STILL_ALIVE pid=$($r.pid) (not killed; report)"; exit 1
