$ErrorActionPreference = 'Stop'
$frames = 'C:\Users\Administrator\koa_18149u01\greybox_b\frames'
$out = 'C:\Users\Administrator\koa_18149u01\greybox_b\plate_main.mp4'
$count = (Get-ChildItem $frames -Filter 'frame_*.png').Count
Write-Host ('frames=' + $count)
if ($count -lt 30) { throw 'too few frames' }
& ffmpeg -y -framerate 30 -i ($frames + '\frame_%04d.png') -frames:v $count -c:v libx264 -pix_fmt yuv420p -crf 18 -an $out
Write-Host ('encoded ' + $out + ' bytes=' + (Get-Item $out).Length)
