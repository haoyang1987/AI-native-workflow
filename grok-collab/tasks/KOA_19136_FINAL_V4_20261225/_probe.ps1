$ErrorActionPreference='Continue'
Get-Process | Where-Object { $_.ProcessName -like 'Unreal*' -or $_.ProcessName -like 'codex*' -or $_.ProcessName -like 'powershell*' } | Select-Object Id,ProcessName,StartTime | Format-Table -Auto | Out-String -Width 200
'UELOCK:'
if (Test-Path 'D:\K2_AssetLib\_queue\ue.lock') { Get-Content 'D:\K2_AssetLib\_queue\ue.lock' } else { 'absent' }
'DIRS:'
Get-ChildItem D:\orca\playable-studio -Directory | Where-Object Name -like '*19136*' | Select-Object Name,LastWriteTime | Format-Table -Auto | Out-String -Width 200
'LOCKS:'
foreach ($root in @('D:\orca\playable-studio','D:\K2_AssetLib\_db\_runs')) { Get-ChildItem $root -Directory -ErrorAction SilentlyContinue | ForEach-Object { $f=Join-Path $_.FullName 'RUNNING.lock'; if (Test-Path $f) { $f; Get-Content $f -Raw } } }
'codex exe: ' + (Test-Path 'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin\687af9035ca1144a\codex.exe')
'notify: ' + (Test-Path 'C:\Users\Administrator\.config\codex-dispatch\notify_exit.py')
'TEMP:'; Get-ChildItem C:\Users\Administrator\Temp -ErrorAction SilentlyContinue | Select-Object Name,Length | Format-Table -Auto | Out-String
