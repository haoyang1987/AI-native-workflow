$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null
Write-Output ("WHEN=" + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Write-Output ("HOST=" + $env:COMPUTERNAME)
Write-Output "CLI_VERSION"
& adclaw-cli --version
Write-Output "==== LIST_v836 ===="
& adclaw-cli report list --keyword "v8.3.6" --json
Write-Output "==== LIST_v834 ===="
& adclaw-cli report list --keyword "v8.3.4" --json
Write-Output "==== LIST_7cb15bca ===="
& adclaw-cli report list --keyword "7cb15bca" --json
Write-Output "PROBE_DONE"
