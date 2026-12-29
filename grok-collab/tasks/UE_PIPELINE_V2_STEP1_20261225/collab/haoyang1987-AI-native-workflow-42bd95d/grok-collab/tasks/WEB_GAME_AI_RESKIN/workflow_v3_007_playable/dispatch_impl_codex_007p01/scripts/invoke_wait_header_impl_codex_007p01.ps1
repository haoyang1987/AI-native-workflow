$ErrorActionPreference = 'Stop'
$Sec = 720
if ($args[0]) { $Sec = [int]$args[0] }
$Script = Join-Path 'C:\Users\Administrator\Documents\Codex\2026-12-01\_payload_007_impl_codex_007p01' 'wait_header_impl_codex_007p01.ps1'
& powershell -NoProfile -ExecutionPolicy Bypass -File $Script $Sec
exit $LASTEXITCODE
