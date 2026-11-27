$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null
$dir = 'C:\Users\Administrator\k2_ref_library\v8_3_5_20261126'
if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir | Out-Null }
Write-Output ("WHEN=" + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Write-Output ("HOST=" + $env:COMPUTERNAME)
Write-Output "CLI_VERSION"
& adclaw-cli --version
Write-Output "==== LIST_7cb15bca ===="
$a = & adclaw-cli report list --keyword 7cb15bca --json
if ($a -is [System.Array]) { $aText = ($a -join [Environment]::NewLine) } else { $aText = [string]$a }
Write-Output $aText
Set-Content -Path (Join-Path $dir 'report_list_probe.json') -Value $aText -Encoding utf8
Write-Output "PROBE_OK"
