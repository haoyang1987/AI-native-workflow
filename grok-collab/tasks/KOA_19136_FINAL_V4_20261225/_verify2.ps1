Start-Sleep -Seconds 60
$v4='D:\orca\playable-studio\ue_koa_19136_truck_final_v4_20261225'
'NOW: ' + (Get-Date -Format o)
'runner alive: ' + [bool](Get-Process -Id 39068 -ErrorAction SilentlyContinue)
'codex alive: ' + [bool](Get-Process -Id 67736 -ErrorAction SilentlyContinue)
Get-Content "$v4\RUNNING.lock" -Encoding UTF8
'UNREAL:'; Get-Process | Where-Object { $_.ProcessName -like 'Unreal*' } | Select-Object Id,ProcessName,StartTime | Format-Table -Auto | Out-String
'UELOCK: ' + (Test-Path 'D:\K2_AssetLib\_queue\ue.lock')
if (Test-Path 'D:\K2_AssetLib\_queue\ue.lock') { Get-Content 'D:\K2_AssetLib\_queue\ue.lock' }
'ref: ' + (Test-Path "$v4\ref_019_issue.png")
'notify in runner:'; Select-String -Path "$v4\_run_codex.ps1" -Pattern 'notify_exit' | ForEach-Object { $_.Line }
'err tail:'; Get-Content "$v4\_exec.err" -Encoding UTF8 -Tail 25
'V3 mtime: ' + (Get-Item 'D:\orca\playable-studio\ue_koa_19136_truck_final_v3_20261225').LastWriteTime
