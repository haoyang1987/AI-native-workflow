$ErrorActionPreference='Continue'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
Start-Sleep -Seconds 40
$d='D:\orca\playable-studio\ue_pipeline_v2_20261225'
'NOW: ' + (Get-Date -Format o)
'runner alive: ' + [bool](Get-Process -Id 27280 -ErrorAction SilentlyContinue)
foreach ($x in @('_exec_start.txt','RUNNING.lock')) { "== $x"; if (Test-Path "$d\$x") { Get-Content "$d\$x" -Encoding UTF8 } else { 'missing' } }
'CHILDREN of runner:'
Get-CimInstance Win32_Process | Where-Object { $_.ParentProcessId -eq 27280 } | Select-Object ProcessId,ParentProcessId,Name,CreationDate,CommandLine | Format-List | Out-String -Width 400
'UNREAL count: ' + @(Get-Process | Where-Object { $_.ProcessName -like 'Unreal*' }).Count
'UELOCK: ' + (Test-Path 'D:\K2_AssetLib\_queue\ue.lock')
'notify in runner:'; Select-String -Path "$d\_run_codex.ps1" -Pattern 'notify_exit' | ForEach-Object { $_.Line.Trim() }
'== _exec.err tail'; if (Test-Path "$d\_exec.err") { Get-Content "$d\_exec.err" -Encoding UTF8 -Tail 30 }
'== _exec.log head'; if (Test-Path "$d\_exec.log") { Get-Content "$d\_exec.log" -Encoding UTF8 -TotalCount 15 }
'ACTIVE LOCKS:'
foreach ($root in @('D:\orca\playable-studio')) { Get-ChildItem $root -Directory -ErrorAction SilentlyContinue | ForEach-Object { $f=Join-Path $_.FullName 'RUNNING.lock'; if (Test-Path $f) { try { $j = Get-Content -LiteralPath $f -Raw -Encoding UTF8 | ConvertFrom-Json; $st=$j.state; if (-not $st) { $st=$j.status }; if ($st -in @('running','waiting_ask')) { "$f state=$st task=$($j.task)" } } catch { } } } }
