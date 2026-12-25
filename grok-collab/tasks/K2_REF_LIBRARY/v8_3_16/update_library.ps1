$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

function Get-Sha256([string]$Path) {
  return (Get-FileHash -Algorithm SHA256 -Path $Path).Hash.ToLower()
}

$dir = 'C:\Users\Administrator\k2_ref_library\v8_3_16_20261210'
$file = Join-Path $dir 'k2_ref_library_v8_3_16.html'
$metaPath = Join-Path $dir 'upload_meta.json'
$listBefore = Join-Path $dir 'report_list_before.json'
$listKw = Join-Path $dir 'report_list_keyword_v8314.json'
$out = Join-Path $dir 'update_library.json'

if (Test-Path $out) {
  Write-Output 'REFUSE: update receipt already exists; will not update again'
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
Write-Output ("LIB_SHA=" + $sha)
Write-Output ("LIB_BYTES=" + $bytes)
if ($sha -ne $meta.expectSha -or $bytes -ne $meta.bytes) { throw "library sha/bytes mismatch: $sha $bytes" }

$id = '96329208-b516-4445-82cb-d0f5285c2b0e'
Write-Output "LIST_BEFORE_KEYWORD_v8.3.15"
$list = & adclaw-cli report list --keyword v8.3.15 --json
if ($list -is [System.Array]) { $listText = ($list -join [Environment]::NewLine) } else { $listText = [string]$list }
Set-Content -Path $listKw -Value $listText -Encoding utf8
Write-Output $listText

Write-Output "LIST_BEFORE_KEYWORD_v8.3.16"
$list2 = & adclaw-cli report list --keyword v8.3.16 --json
if ($list2 -is [System.Array]) { $listText2 = ($list2 -join [Environment]::NewLine) } else { $listText2 = [string]$list2 }
Set-Content -Path $listBefore -Value $listText2 -Encoding utf8
Write-Output $listText2

Write-Output ("UPDATE_START=" + $meta.title)
$json = & adclaw-cli report update $id --if-version 10 --file $file --title $meta.title --summary $meta.summary --json
$code = $LASTEXITCODE
if ($json -is [System.Array]) { $text = ($json -join [Environment]::NewLine) } else { $text = [string]$json }
Set-Content -Path $out -Value $text -Encoding utf8
Write-Output $text
Write-Output ("UPDATE_EXIT=" + $code)
if ($code -ne 0) { throw "adclaw-cli update failed exit=$code output=$text" }
Write-Output ("UPDATE_OK=" + $out)
