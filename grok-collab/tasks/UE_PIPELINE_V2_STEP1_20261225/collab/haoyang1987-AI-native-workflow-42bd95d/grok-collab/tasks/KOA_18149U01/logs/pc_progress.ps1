$ErrorActionPreference = 'Continue'
$stdout = 'C:\Users\Administrator\koa_18149u01\logs\blender_A_stdout.log'
$gblog = 'C:\Users\Administrator\koa_18149u01\logs\blender_greybox.log'
$frames = 'C:\Users\Administrator\koa_18149u01\greybox\frames'
Write-Host ('stdout_bytes=' + (Get-Item $stdout -ErrorAction SilentlyContinue).Length)
Write-Host '--- stdout tail ---'
Get-Content $stdout -Tail 40 -ErrorAction SilentlyContinue
Write-Host '--- greybox log ---'
Get-Content $gblog -ErrorAction SilentlyContinue
Write-Host '--- frames ---'
if (Test-Path $frames) {
  $c = (Get-ChildItem $frames -Filter '*.png').Count
  Write-Host ('frame_png_count=' + $c)
} else {
  Write-Host 'no frames dir'
}
Write-Host '--- blender procs ---'
Get-Process | Where-Object { $_.ProcessName -match 'blender' } | ForEach-Object {
  Write-Host ('blender pid=' + $_.Id + ' start=' + $_.StartTime)
}
Write-Host '--- wrap ---'
Get-Content 'C:\Users\Administrator\koa_18149u01\logs\run_blender_wrap.log' -ErrorAction SilentlyContinue
