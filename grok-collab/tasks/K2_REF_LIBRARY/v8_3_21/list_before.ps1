$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null
$dir = 'C:\Users\Administrator\k2_ref_library\v8_3_21_20261216'
$listBefore = Join-Path $dir 'report_list_before.json'
Write-Output ("WHEN=" + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Write-Output ("HOST=" + $env:COMPUTERNAME)
$list = & adclaw-cli report list --keyword 96329208 --json
if ($list -is [System.Array]) { $listText = ($list -join [Environment]::NewLine) } else { $listText = [string]$list }
Set-Content -Path $listBefore -Value $listText -Encoding utf8
Write-Output $listText
$list2 = & adclaw-cli report list --keyword v8.3.20 --json
if ($list2 -is [System.Array]) { $t2 = ($list2 -join [Environment]::NewLine) } else { $t2 = [string]$list2 }
Write-Output "KEYWORD_v8.3.20"
Write-Output $t2
