$ErrorActionPreference = 'Stop'
$Until = $args[0]
if (-not $Until) { throw 'usage: invoke_wait_closeout_impl_codex_007p01.ps1 <iso-wait-until>' }
$Script = Join-Path 'C:\Users\Administrator\Documents\Codex\2026-12-01\_payload_007_impl_codex_007p01' 'wait_runner_closeout_impl_codex_007p01.ps1'
& powershell -NoProfile -ExecutionPolicy Bypass -File $Script $Until
exit $LASTEXITCODE
