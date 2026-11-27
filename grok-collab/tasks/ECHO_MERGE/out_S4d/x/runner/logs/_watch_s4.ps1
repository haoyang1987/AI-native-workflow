$base='C:\Users\Admin\Documents\Codex\echo_merge'
Write-Output '=== PROCESSES ==='
foreach($id in 20900,3984){
  try { $p=Get-Process -Id $id -ErrorAction Stop; Write-Output ("PID {0} ALIVE name={1}" -f $id,$p.ProcessName) }
  catch { Write-Output ("PID {0} DEAD" -f $id) }
}
Write-Output '=== PC LOCK ==='
$lock=Join-Path $base 'RUNNING.lock'
if(Test-Path $lock){ Get-Content $lock -Encoding UTF8 } else { Write-Output 'NO_PC_LOCK' }
Write-Output '=== EXIT CODEX ==='
$ef=Join-Path $base 'EXIT_ECHO_MERGE_S4.flag'
if(Test-Path $ef){ Get-Content $ef -Encoding UTF8 -TotalCount 8; Write-Output 'EXIT_CODEX_EXISTS' } else { Write-Output 'EXIT_CODEX_NONE' }
Write-Output '=== EXIT RUNNER ==='
$rf=Join-Path $base 'runner\EXIT_runner_echo_S4.flag'
if(Test-Path $rf){ Get-Content $rf -Encoding UTF8 -TotalCount 8; Write-Output 'EXIT_RUNNER_EXISTS' } else { Write-Output 'EXIT_RUNNER_NONE' }
Write-Output '=== RUNNER LOG TAIL ==='
$log=Join-Path $base 'runner\logs\echo_S4.runner.log'
if(Test-Path $log){ Get-Content $log -Tail 40 -Encoding UTF8 } else { Write-Output 'NO_RUNNER_LOG' }
Write-Output '=== NOW ==='
Get-Date -Format 'yyyy-MM-ddTHH:mm:ssK'
