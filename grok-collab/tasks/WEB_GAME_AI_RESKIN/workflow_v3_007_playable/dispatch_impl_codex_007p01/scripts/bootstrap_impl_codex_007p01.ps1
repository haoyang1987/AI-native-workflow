$ErrorActionPreference = 'Stop'
$d = 'C:\Users\Administrator\Documents\Codex\2026-12-01\_payload_007_impl_codex_007p01'
if (-not (Test-Path -LiteralPath $d)) {
  New-Item -ItemType Directory -Path $d | Out-Null
}
Write-Output ("STAGING_OK " + $d)
