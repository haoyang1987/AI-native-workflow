$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
Write-Output '=== runner_launch ==='
if (Test-Path "$W\logs\runner_launch.txt") { Get-Content "$W\logs\runner_launch.txt" -Raw }
Write-Output '=== RUNNING.lock ==='
if (Test-Path "$W\RUNNING.lock") { Get-Content "$W\RUNNING.lock" -Raw } else { 'NO_LOCK' }
Write-Output '=== HEADER_G1_PHYS_G5 ==='
if (Test-Path "$W\logs\HEADER_G1_PHYS_G5.txt") { Get-Content "$W\logs\HEADER_G1_PHYS_G5.txt" -Raw } else { 'NO_HEADER_YET' }
Write-Output '=== stdout tail ==='
if (Test-Path "$W\logs\runner_stdout.log") { Get-Content "$W\logs\runner_stdout.log" -Tail 50 }
