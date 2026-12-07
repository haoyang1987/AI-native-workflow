$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

function Get-Sha256([string]$Path) {
  return (Get-FileHash -Algorithm SHA256 -Path $Path).Hash.ToLower()
}

$dir = 'C:\Users\Administrator\k2_ref_library\v8_3_12_20261204'
$src = Join-Path $dir 'k2_ref_library_v8_3_12.html'
$listNew = Join-Path $dir 'report_list_after.json'
$id = '96329208-b516-4445-82cb-d0f5285c2b0e'

Write-Output ("WHEN=" + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Write-Output "==== LIST_KEYWORD_V8312 ===="
$b = & adclaw-cli report list --keyword v8.3.12 --json
if ($b -is [System.Array]) { $bText = ($b -join [Environment]::NewLine) } else { $bText = [string]$b }
Write-Output $bText
Set-Content -Path (Join-Path $dir 'report_list_keyword_v8312.json') -Value $bText -Encoding utf8

Write-Output "==== LIST_KEYWORD_NEWID ===="
$a = & adclaw-cli report list --keyword $id --json
if ($a -is [System.Array]) { $aText = ($a -join [Environment]::NewLine) } else { $aText = [string]$a }
Write-Output $aText
Set-Content -Path $listNew -Value $aText -Encoding utf8

$urls = @(
  "https://adclaw.funplus.com.cn/creativeplus/html_report/$id/v6.html",
  "https://adclaw.funplus.com.cn/creativeplus/html_report/$id/v7.html"
)
$officialText = $bText
if ($officialText -notmatch 'https://adclaw\.funplus\.com\.cn/creativeplus/html_report/[^"\s]+') {
  $officialText = $aText
}
if ($officialText -match 'https://adclaw\.funplus\.com\.cn/creativeplus/html_report/[^"\s]+') {
  $official = $Matches[0].TrimEnd('",')
  Write-Output ("OFFICIAL_URL=" + $official)
  if ($urls -notcontains $official) { $urls += $official }
}

foreach ($url in $urls) {
  $safe = ($url -split '/')[-1]
  $dep = Join-Path $dir ("deployed_" + $safe)
  $headers = Join-Path $dir ("deployed_" + $safe + ".headers.txt")
  Write-Output ("GET=" + $url)
  curl.exe -sS -L -D $headers -o $dep --url $url
  $curlCode = $LASTEXITCODE
  Write-Output ("CURL_EXIT=" + $curlCode)
  if ($curlCode -ne 0) { Write-Output ("CURL_FAIL=" + $url); continue }
  if (-not (Test-Path $dep) -or ((Get-Item $dep).Length -lt 1000)) {
    Write-Output ("SMALL_OR_MISSING=" + $dep)
    if (Test-Path $headers) { Get-Content $headers | Write-Output }
    continue
  }
  $srcSha = Get-Sha256 $src
  $depSha = Get-Sha256 $dep
  $srcLen = (Get-Item $src).Length
  $depLen = (Get-Item $dep).Length
  Write-Output ("FILE=" + $dep)
  Write-Output ("SRC_SHA=" + $srcSha)
  Write-Output ("SRC_BYTES=" + $srcLen)
  Write-Output ("DEP_SHA=" + $depSha)
  Write-Output ("DEP_BYTES=" + $depLen)
  Write-Output ("SHA_EQUAL=" + ($srcSha -eq $depSha))
  Write-Output 'HEADERS'
  Get-Content $headers | Write-Output
  Write-Output '==== CONTENT_CHECK ===='
  python (Join-Path $dir 'check_deployed.py') $dep
}

Write-Output "READBACK_DONE"
