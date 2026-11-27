$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_g1_flail_cache_cause_r1'
Write-Output '=== runner_launch ==='
if (Test-Path "$W\logs\runner_launch.txt") { Get-Content "$W\logs\runner_launch.txt" -Raw }
Write-Output '=== RUNNING.lock ==='
if (Test-Path "$W\RUNNING.lock") { Get-Content "$W\RUNNING.lock" -Raw } else { 'NO_LOCK' }
Write-Output '=== HEADER_CACHE_CAUSE_r1 ==='
if (Test-Path "$W\logs\HEADER_CACHE_CAUSE_r1.txt") { Get-Content "$W\logs\HEADER_CACHE_CAUSE_r1.txt" -Raw } else { 'NO_HEADER_YET' }
Write-Output '=== stdout tail ==='
if (Test-Path "$W\logs\runner_stdout.log") { Get-Content "$W\logs\runner_stdout.log" -Tail 50 }
Write-Output '=== unexpected host? ==='
if (Test-Path "$W\_mcp\state\host_ready.json") { Write-Output 'UNEXPECTED_HOST_READY' } else { 'NO_HOST_READY_EXPECTED' }
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} pid={1}' -f $_.State,$_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }
