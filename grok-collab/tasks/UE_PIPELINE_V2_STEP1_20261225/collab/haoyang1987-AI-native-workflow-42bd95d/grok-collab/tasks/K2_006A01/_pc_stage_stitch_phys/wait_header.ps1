$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_stitch_phys'
$deadline=(Get-Date).AddMinutes(10)
while ((Get-Date) -lt $deadline) {
  if (Test-Path "$W\logs\HEADER_STITCH.txt") {
    Write-Output '=== HEADER_STITCH ==='
    Get-Content "$W\logs\HEADER_STITCH.txt" -Raw
    Write-Output '=== RUNNING.lock ==='
    if (Test-Path "$W\RUNNING.lock") { Get-Content "$W\RUNNING.lock" -Raw } else { 'NO_LOCK' }
    Write-Output '=== runner_launch ==='
    if (Test-Path "$W\logs\runner_launch.txt") { Get-Content "$W\logs\runner_launch.txt" -Raw }
    Write-Output '=== stdout tail ==='
    if (Test-Path "$W\logs\runner_stdout.log") { Get-Content "$W\logs\runner_stdout.log" -Tail 80 }
    if ((Get-Content "$W\logs\HEADER_STITCH.txt" -Raw) -match 'HEADER_OK') { Write-Output 'WAIT_HEADER_OK'; exit 0 }
  }
  Start-Sleep -Seconds 8
}
Write-Output 'WAIT_HEADER_TIMEOUT'
if (Test-Path "$W\logs\runner_stdout.log") { Get-Content "$W\logs\runner_stdout.log" -Tail 80 }
if (Test-Path "$W\logs\runner_stderr.log") { Write-Output '=== stderr ==='; Get-Content "$W\logs\runner_stderr.log" -Tail 40 }
if (Test-Path "$W\logs\PRE.out.log") { Write-Output '=== PRE ==='; Get-Content "$W\logs\PRE.out.log" -Tail 40 }
if (Test-Path "$W\RUNNING.lock") { Write-Output '=== lock ==='; Get-Content "$W\RUNNING.lock" -Raw }
if (Test-Path "$W\logs\HEADER_STITCH.txt") { Write-Output '=== HEADER_STITCH (timeout) ==='; Get-Content "$W\logs\HEADER_STITCH.txt" -Raw }
if (Test-Path "$W\logs\codex_STITCH_try.log") { Write-Output '=== try log head ==='; Get-Content "$W\logs\codex_STITCH_try.log" -TotalCount 80 }
exit 1
