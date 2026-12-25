$v4='D:\orca\playable-studio\ue_koa_19136_truck_final_v4_20261225'
Move-Item -LiteralPath 'C:\Users\Administrator\Temp\ref_019_issue.png' -Destination "$v4\ref_019_issue.png"
Get-Item "$v4\ref_019_issue.png" | Select-Object FullName,Length | Format-List | Out-String
(Get-FileHash "$v4\ref_019_issue.png" -Algorithm SHA256).Hash
'temp still exists: ' + (Test-Path 'C:\Users\Administrator\Temp\ref_019_issue.png')
Get-ChildItem "$v4\refs\final_v3_run","$v4\refs\final_v3_review" | Select-Object Name,Length | Format-Table -Auto | Out-String
Get-Content "$v4\TASK_ID.txt"
Test-Path "$v4\work\Stage\Content\Layout19136\LS_Truck_Final_V3.uasset"
Test-Path "$v4\work\Stage\Content\Layout19136\L_Truck_Final_V3.umap"
