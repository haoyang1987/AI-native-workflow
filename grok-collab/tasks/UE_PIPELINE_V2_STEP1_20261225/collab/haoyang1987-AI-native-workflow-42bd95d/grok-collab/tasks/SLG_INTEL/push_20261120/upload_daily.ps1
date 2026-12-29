$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

function Get-Sha256([string]$Path) {
  return (Get-FileHash -Algorithm SHA256 -Path $Path).Hash.ToLower()
}

$dir = 'C:\Users\Administrator\slg_intel\push_20261120'
$daily = Join-Path $dir 'slg_intel_20261120.html'
$metaPath = Join-Path $dir 'upload_meta.json'
$out = Join-Path $dir 'upload_daily.json'

$meta = Get-Content -Raw -Encoding UTF8 $metaPath | ConvertFrom-Json
$dailySha = Get-Sha256 $daily
Write-Output ("DAILY_SHA=" + $dailySha)
if ($dailySha -ne $meta.expectSha) { throw "daily sha mismatch: $dailySha" }

Write-Output ("UPLOAD_START=" + $meta.title)
$json = & adclaw-cli report upload --file $daily --title $meta.title --summary $meta.summary --json
if ($LASTEXITCODE -ne 0) { throw "adclaw-cli failed exit=$LASTEXITCODE output=$json" }
if ($json -is [System.Array]) { $text = ($json -join [Environment]::NewLine) } else { $text = [string]$json }
Set-Content -Path $out -Value $text -Encoding utf8
Write-Output $text
Write-Output ("UPLOAD_OK=" + $out)
