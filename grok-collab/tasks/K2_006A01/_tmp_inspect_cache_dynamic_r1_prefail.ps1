$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726'
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'))
Write-Output '=== LOCK ==='
if (Test-Path "$W\RUNNING.lock") { Get-Content "$W\RUNNING.lock" -Raw } else { 'NO_LOCK' }
Write-Output '=== STDOUT ==='
if (Test-Path "$W\logs\runner_stdout.log") { Get-Content "$W\logs\runner_stdout.log" -Raw }
Write-Output '=== STDERR ==='
if (Test-Path "$W\logs\runner_stderr.log") { Get-Content "$W\logs\runner_stderr.log" -Raw } else { 'NO_STDERR' }
Write-Output '=== DONE FLAG ==='
Get-ChildItem "$W\logs" -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ($_.Name + ' ' + $_.Length) }
Get-ChildItem "$W\logs\RUNNER*" -ErrorAction SilentlyContinue | ForEach-Object { Write-Output '---'; Write-Output $_.FullName; Get-Content $_.FullName -Raw }
Write-Output '=== PIDS 34996 and children (no kill) ==='
$ids=@(34996,20640,36816)
foreach ($id in $ids) {
  $p=Get-CimInstance Win32_Process -Filter ("ProcessId=" + $id) -ErrorAction SilentlyContinue
  if ($p) { Write-Output ('ALIVE pid={0} name={1} ppid={2} cmd={3}' -f $id,$p.Name,$p.ParentProcessId,$p.CommandLine) } else { Write-Output ('DEAD pid={0}' -f $id) }
}
$all=Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name,CommandLine
$hit=$false
foreach ($p in $all) {
  $cl=[string]$p.CommandLine
  if ($cl -match '_tmp_inspect_cache_dynamic') { continue }
  if ($cl -match 'cache_dynamic_r1' -or $cl -match 'CACHE_DYNAMIC') {
    Write-Output ('TASK_PROC pid={0} ppid={1} name={2} cmd={3}' -f $p.ProcessId,$p.ParentProcessId,$p.Name,$cl)
    $hit=$true
  }
}
if (-not $hit) { Write-Output 'NO_SAME_TASK_LIVE_PROC' }
$bl=Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER pid={0}' -f $_.Id) } } else { Write-Output 'NO_BLENDER' }
$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { Write-Output 'PORT_BUSY' } else { Write-Output 'PORT9876_FREE' }
