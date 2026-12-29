$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

Write-Output "==== SEARCH_MJS ===="
Get-ChildItem -Path 'C:\Users\Administrator\k2_ref_library' -Recurse -File -ErrorAction SilentlyContinue |
  Where-Object { $_.Extension -match '\.(mjs|js|ps1)$' } |
  ForEach-Object { Write-Output ("FOUND=" + $_.FullName + " BYTES=" + $_.Length + " MTIME=" + $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss')) }

$npm = 'C:\Users\Administrator\AppData\Roaming\npm\node_modules\@funplus\adclaw-cli'
Write-Output "==== CLI_SRC ===="
Get-ChildItem -Path $npm -Recurse -File | ForEach-Object { Write-Output ("CLI=" + $_.FullName.Substring($npm.Length) + " BYTES=" + $_.Length) }
Write-Output "PROBE3_OK"
