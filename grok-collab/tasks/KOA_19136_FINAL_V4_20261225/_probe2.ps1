$ErrorActionPreference='Continue'
'UNREAL:'; @(Get-Process | Where-Object { $_.ProcessName -like 'Unreal*' }) | Select-Object Id,ProcessName,StartTime | Format-Table -Auto | Out-String
'UELOCK: ' + (Test-Path 'D:\K2_AssetLib\_queue\ue.lock')
'ACTIVE LOCKS:'
foreach ($root in @('D:\orca\playable-studio','D:\K2_AssetLib\_db\_runs')) { Get-ChildItem $root -Directory -ErrorAction SilentlyContinue | ForEach-Object { $f=Join-Path $_.FullName 'RUNNING.lock'; if (Test-Path $f) { try { $j = Get-Content -LiteralPath $f -Raw -Encoding UTF8 | ConvertFrom-Json; $st=$j.state; if (-not $st) { $st=$j.status }; if ($st -in @('running','waiting_ask')) { "$f state=$st task=$($j.task) runner=$($j.runner_pid) codex=$($j.codex_pid) hb=$($j.heartbeat)" } } catch { "$f parse error" } } } }
'3SIZES:'
Get-ChildItem 'D:\orca\playable-studio\ue_koa_19136_truck_v1_3sizes_20261225' | Select-Object Name,Length,LastWriteTime | Format-Table -Auto | Out-String -Width 200
foreach ($x in @('_exec_start.txt','_exec_exit.txt','_notify.txt','_ue_lock_release.txt','RUNNING.lock','review\EXIT.txt')) { $p = Join-Path 'D:\orca\playable-studio\ue_koa_19136_truck_v1_3sizes_20261225' $x; if (Test-Path $p) { "== $x"; Get-Content $p -Encoding UTF8 } }
'V3 DIR:'
Get-ChildItem 'D:\orca\playable-studio\ue_koa_19136_truck_final_v3_20261225' | Select-Object Name,Length,LastWriteTime | Format-Table -Auto | Out-String -Width 200
Get-ChildItem 'D:\orca\playable-studio\ue_koa_19136_truck_final_v3_20261225\review' | Select-Object Name,Length,LastWriteTime | Format-Table -Auto | Out-String -Width 200
'V3 work:'; Get-ChildItem 'D:\orca\playable-studio\ue_koa_19136_truck_final_v3_20261225\work' -Directory | Select-Object Name | Format-Table -Auto | Out-String
'V3 refs:'; Get-ChildItem 'D:\orca\playable-studio\ue_koa_19136_truck_final_v3_20261225\refs' | Select-Object Name | Format-Table -Auto | Out-String
'V4 exists: ' + (Test-Path 'D:\orca\playable-studio\ue_koa_19136_truck_final_v4_20261225')
'CODEX CMDLINES today:'
Get-CimInstance Win32_Process | Where-Object { $_.Name -like 'codex*' -or $_.Name -like 'powershell*' } | Where-Object { $_.CreationDate -gt (Get-Date).Date } | Select-Object ProcessId,ParentProcessId,Name,CreationDate,CommandLine | Format-List | Out-String -Width 300
