$ErrorActionPreference = 'Stop'
$Zip = Join-Path 'C:\Users\Administrator\Documents\Codex\2026-12-01\_payload_007_impl_codex_007p01' '007_impl_codex_007p01_payload.zip'
$Script = Join-Path 'C:\Users\Administrator\Documents\Codex\2026-12-01\_payload_007_impl_codex_007p01' 'install_payload_impl_codex_007p01.ps1'
& powershell -NoProfile -ExecutionPolicy Bypass -File $Script $Zip
exit $LASTEXITCODE
