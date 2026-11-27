$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

function Get-Sha256([string]$Path) {
  return (Get-FileHash -Algorithm SHA256 -Path $Path).Hash.ToLower()
}

$dir = 'C:\Users\Administrator\k2_ref_library\v8_3_6_20261127'
$file = Join-Path $dir 'k2_ref_library_v8_3_6.html'
$metaPath = Join-Path $dir 'upload_meta.json'
$receipt = Join-Path $dir 'report_upload_v836_longwait.json'
$mjs = Join-Path $dir 'upload_library_longwait.mjs'
$listBefore = Join-Path $dir 'report_list_before_upload.json'
$listOld = Join-Path $dir 'report_list_before_v834.json'

if (Test-Path $receipt) {
  Write-Output 'REFUSE: receipt already exists; will not upload again'
  Get-Content -Raw -Encoding UTF8 $receipt | Write-Output
  exit 2
}

$meta = Get-Content -Raw -Encoding UTF8 $metaPath | ConvertFrom-Json
$sha = Get-Sha256 $file
$bytes = (Get-Item $file).Length
Write-Output ("WHEN=" + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Write-Output ("HOST=" + $env:COMPUTERNAME)
Write-Output ("CLI_VERSION")
& adclaw-cli --version
Write-Output ("PC_SHA=" + $sha)
Write-Output ("PC_BYTES=" + $bytes)
Write-Output ("TITLE=" + $meta.title)
if ($sha -ne $meta.expectSha -or $bytes -ne $meta.bytes) {
  throw "library sha/bytes mismatch: sha=$sha bytes=$bytes"
}

Write-Output "==== LIST_BEFORE_v836 ===="
$list836 = & adclaw-cli report list --keyword "v8.3.6" --json
if ($list836 -is [System.Array]) { $list836Text = ($list836 -join [Environment]::NewLine) } else { $list836Text = [string]$list836 }
Write-Output $list836Text
Set-Content -Path $listBefore -Value $list836Text -Encoding utf8
if ($list836Text -match '"id"\s*:' ) {
  Write-Output 'REFUSE: a v8.3.6 report already exists in official list; will not upload again'
  exit 3
}

Write-Output "==== LIST_BEFORE_v834 ===="
$list834 = & adclaw-cli report list --keyword "v8.3.4" --json
if ($list834 -is [System.Array]) { $list834Text = ($list834 -join [Environment]::NewLine) } else { $list834Text = [string]$list834 }
Write-Output $list834Text
Set-Content -Path $listOld -Value $list834Text -Encoding utf8

Write-Output "==== UPLOAD_START ===="
& node $mjs
$code = $LASTEXITCODE
Write-Output ("UPLOAD_EXIT=" + $code)
if ($code -ne 0) { throw "upload longwait failed exit=$code" }
Write-Output "UPLOAD_OK"
