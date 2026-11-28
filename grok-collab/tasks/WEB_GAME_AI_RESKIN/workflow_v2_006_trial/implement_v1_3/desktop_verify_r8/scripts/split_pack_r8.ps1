# Split-pack r8 frames into <95 MiB zips and a key-shots zip. Never delete anything.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$cap = Join-Path $base 'capture_r8'
$frames = Join-Path $cap 'frames_run2'
$partDir = Join-Path $cap 'frame_zips'
if (-not (Test-Path -LiteralPath $partDir)) { New-Item -ItemType Directory -Path $partDir | Out-Null }

function Write-ShaList([string]$dir, [string]$outFile) {
  $rows = New-Object System.Collections.Generic.List[string]
  Get-ChildItem -LiteralPath $dir -File | Sort-Object Name | ForEach-Object {
    $h = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $rows.Add(('{0}  {1}  {2}' -f $h, $_.Length, $_.Name))
  }
  [System.IO.File]::WriteAllLines($outFile, $rows)
}

# key shots zip: png/jpg/log/json/txt in capture_r8 (not frame zips, not this script output if already present)
$keyZip = Join-Path $cap 'capture_r8_key_shots.zip'
if (Test-Path -LiteralPath $keyZip) {
  Write-Host ('key zip already exists, not overwriting: ' + $keyZip)
} else {
  $files = @(Get-ChildItem -LiteralPath $cap -File | Where-Object {
    $_.Extension -in '.png','.jpg','.log','.json','.txt' -and $_.Name -ne 'capture_r8_key_shots.zip'
  })
  Write-Host ('key_files=' + $files.Count)
  $tmp = Join-Path $cap 'key_shots_stage'
  if (-not (Test-Path -LiteralPath $tmp)) { New-Item -ItemType Directory -Path $tmp | Out-Null }
  foreach ($f in $files) {
    Copy-Item -LiteralPath $f.FullName -Destination (Join-Path $tmp $f.Name)
  }
  Compress-Archive -Path (Join-Path $tmp '*') -DestinationPath $keyZip -CompressionLevel Fastest
  Write-Host ('key_zip_len=' + (Get-Item -LiteralPath $keyZip).Length)
}

# split frames, 900 per part (~67MB raw)
$fs = @(Get-ChildItem -LiteralPath $frames -File -Filter 'frame_*.jpg' | Sort-Object Name)
Write-Host ('frame_count=' + $fs.Count)
$chunk = 900
$idx = 0
$part = 0
while ($idx -lt $fs.Count) {
  $part += 1
  $name = ('frames_gdi_r8_part{0:D2}.zip' -f $part)
  $dest = Join-Path $partDir $name
  if (Test-Path -LiteralPath $dest) {
    Write-Host ('exists, skip ' + $name)
    $idx += $chunk
    continue
  }
  $slice = $fs[$idx..([Math]::Min($idx + $chunk - 1, $fs.Count - 1))]
  $stage = Join-Path $partDir ('stage_part{0:D2}' -f $part)
  if (-not (Test-Path -LiteralPath $stage)) { New-Item -ItemType Directory -Path $stage | Out-Null }
  foreach ($f in $slice) {
    Copy-Item -LiteralPath $f.FullName -Destination (Join-Path $stage $f.Name)
  }
  Compress-Archive -Path (Join-Path $stage '*') -DestinationPath $dest -CompressionLevel Fastest
  $len = (Get-Item -LiteralPath $dest).Length
  $sha = (Get-FileHash -LiteralPath $dest -Algorithm SHA256).Hash.ToLowerInvariant()
  Write-Host ('part=' + $name + ' files=' + $slice.Count + ' len=' + $len + ' sha256=' + $sha)
  $idx += $chunk
}

Write-ShaList $partDir (Join-Path $partDir 'parts_sha256.txt')
$kz = Get-Item -LiteralPath $keyZip
$ksha = (Get-FileHash -LiteralPath $keyZip -Algorithm SHA256).Hash.ToLowerInvariant()
Write-Host ('key_shots_sha256=' + $ksha)
Write-Host ('key_shots_len=' + $kz.Length)
Write-Host 'SPLIT_PACK_DONE'
