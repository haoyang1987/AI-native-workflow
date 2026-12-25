$ErrorActionPreference='Continue'
$v3='D:\orca\playable-studio\ue_koa_19136_truck_final_v3_20261225'
foreach ($x in @('TASK_ID.txt','_robocopy_stage.log','_robocopy_work.log','_robocopy_refs.log','_robocopy_review.log','RUNNING.lock')) { "== $x"; Get-Content (Join-Path $v3 $x) -Encoding UTF8 | Select-Object -First 40 }
'== stage size'
$st = Join-Path $v3 'work\Stage'
Get-ChildItem $st | Select-Object Name | Format-Table -Auto | Out-String
'{0:N1} MB stage' -f ((Get-ChildItem $st -Recurse -File -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum/1MB)
'{0:N1} MB v3 total' -f ((Get-ChildItem $v3 -Recurse -File -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum/1MB)
Get-PSDrive D | Select-Object Used,Free | Format-Table -Auto | Out-String
'== frames'; Get-ChildItem (Join-Path $v3 'work\frames_final_v3') | Select-Object Name | Format-Table -Auto | Out-String
'== scripts_final_v3'; Get-ChildItem (Join-Path $v3 'work\scripts_final_v3') | Select-Object Name,Length | Format-Table -Auto | Out-String
'== config notify'; Select-String -Path 'C:\Users\Administrator\.codex\config.toml' -Pattern 'notify' | ForEach-Object { $_.Line }
