$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

function Get-Sha256([string]$Path) {
  return (Get-FileHash -Algorithm SHA256 -Path $Path).Hash.ToLower()
}

function Upload-One([string]$Kind, [string]$FileName, [string]$MetaName, [string]$OutName) {
  $dir = 'C:\Users\Administrator\slg_intel\push_20261207'
  $file = Join-Path $dir $FileName
  $metaPath = Join-Path $dir $MetaName
  $out = Join-Path $dir $OutName
  if (Test-Path $out) {
    Write-Output ("REFUSE: " + $OutName + " already exists; will not upload again")
    Get-Content -Raw -Encoding UTF8 $out | Write-Output
    return
  }
  $meta = Get-Content -Raw -Encoding UTF8 $metaPath | ConvertFrom-Json
  $sha = Get-Sha256 $file
  $bytes = (Get-Item $file).Length
  Write-Output ("==== " + $Kind + " ====")
  Write-Output ("WHEN=" + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
  Write-Output ("HOST=" + $env:COMPUTERNAME)
  Write-Output ("FILE=" + $file)
  Write-Output ("SHA=" + $sha)
  Write-Output ("BYTES=" + $bytes)
  if ($sha -ne $meta.expectSha -or $bytes -ne $meta.bytes) {
    throw "$Kind sha/bytes mismatch: $sha $bytes expected $($meta.expectSha) $($meta.bytes)"
  }
  Write-Output ("UPLOAD_START=" + $meta.title)
  $json = & adclaw-cli report upload --file $file --title $meta.title --summary $meta.summary --json
  $code = $LASTEXITCODE
  if ($json -is [System.Array]) { $text = ($json -join [Environment]::NewLine) } else { $text = [string]$json }
  Set-Content -Path $out -Value $text -Encoding utf8
  Write-Output $text
  Write-Output ("UPLOAD_EXIT=" + $code)
  if ($code -ne 0) { throw "adclaw-cli $Kind failed exit=$code output=$text" }
  Write-Output ("UPLOAD_OK=" + $out)
}

Write-Output "CLI_VERSION"
& adclaw-cli --version
Upload-One 'DAILY' 'slg_intel_20261207.html' 'upload_meta_daily.json' 'upload_daily.json'
Upload-One 'WEEKLY' 'slg_weekly_20261207.html' 'upload_meta_weekly.json' 'upload_weekly.json'
Write-Output "ALL_UPLOAD_OK"
