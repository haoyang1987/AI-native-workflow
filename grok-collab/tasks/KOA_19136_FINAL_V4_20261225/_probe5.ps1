$v3='D:\orca\playable-studio\ue_koa_19136_truck_final_v3_20261225'
foreach ($d in @('work\Stage\Saved','work\Stage\Intermediate','work\Stage\DerivedDataCache','work\Stage\Content','work\qc','work\qc\final_v3')) { $p=Join-Path $v3 $d; '{0,10:N1} MB {1}' -f ((Get-ChildItem $p -Recurse -File -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum/1MB), $d }
'work top files:'; Get-ChildItem (Join-Path $v3 'work') -File | Select-Object Name,Length | Format-Table -Auto | Out-String
'qc dirs:'; Get-ChildItem (Join-Path $v3 'work\qc') | Select-Object Name | Format-Table -Auto | Out-String
'Content Layout19136 V3 assets:'; Get-ChildItem (Join-Path $v3 'work\Stage\Content\Layout19136') -File | Where-Object Name -like '*V3*' | Select-Object Name,Length,LastWriteTime | Format-Table -Auto | Out-String -Width 200
'boxing in content:'; Get-ChildItem (Join-Path $v3 'work\Stage\Content') -Directory | Select-Object Name | Format-Table -Auto | Out-String
