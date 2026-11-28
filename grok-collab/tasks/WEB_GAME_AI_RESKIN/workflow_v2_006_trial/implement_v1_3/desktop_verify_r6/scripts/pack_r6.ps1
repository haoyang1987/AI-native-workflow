# Pack r6 GDI frames without deleting anything.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$cap = Join-Path $base 'capture_r6'
$zip = Join-Path $base 'frames_gdi_r6.zip'
$src = Join-Path $cap 'frames_run2'
if (-not (Test-Path -LiteralPath $src)) { throw 'frames dir missing' }
if (Test-Path -LiteralPath $zip) {
  Write-Host ('frames zip already exists, not overwriting: ' + $zip)
} else {
  Compress-Archive -Path (Join-Path $src '*') -DestinationPath $zip -CompressionLevel Fastest
}
Write-Host ('frames_zip=' + $zip)
Write-Host ('frames_zip_len=' + (Get-Item -LiteralPath $zip).Length)
