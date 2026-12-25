$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

function Get-Sha256([string]$Path) {
  return (Get-FileHash -Algorithm SHA256 -Path $Path).Hash.ToLower()
}

$dir = 'C:\Users\Administrator\k2_ref_library\v8_3_14_20261208'
$url = 'https://adclaw.funplus.com.cn/creativeplus/html_report/96329208-b516-4445-82cb-d0f5285c2b0e/v9.html'
$out = Join-Path $dir 'deployed_v9.html'
$hdr = Join-Path $dir 'deployed_v9.html.headers.txt'
$listAfter = Join-Path $dir 'report_list_after.json'
$listKw = Join-Path $dir 'report_list_keyword_v8314.json'

Write-Output ("WHEN=" + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Write-Output "LIST_AFTER_KEYWORD_v8.3.14"
$list = & adclaw-cli report list --keyword v8.3.14 --json
if ($list -is [System.Array]) { $text = ($list -join [Environment]::NewLine) } else { $text = [string]$list }
Set-Content -Path $listKw -Value $text -Encoding utf8
Copy-Item $listKw $listAfter -Force
Write-Output $text

Write-Output ("GET " + $url)
$resp = Invoke-WebRequest -Uri $url -OutFile $out -PassThru
$headers = @(
  ("STATUS=" + [int]$resp.StatusCode),
  ("CONTENT_TYPE=" + $resp.Headers['Content-Type']),
  ("CONTENT_LENGTH=" + $resp.Headers['Content-Length']),
  ("LAST_MODIFIED=" + $resp.Headers['Last-Modified']),
  ("WHEN=" + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
)
Set-Content -Path $hdr -Value ($headers -join [Environment]::NewLine) -Encoding utf8
Write-Output ($headers -join [Environment]::NewLine)
Write-Output ("DEPLOYED_SHA=" + (Get-Sha256 $out))
Write-Output ("DEPLOYED_BYTES=" + (Get-Item $out).Length)
Write-Output ("READBACK_OK=" + $out)
