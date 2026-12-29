$ErrorActionPreference = 'Stop'
$Script = Join-Path 'C:\Users\Administrator\Documents\Codex\2026-12-01\007_impl_codex_007p01' 'runner\start_impl_codex_007p01.ps1'
& powershell -NoProfile -ExecutionPolicy Bypass -File $Script
exit $LASTEXITCODE
