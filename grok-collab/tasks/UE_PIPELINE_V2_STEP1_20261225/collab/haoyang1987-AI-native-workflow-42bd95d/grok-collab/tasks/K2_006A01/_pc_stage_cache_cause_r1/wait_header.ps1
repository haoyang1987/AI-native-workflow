$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_g1_flail_cache_cause_r1'
$deadline=(Get-Date).AddMinutes(10)
while ((Get-Date) -lt $deadline) {
  if (Test-Path "$W\logs\HEADER_CACHE_CAUSE_r1.txt") {
    Write-Output '=== HEADER_CACHE_CAUSE_r1 ==='
    Get-Content "$W\logs\HEADER_CACHE_CAUSE_r1.txt" -Raw
    Write-Output '=== RUNNING.lock ==='
    if (Test-Path "$W\RUNNING.lock") { Get-Content "$W\RUNNING.lock" -Raw } else { 'NO_LOCK' }
    Write-Output '=== runner_launch ==='
    if (Test-Path "$W\logs\runner_launch.txt") { Get-Content "$W\logs\runner_launch.txt" -Raw }
    Write-Output '=== stdout tail ==='
    if (Test-Path "$W\logs\runner_stdout.log") { Get-Content "$W\logs\runner_stdout.log" -Tail 60 }
    Write-Output '=== unexpected host? ==='
    if (Test-Path "$W\_mcp\state\host_ready.json") { Write-Output 'UNEXPECTED_HOST_READY'; Get-Content "$W\_mcp\state\host_ready.json" -Raw } else { 'NO_HOST_READY_EXPECTED' }
    $busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
    if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }
    $bl=Get-Process -Name blender -ErrorAction SilentlyContinue
    if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) } } else { Write-Output 'NO_BLENDER' }
    if ((Get-Content "$W\logs\HEADER_CACHE_CAUSE_r1.txt" -Raw) -match 'HEADER_OK') { Write-Output 'WAIT_HEADER_OK'; exit 0 }
  }
  Start-Sleep -Seconds 10
}
Write-Output 'WAIT_HEADER_TIMEOUT'
if (Test-Path "$W\logs\runner_stdout.log") { Get-Content "$W\logs\runner_stdout.log" -Tail 80 }
if (Test-Path "$W\logs\runner_stderr.log") { Write-Output '=== stderr ==='; Get-Content "$W\logs\runner_stderr.log" -Tail 40 }
if (Test-Path "$W\RUNNING.lock") { Write-Output '=== lock ==='; Get-Content "$W\RUNNING.lock" -Raw }
exit 1
