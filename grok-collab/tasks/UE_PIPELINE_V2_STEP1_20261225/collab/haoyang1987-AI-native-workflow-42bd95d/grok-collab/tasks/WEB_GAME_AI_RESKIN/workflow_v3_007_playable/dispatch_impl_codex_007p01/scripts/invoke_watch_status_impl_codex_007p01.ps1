$ErrorActionPreference = 'Stop'
$Script = Join-Path 'C:\Users\Administrator\Documents\Codex\2026-12-01\_payload_007_impl_codex_007p01' 'watch_exit_impl_codex_007p01.ps1'
& powershell -NoProfile -ExecutionPolicy Bypass -File $Script status
exit $LASTEXITCODE
