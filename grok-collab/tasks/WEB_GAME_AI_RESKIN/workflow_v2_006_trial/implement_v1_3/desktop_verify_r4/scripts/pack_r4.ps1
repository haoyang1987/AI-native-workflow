# Pack r4 GDI frames without deleting anything.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$cap = Join-Path $base 'capture_r4'
$zip = Join-Path $base 'frames_gdi_r4.zip'
$src = Join-Path $cap 'frames'
if (-not (Test-Path -LiteralPath $src)) { throw 'frames dir missing' }
if (Test-Path -LiteralPath $zip) {
  Write-Output ('frames zip already exists, not overwriting: ' + $zip)
} else {
  Compress-Archive -Path (Join-Path $src '*') -DestinationPath $zip -CompressionLevel Fastest
}
Write-Output ('frames_zip=' + $zip)
Write-Output ('frames_zip_len=' + (Get-Item -LiteralPath $zip).Length)