$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
Write-Output '=== runner_launch ==='
if (Test-Path "$W\logs\runner_launch.txt") { Get-Content "$W\logs\runner_launch.txt" -Raw } else { 'MISSING runner_launch.txt' }
Write-Output '=== logs ==='
Get-ChildItem "$W\logs" -ErrorAction SilentlyContinue | ForEach-Object { $_.Name + ' ' + $_.Length + ' ' + $_.LastWriteTime.ToString('s') }
Write-Output '=== RUNNING.lock ==='
if (Test-Path "$W\RUNNING.lock") { Get-Content "$W\RUNNING.lock" -Raw } else { 'NO_LOCK' }
Write-Output '=== HEADER ==='
if (Test-Path "$W\logs\HEADER_L2.txt") { Get-Content "$W\logs\HEADER_L2.txt" -Raw } else { 'NO_HEADER' }
Write-Output '=== PRE.out ==='
if (Test-Path "$W\logs\PRE.out.log") { Get-Content "$W\logs\PRE.out.log" -Raw } else { 'NO_PRE' }
Write-Output '=== exec log ==='
if (Test-Path "$W\logs\codex_L2_exec.log") { Get-Content "$W\logs\codex_L2_exec.log" -Raw } else { 'NO_exec' }
Write-Output '=== process 6312 ==='
$p = Get-Process -Id 6312 -ErrorAction SilentlyContinue
if ($p) { 'ALIVE name=' + $p.ProcessName + ' start=' + $p.StartTime.ToString('s') } else { 'PID 6312 NOT FOUND' }
$tcp = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue | Select-Object -First 4
if ($tcp) { $tcp | ForEach-Object { 'PORT9876 state=' + $_.State + ' pid=' + $_.OwningProcess } } else { 'PORT9876_FREE_OR_UNKNOWN' }
$state = Join-Path $W '_mcp\state\host_ready.json'
if (Test-Path $state) { Write-Output '=== host_ready ==='; Get-Content $state -Raw } else { 'NO_HOST_READY' }
