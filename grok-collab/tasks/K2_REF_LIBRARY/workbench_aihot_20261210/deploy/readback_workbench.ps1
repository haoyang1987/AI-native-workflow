
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
$dir = 'C:\Users\Administrator\k2_ref_library\workbench_aihot_20261210'
$url = 'https://adclaw.funplus.com.cn/creativeplus/html_report/6aba0960-3204-4eda-b81c-ac81aa486c49/v1.html'
$out = Join-Path $dir 'deployed_v1.html'
$resp = Invoke-WebRequest -Uri $url -OutFile $out -PassThru
Write-Output ("STATUS=" + [int]$resp.StatusCode)
Write-Output ("CONTENT_TYPE=" + $resp.Headers['Content-Type'])
Write-Output ("CONTENT_LENGTH=" + $resp.Headers['Content-Length'])
Write-Output ("LAST_MODIFIED=" + $resp.Headers['Last-Modified'])
$sha = (Get-FileHash -Algorithm SHA256 -Path $out).Hash.ToLower()
Write-Output ("DEPLOYED_SHA=" + $sha)
Write-Output ("DEPLOYED_BYTES=" + (Get-Item $out).Length)
Write-Output "LIST_WORKBENCH"
$list = & adclaw-cli report list --keyword "SLG" --json
if ($list -is [System.Array]) { $t = ($list -join [Environment]::NewLine) } else { $t = [string]$list }
Write-Output $t
Write-Output "LIST_LIBRARY"
$lib = & adclaw-cli report list --keyword "v8.3.16" --json
if ($lib -is [System.Array]) { $lt = ($lib -join [Environment]::NewLine) } else { $lt = [string]$lib }
Write-Output $lt
