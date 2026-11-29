param([string]$W='C:\Users\Administrator\k2_replica\K2_007A01_seam_r1')
$state=Join-Path $W '_mcp\state'
New-Item -ItemType File -Force (Join-Path $state 'STOP') | Out-Null
Write-Output "STOP_REQUESTED $state"
