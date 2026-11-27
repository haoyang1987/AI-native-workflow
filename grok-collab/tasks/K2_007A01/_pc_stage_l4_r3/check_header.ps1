# One-shot header / lock inspect for 007 L4. Does not wait or start anything.
$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r3'
Write-Output '=== HEADER_L4 ==='
if (Test-Path "$W\logs\HEADER_L4.txt") { Get-Content "$W\logs\HEADER_L4.txt" -Raw } else { 'NO_HEADER_YET' }
Write-Output '=== RUNNING.lock ==='
if (Test-Path "$W\RUNNING.lock") { Get-Content "$W\RUNNING.lock" -Raw } else { 'NO_LOCK' }
Write-Output '=== runner_launch ==='
if (Test-Path "$W\logs\runner_launch.txt") { Get-Content "$W\logs\runner_launch.txt" -Raw } else { 'NO_LAUNCH' }
Write-Output '=== stdout tail ==='
if (Test-Path "$W\logs\runner_stdout.log") { Get-Content "$W\logs\runner_stdout.log" -Tail 80 }
