$ErrorActionPreference='Continue'
$stdout='C:\Users\Administrator\koa_18149u01\logs\blender_track2_A_stdout.log'
$gblog='C:\Users\Administrator\koa_18149u01\logs\blender_track2.log'
$frames='C:\Users\Administrator\koa_18149u01\track2\greybox_A\frames'
Write-Host ('stdout_bytes=' + (Get-Item $stdout -ErrorAction SilentlyContinue).Length)
Get-Content $stdout -Tail 20 -ErrorAction SilentlyContinue
Write-Host '--- log ---'
Get-Content $gblog -ErrorAction SilentlyContinue
Write-Host '--- frames ---'
if(Test-Path $frames){ Write-Host ('frame_png_count=' + (Get-ChildItem $frames -Filter '*.png').Count) } else { Write-Host 'no frames' }
Get-Process | Where-Object { $_.ProcessName -match 'blender' } | ForEach-Object { Write-Host ('blender pid=' + $_.Id) }
Get-Content 'C:\Users\Administrator\koa_18149u01\logs\run_blender_wrap.log' -Tail 10
