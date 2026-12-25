$ErrorActionPreference='Continue'
'NOW: ' + (Get-Date -Format o)
foreach ($id in @(43776,54072,54728,5136)) { $p = Get-Process -Id $id -ErrorAction SilentlyContinue; if ($p) { "$id $($p.ProcessName) cpu=$($p.CPU) start=$($p.StartTime)" } else { "$id gone" } }
foreach ($d in @('final_12_plaid_upgrade_20261216','final_12_chest_second_20261216')) { $f="D:\orca\playable-studio\$d\RUNNING.lock"; "== $d"; if (Test-Path $f) { Get-Content $f -Encoding UTF8 } else { 'no lock' }; Get-ChildItem "D:\orca\playable-studio\$d" -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 3 Name,LastWriteTime | Format-Table -Auto | Out-String }
'== V4'
$v4='D:\orca\playable-studio\ue_koa_19136_truck_final_v4_20261225'
foreach ($x in @('_exec_exit.txt','_notify.txt','review\EXIT.txt')) { "-- $x"; if (Test-Path "$v4\$x") { Get-Content "$v4\$x" -Encoding UTF8 -TotalCount 15 } }
'== cpu sample'
$a = Get-Process | Where-Object { $_.ProcessName -match 'codex|Unreal' } | Select-Object Id,ProcessName,CPU
Start-Sleep 5
$b = Get-Process | Where-Object { $_.ProcessName -match 'codex|Unreal' } | Select-Object Id,ProcessName,CPU
foreach ($x in $b) { $o = $a | Where-Object { $_.Id -eq $x.Id }; "{0} {1} cpu_delta5s={2}" -f $x.Id,$x.ProcessName,([math]::Round($x.CPU - $o.CPU,2)) }
'== inputs'
Get-ChildItem D:\orca\playable-studio -Recurse -Filter 'KOA_19136U01_916_original.mp4' -ErrorAction SilentlyContinue | Select-Object FullName,Length | Format-Table -Auto | Out-String -Width 300
Get-ChildItem D:\orca\playable-studio -Directory | Where-Object { $_.Name -match 'final06|19431|12_|chest|town|末日' } | Select-Object Name | Format-Table -Auto | Out-String
'== gemini cli'
foreach ($c in @('gemini','agy')) { $g = Get-Command $c -ErrorAction SilentlyContinue; "$c : $($g.Source)" }
Get-ChildItem C:\Users\Administrator\.local\bin -ErrorAction SilentlyContinue | Select-Object Name | Format-Table | Out-String
'== python'
python --version
python -c "import cv2, numpy; print('cv2', cv2.__version__)"
ffmpeg -version 2>&1 | Select-Object -First 1
