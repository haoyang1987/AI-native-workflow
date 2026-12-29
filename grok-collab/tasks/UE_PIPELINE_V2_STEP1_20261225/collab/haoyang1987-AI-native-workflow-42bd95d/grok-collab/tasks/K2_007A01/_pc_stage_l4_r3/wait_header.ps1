# Wait up to 10 minutes for HEADER_L4 only. Does not poll the long layout job after HEADER_OK.
$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r3'
$deadline=(Get-Date).AddMinutes(10)
while ((Get-Date) -lt $deadline) {
  if (Test-Path "$W\logs\HEADER_L4.txt") {
    Write-Output '=== HEADER_L4 ==='
    Get-Content "$W\logs\HEADER_L4.txt" -Raw
    Write-Output '=== RUNNING.lock ==='
    if (Test-Path "$W\RUNNING.lock") { Get-Content "$W\RUNNING.lock" -Raw } else { 'NO_LOCK' }
    Write-Output '=== runner_launch ==='
    if (Test-Path "$W\logs\runner_launch.txt") { Get-Content "$W\logs\runner_launch.txt" -Raw }
    Write-Output '=== stdout tail ==='
    if (Test-Path "$W\logs\runner_stdout.log") { Get-Content "$W\logs\runner_stdout.log" -Tail 80 }
    Write-Output '=== host_ready ==='
    if (Test-Path "$W\_mcp\state\host_ready.json") { Get-Content "$W\_mcp\state\host_ready.json" -Raw } else { 'NO_HOST_READY' }
    Write-Output '=== port 9876 ==='
    $busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
    if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }
    if ((Get-Content "$W\logs\HEADER_L4.txt" -Raw) -match 'HEADER_OK') { Write-Output 'WAIT_HEADER_OK'; exit 0 }
    if ((Get-Content "$W\logs\HEADER_L4.txt" -Raw) -match 'HEADER_MISMATCH') { Write-Output 'WAIT_HEADER_MISMATCH'; exit 2 }
  }
  Start-Sleep -Seconds 10
}
Write-Output 'WAIT_HEADER_TIMEOUT'
if (Test-Path "$W\logs\runner_stdout.log") { Get-Content "$W\logs\runner_stdout.log" -Tail 80 }
if (Test-Path "$W\logs\runner_stderr.log") { Write-Output '=== stderr ==='; Get-Content "$W\logs\runner_stderr.log" -Tail 40 }
if (Test-Path "$W\RUNNING.lock") { Write-Output '=== lock ==='; Get-Content "$W\RUNNING.lock" -Raw }
if (Test-Path "$W\logs\PRE.out.log") { Write-Output '=== PRE out ==='; Get-Content "$W\logs\PRE.out.log" -Tail 40 }
if (Test-Path "$W\logs\PRE.err.log") { Write-Output '=== PRE err ==='; Get-Content "$W\logs\PRE.err.log" -Tail 40 }
if (Test-Path "$W\logs\HEADER_L4.txt") { Write-Output '=== HEADER_L4 (timeout) ==='; Get-Content "$W\logs\HEADER_L4.txt" -Raw }
exit 1
