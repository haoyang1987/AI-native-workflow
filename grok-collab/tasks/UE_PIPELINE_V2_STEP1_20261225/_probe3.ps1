$ErrorActionPreference='Continue'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
'NOW: ' + (Get-Date -Format o)
'== original mp4'
Get-ChildItem D:\orca\playable-studio -Recurse -Filter '*19136*original*' -ErrorAction SilentlyContinue | Select-Object FullName,Length | Format-Table -Auto | Out-String -Width 300
Get-ChildItem D:\ -Recurse -Filter 'KOA_19136U01_916_original*' -ErrorAction SilentlyContinue -Depth 6 | Select-Object FullName,Length | Format-Table -Auto | Out-String -Width 300
'== dirs'
Get-ChildItem D:\orca\playable-studio -Directory | Select-Object Name | Format-Table -Auto | Out-String -Width 200
'== gemini cli'
foreach ($c in @('gemini','agy')) { $g = Get-Command $c -ErrorAction SilentlyContinue; "$c : $($g.Source)" }
Get-ChildItem C:\Users\Administrator\.local\bin -ErrorAction SilentlyContinue | Select-Object Name | Format-Table | Out-String
'== python'
python --version
python -c "import cv2, numpy; print('cv2', cv2.__version__)"
ffmpeg -version 2>&1 | Select-Object -First 1
'== v1 review gemini traces'
Get-ChildItem D:\orca\playable-studio\ue_koa_19136_truck_final_v1_20261225 -Recurse -File -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'gemini|ai_review' } | Select-Object -First 20 FullName | Format-Table -Auto | Out-String -Width 300
