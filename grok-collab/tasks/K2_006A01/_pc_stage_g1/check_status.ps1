$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
Write-Output '=== runner_launch ==='
if (Test-Path "$W\logs\runner_launch.txt") { Get-Content "$W\logs\runner_launch.txt" -Raw } else { 'MISSING runner_launch.txt' }
Write-Output '=== logs dir ==='
Get-ChildItem "$W\logs" -ErrorAction SilentlyContinue | ForEach-Object { $_.Name + ' ' + $_.Length + ' ' + $_.LastWriteTime.ToString('s') }
Write-Output '=== RUNNING.lock ==='
if (Test-Path "$W\RUNNING.lock") { Get-Content "$W\RUNNING.lock" -Raw } else { 'NO_LOCK' }
Write-Output '=== host_ready ==='
if (Test-Path "$W\_mcp\host_ready.json") { Get-Content "$W\_mcp\host_ready.json" -Raw } else { 'NO_HOST_READY' }
Write-Output '=== host.log tail ==='
if (Test-Path "$W\_mcp\host.log") { Get-Content "$W\_mcp\host.log" -Tail 30 } else { 'NO_host.log' }
Write-Output '=== pre log ==='
Get-ChildItem "$W\_mcp","$W\logs" -Filter '*pre*' -ErrorAction SilentlyContinue | ForEach-Object { $_.FullName }
Get-ChildItem "$W\_mcp","$W\logs" -Filter '*.log' -ErrorAction SilentlyContinue | ForEach-Object { $_.Name + ' ' + $_.Length }
Write-Output '=== runner stdout/err tail ==='
if (Test-Path "$W\logs\runner_stdout.log") { Write-Output '--- stdout ---'; Get-Content "$W\logs\runner_stdout.log" -Tail 80 } else { 'NO stdout' }
if (Test-Path "$W\logs\runner_stderr.log") { Write-Output '--- stderr ---'; Get-Content "$W\logs\runner_stderr.log" -Tail 80 } else { 'NO stderr' }
Write-Output '=== process 3044 ==='
$p = Get-Process -Id 3044 -ErrorAction SilentlyContinue
if ($p) { 'ALIVE name=' + $p.ProcessName + ' start=' + $p.StartTime.ToString('s') } else { 'PID 3044 NOT FOUND' }
Write-Output '=== header files ==='
Get-ChildItem "$W\logs" -Filter '*HEADER*' -ErrorAction SilentlyContinue | ForEach-Object { $_.Name }
Get-ChildItem "$W\logs" -Filter '*session*' -ErrorAction SilentlyContinue | ForEach-Object { $_.Name }
# port 9876
$tcp = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue | Select-Object -First 3
if ($tcp) { $tcp | ForEach-Object { 'PORT9876 state=' + $_.State + ' pid=' + $_.OwningProcess } } else { 'PORT9876_FREE_OR_UNKNOWN' }
