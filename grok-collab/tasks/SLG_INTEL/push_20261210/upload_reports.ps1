$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

function Get-Sha256([string]$Path) {
  return (Get-FileHash -Algorithm SHA256 -Path $Path).Hash.ToLower()
}

$dir = 'C:\Users\Administrator\slg_intel\push_20261210'
$file = Join-Path $dir 'slg_intel_20261210.html'
$metaPath = Join-Path $dir 'upload_meta_daily.json'
$out = Join-Path $dir 'upload_daily.json'
if (Test-Path $out) {
  Write-Output 'REFUSE: upload_daily.json already exists; will not upload again'
  Get-Content -Raw -Encoding UTF8 $out | Write-Output
  exit 2
}
$meta = Get-Content -Raw -Encoding UTF8 $metaPath | ConvertFrom-Json
$sha = Get-Sha256 $file
$bytes = (Get-Item $file).Length
Write-Output ("WHEN=" + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Write-Output ("HOST=" + $env:COMPUTERNAME)
Write-Output "CLI_VERSION"
& adclaw-cli --version
Write-Output ("SHA=" + $sha)
Write-Output ("BYTES=" + $bytes)
if ($sha -ne $meta.expectSha -or $bytes -ne $meta.bytes) {
  throw "daily sha/bytes mismatch: $sha $bytes expected $($meta.expectSha) $($meta.bytes)"
}
Write-Output ("UPLOAD_START=" + $meta.title)
$json = & adclaw-cli report upload --file $file --title $meta.title --summary $meta.summary --json
$code = $LASTEXITCODE
if ($json -is [System.Array]) { $text = ($json -join [Environment]::NewLine) } else { $text = [string]$json }
Set-Content -Path $out -Value $text -Encoding utf8
Write-Output $text
Write-Output ("UPLOAD_EXIT=" + $code)
if ($code -ne 0) { throw "adclaw-cli daily failed exit=$code output=$text" }
Write-Output ("UPLOAD_OK=" + $out)
