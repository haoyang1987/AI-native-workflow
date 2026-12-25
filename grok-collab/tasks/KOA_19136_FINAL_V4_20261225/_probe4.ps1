$v3='D:\orca\playable-studio\ue_koa_19136_truck_final_v3_20261225'
$o='C:\Users\Administrator\Temp\v4prep'
New-Item -ItemType Directory -Force -Path $o | Out-Null
foreach ($x in @('TASK_ID.txt','_robocopy_stage.log','_robocopy_work.log','_robocopy_refs.log','_robocopy_review.log','REPORT_final_v3.md','review\EXIT.txt','BRIEF.md')) { Copy-Item -LiteralPath (Join-Path $v3 $x) -Destination (Join-Path $o ($x -replace '\\','_')) -Force }
Get-ChildItem $o | Select-Object Name,Length | Format-Table -Auto | Out-String
'== stage dirs'; Get-ChildItem (Join-Path $v3 'work\Stage') | Select-Object Name,Mode | Format-Table -Auto | Out-String
'== sizes'
foreach ($d in @('work\Stage','work\frames_final_v3','work\LiveCache','work\LocalUser','work\ShaderWork','work\Temp','review','refs')) { $p=Join-Path $v3 $d; '{0,10:N1} MB {1}' -f ((Get-ChildItem $p -Recurse -File -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum/1MB), $d }
Get-PSDrive D | Select-Object @{n='FreeGB';e={[math]::Round($_.Free/1GB,1)}} | Format-Table | Out-String
'== frames'; Get-ChildItem (Join-Path $v3 'work\frames_final_v3') | Select-Object Name | Format-Table -Auto | Out-String
