Start-Sleep -Seconds 25
$v4='D:\orca\playable-studio\ue_koa_19136_truck_final_v4_20261225'
'NOW: ' + (Get-Date -Format o)
foreach ($x in @('_exec_start.txt','RUNNING.lock')) { "== $x"; if (Test-Path "$v4\$x") { Get-Content "$v4\$x" -Encoding UTF8 } else { 'missing' } }
'PROCS:'
Get-CimInstance Win32_Process | Where-Object { $_.ProcessId -eq 39068 -or $_.ParentProcessId -eq 39068 -or $_.Name -like 'Unreal*' } | Select-Object ProcessId,ParentProcessId,Name,CreationDate,CommandLine | Format-List | Out-String -Width 300
'UELOCK: ' + (Test-Path 'D:\K2_AssetLib\_queue\ue.lock')
if (Test-Path 'D:\K2_AssetLib\_queue\ue.lock') { Get-Content 'D:\K2_AssetLib\_queue\ue.lock' }
'== _exec.err head'
if (Test-Path "$v4\_exec.err") { Get-Content "$v4\_exec.err" -Encoding UTF8 -TotalCount 40 }
'== _exec.log'
if (Test-Path "$v4\_exec.log") { Get-Content "$v4\_exec.log" -Encoding UTF8 -TotalCount 20 }
