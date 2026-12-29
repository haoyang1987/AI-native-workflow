$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

function Get-Sha256([string]$Path) {
  return (Get-FileHash -Algorithm SHA256 -Path $Path).Hash.ToLower()
}

$dir = 'C:\Users\Administrator\slg_intel\push_20261123'

function Upload-One([string]$Name, [string]$MetaName, [string]$OutName) {
  $file = Join-Path $dir $Name
  $metaPath = Join-Path $dir $MetaName
  $out = Join-Path $dir $OutName
  $meta = Get-Content -Raw -Encoding UTF8 $metaPath | ConvertFrom-Json
  $sha = Get-Sha256 $file
  Write-Output ("FILE=" + $Name)
  Write-Output ("SHA=" + $sha)
  if ($sha -ne $meta.expectSha) { throw "sha mismatch: $sha expected $($meta.expectSha)" }
  Write-Output ("UPLOAD_START=" + $meta.title)
  $json = & adclaw-cli report upload --file $file --title $meta.title --summary $meta.summary --json
  if ($LASTEXITCODE -ne 0) { throw "adclaw-cli failed exit=$LASTEXITCODE output=$json" }
  if ($json -is [System.Array]) { $text = ($json -join [Environment]::NewLine) } else { $text = [string]$json }
  Set-Content -Path $out -Value $text -Encoding utf8
  Write-Output $text
  Write-Output ("UPLOAD_OK=" + $out)
}

Upload-One 'slg_intel_20261123.html' 'upload_meta_daily.json' 'upload_daily.json'
Upload-One 'slg_weekly_20261123.html' 'upload_meta_weekly.json' 'upload_weekly.json'
