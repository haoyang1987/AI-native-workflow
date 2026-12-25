$ErrorActionPreference='Continue'
'NOW: ' + (Get-Date -Format o)
'UNREAL:'; Get-Process | Where-Object { $_.ProcessName -like 'Unreal*' } | Select-Object Id,ProcessName,StartTime | Format-Table -Auto | Out-String
'UELOCK: ' + (Test-Path 'D:\K2_AssetLib\_queue\ue.lock')
if (Test-Path 'D:\K2_AssetLib\_queue\ue.lock') { Get-Content 'D:\K2_AssetLib\_queue\ue.lock' }
'PROCS:'
Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'codex|python|ffmpeg|powershell|robocopy|blender' } | Select-Object ProcessId,ParentProcessId,Name,CreationDate,@{n='cmd';e={ if ($_.CommandLine) { $_.CommandLine.Substring(0,[Math]::Min(220,$_.CommandLine.Length)) } }} | Format-Table -Auto | Out-String -Width 400
'LOCKS:'
foreach ($root in @('D:\orca\playable-studio','D:\K2_AssetLib\_db\_runs')) { Get-ChildItem $root -Directory -ErrorAction SilentlyContinue | ForEach-Object { $f=Join-Path $_.FullName 'RUNNING.lock'; if (Test-Path $f) { try { $j = Get-Content -LiteralPath $f -Raw -Encoding UTF8 | ConvertFrom-Json; $st=$j.state; if (-not $st) { $st=$j.status }; "$f state=$st task=$($j.task) hb=$($j.heartbeat)" } catch { "$f parse error" } } } }
'TARGET exists: ' + (Test-Path 'D:\orca\playable-studio\ue_pipeline_v2_20261225')
Get-ChildItem D:\orca\playable-studio -Directory | Select-Object Name,LastWriteTime | Format-Table -Auto | Out-String -Width 200
'notify: ' + (Test-Path 'C:\Users\Administrator\.config\codex-dispatch\notify_exit.py')
'codex exe: ' + (Test-Path 'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin\687af9035ca1144a\codex.exe')
'TEMP:'; Get-ChildItem C:\Users\Administrator\Temp -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 15 Name,LastWriteTime | Format-Table -Auto | Out-String
