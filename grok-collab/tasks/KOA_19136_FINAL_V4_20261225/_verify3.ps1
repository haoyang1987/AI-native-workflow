$v4='D:\orca\playable-studio\ue_koa_19136_truck_final_v4_20261225'
'NOW: ' + (Get-Date -Format o)
'runner alive: ' + [bool](Get-Process -Id 39068 -ErrorAction SilentlyContinue)
'codex alive: ' + [bool](Get-Process -Id 67736 -ErrorAction SilentlyContinue)
Get-Content "$v4\RUNNING.lock" -Encoding UTF8
'UNREAL:'; Get-Process | Where-Object { $_.ProcessName -like 'Unreal*' } | Select-Object Id,ProcessName,StartTime | Format-Table -Auto | Out-String
'UELOCK: ' + (Test-Path 'D:\K2_AssetLib\_queue\ue.lock')
if (Test-Path 'D:\K2_AssetLib\_queue\ue.lock') { Get-Content 'D:\K2_AssetLib\_queue\ue.lock' }
'exit file: ' + (Test-Path "$v4\review\EXIT.txt")
