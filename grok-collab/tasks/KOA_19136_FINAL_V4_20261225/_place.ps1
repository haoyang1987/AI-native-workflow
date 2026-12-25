$v4='D:\orca\playable-studio\ue_koa_19136_truck_final_v4_20261225'
foreach ($f in @('BRIEF.md','_prompt.txt','_launch.ps1','_run_codex.ps1')) { Move-Item -LiteralPath "C:\Users\Administrator\Temp\v4_$f" -Destination "$v4\$f" -Force }
Get-ChildItem $v4 -File | Select-Object Name,Length | Format-Table -Auto | Out-String
'UNREAL: ' + @(Get-Process | Where-Object { $_.ProcessName -like 'Unreal*' }).Count
'UELOCK: ' + (Test-Path 'D:\K2_AssetLib\_queue\ue.lock')
'ACTIVE LOCKS:'
foreach ($root in @('D:\orca\playable-studio','D:\K2_AssetLib\_db\_runs')) { Get-ChildItem $root -Directory -ErrorAction SilentlyContinue | ForEach-Object { $f=Join-Path $_.FullName 'RUNNING.lock'; if (Test-Path $f) { try { $j = Get-Content -LiteralPath $f -Raw -Encoding UTF8 | ConvertFrom-Json; $st=$j.state; if (-not $st) { $st=$j.status }; if ($st -in @('running','waiting_ask')) { "$f state=$st task=$($j.task)" } } catch { "$f parse error" } } } }
'notify_exit exists: ' + (Test-Path 'C:\Users\Administrator\.config\codex-dispatch\notify_exit.py')
