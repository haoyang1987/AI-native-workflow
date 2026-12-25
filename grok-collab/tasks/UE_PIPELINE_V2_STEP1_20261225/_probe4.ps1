$ErrorActionPreference='Continue'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
try {
'NOW: ' + (Get-Date -Format o)
'== original mp4 under playable-studio'
Get-ChildItem D:\orca\playable-studio -Recurse -File -Include '*original*.mp4','*19136*ref*.mp4' -ErrorAction SilentlyContinue | Select-Object FullName,Length | Format-Table -Auto | Out-String -Width 300
'== dirs'
Get-ChildItem D:\orca\playable-studio -Directory | Select-Object Name | Format-Table -Auto | Out-String -Width 200
'== gemini cli'
foreach ($c in @('gemini','agy')) { $g = Get-Command $c -ErrorAction SilentlyContinue; "$c : $($g.Source)" }
Get-ChildItem C:\Users\Administrator\.local\bin -ErrorAction SilentlyContinue | Select-Object Name | Format-Table | Out-String
'== python'
python --version
python -c "import cv2, numpy; print('cv2', cv2.__version__)"
ffmpeg -version 2>&1 | Select-Object -First 1
'== gemini traces'
Get-ChildItem D:\orca\playable-studio -Recurse -File -Include '*gemini*' -ErrorAction SilentlyContinue | Where-Object { $_.FullName -notmatch '\\(Stage|Intermediate|Saved|DerivedDataCache)\\' } | Select-Object -First 40 FullName,LastWriteTime | Format-Table -Auto | Out-String -Width 300
'DONE'
} catch { "ERR: $_" }
