$ErrorActionPreference = 'Stop'
$dest = 'C:\Users\Administrator\Documents\Codex\2026-11-29\006_v1.3_effect_2_desktop_verify_r10\scripts_r10'
$zip = Join-Path $dest 'scripts_r10_bundle.zip'
Add-Type -AssemblyName System.IO.Compression.FileSystem
$archive = [System.IO.Compression.ZipFile]::OpenRead($zip)
foreach ($entry in $archive.Entries) {
  if (-not $entry.Name) { continue }
  $out = Join-Path $dest $entry.Name
  $inStream = $entry.Open()
  $outStream = [System.IO.File]::Open($out, [System.IO.FileMode]::Create)
  $inStream.CopyTo($outStream)
  $outStream.Close()
  $inStream.Close()
  Write-Host ('extracted ' + $entry.Name + ' len=' + (Get-Item -LiteralPath $out).Length)
}
$archive.Dispose()
Write-Host 'EXPAND_OK'
