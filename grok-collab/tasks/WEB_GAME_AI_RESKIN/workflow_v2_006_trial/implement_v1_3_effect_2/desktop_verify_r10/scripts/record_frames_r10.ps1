# GDI primary-display JPEG recorder for 006 v1.3 desktop verify round 8. Does not delete files.
# Stops early if STOP_RECORD_R10.txt appears in capture_r10, or after $seconds (900s to allow follow-the-hero still inspection).
param()
$ErrorActionPreference = 'Stop'
$cap = 'C:\Users\Administrator\Documents\Codex\2026-11-29\006_v1.3_effect_2_desktop_verify_r10\capture_r10'
$outDir = Join-Path $cap 'frames_run2'
$log = Join-Path $cap 'record_frames.log'
$stopFile = Join-Path $cap 'STOP_RECORD_R10.txt'
$seconds = 900
$fps = 12
$width = 1280
$height = 720
New-Item -ItemType Directory -Force -Path $outDir | Out-Null
function L([string]$m) {
  $line = '[{0}] {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff'), $m
  Add-Content -LiteralPath $log -Value $line -Encoding UTF8
}
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
$b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
$encoder = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' }
$ep = New-Object System.Drawing.Imaging.EncoderParameters(1)
$ep.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter([System.Drawing.Imaging.Encoder]::Quality, [long]80)
L ('start bounds=' + $b.ToString() + ' out=' + $outDir)
$sw = [Diagnostics.Stopwatch]::StartNew()
$i = 0
$interval = 1000.0 / $fps
$reason = 'time'
while ($sw.Elapsed.TotalSeconds -lt $seconds) {
  if (Test-Path -LiteralPath $stopFile) { $reason = 'stop_file'; break }
  $src = New-Object System.Drawing.Bitmap $b.Width, $b.Height
  $g = [System.Drawing.Graphics]::FromImage($src)
  $g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
  $dst = New-Object System.Drawing.Bitmap $width, $height
  $g2 = [System.Drawing.Graphics]::FromImage($dst)
  $g2.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $g2.DrawImage($src, 0, 0, $width, $height)
  $path = Join-Path $outDir ('frame_{0:D4}.jpg' -f $i)
  $dst.Save($path, $encoder, $ep)
  $g2.Dispose(); $dst.Dispose(); $g.Dispose(); $src.Dispose()
  $i++
  $target = $interval * $i
  $delay = [int]($target - $sw.Elapsed.TotalMilliseconds)
  if ($delay -gt 1) { Start-Sleep -Milliseconds $delay }
}
L ('done frames=' + $i + ' elapsed_ms=' + $sw.Elapsed.TotalMilliseconds + ' reason=' + $reason)
