$ErrorActionPreference = 'Continue'
$stdout = 'C:\Users\Administrator\koa_18149u01\logs\blender_B_stdout.log'
$gblog = 'C:\Users\Administrator\koa_18149u01\logs\blender_greybox.log'
$frames = 'C:\Users\Administrator\koa_18149u01\greybox_b\frames'
Write-Host ('stdout_bytes=' + (Get-Item $stdout -ErrorAction SilentlyContinue).Length)
Write-Host '--- stdout tail ---'
Get-Content $stdout -Tail 25 -ErrorAction SilentlyContinue
Write-Host '--- greybox log ---'
Get-Content $gblog -ErrorAction SilentlyContinue
Write-Host '--- frames ---'
if (Test-Path $frames) {
  Write-Host ('frame_png_count=' + (Get-ChildItem $frames -Filter '*.png').Count)
} else { Write-Host 'no frames dir' }
Get-Process | Where-Object { $_.ProcessName -match 'blender' } | ForEach-Object { Write-Host ('blender pid=' + $_.Id) }
Get-Content 'C:\Users\Administrator\koa_18149u01\logs\run_blender_wrap.log' -Tail 8 -ErrorAction SilentlyContinue
