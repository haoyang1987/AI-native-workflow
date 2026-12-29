$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
Write-Output '=== runner_launch ==='
if (Test-Path "$W\logs\runner_launch.txt") { Get-Content "$W\logs\runner_launch.txt" -Raw } else { 'MISSING runner_launch.txt' }
Write-Output '=== logs dir ==='
Get-ChildItem "$W\logs" -ErrorAction SilentlyContinue | ForEach-Object { $_.Name + ' ' + $_.Length + ' ' + $_.LastWriteTime.ToString('s') }
Write-Output '=== RUNNING.lock ==='
if (Test-Path "$W\RUNNING.lock") { Get-Content "$W\RUNNING.lock" -Raw } else { 'NO_LOCK' }
Write-Output '=== host_ready ==='
$hr=Join-Path $W '_mcp\state\host_ready.json'
if (Test-Path $hr) { Get-Content $hr -Raw } else { 'NO_HOST_READY' }
Write-Output '=== HEADER ==='
$hf=Get-ChildItem "$W\logs" -Filter 'HEADER_*' -ErrorAction SilentlyContinue | Select-Object -First 1
if ($hf) { Get-Content $hf.FullName -Raw } else { 'NO_HEADER' }
Write-Output '=== runner stdout/err tail ==='
if (Test-Path "$W\logs\runner_stdout.log") { Write-Output '--- stdout ---'; Get-Content "$W\logs\runner_stdout.log" -Tail 80 } else { 'NO stdout' }
if (Test-Path "$W\logs\runner_stderr.log") { Write-Output '--- stderr ---'; Get-Content "$W\logs\runner_stderr.log" -Tail 40 } else { 'NO stderr' }
$tcp = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue | Select-Object -First 5
if ($tcp) { $tcp | ForEach-Object { 'PORT9876 state=' + $_.State + ' addr=' + $_.LocalAddress + ' pid=' + $_.OwningProcess } } else { 'PORT9876_FREE_OR_UNKNOWN' }
