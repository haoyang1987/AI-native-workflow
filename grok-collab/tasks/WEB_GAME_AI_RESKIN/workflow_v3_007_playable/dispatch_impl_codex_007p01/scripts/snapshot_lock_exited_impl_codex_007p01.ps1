$ErrorActionPreference = 'Stop'
$Work = 'C:\Users\Administrator\Documents\Codex\2026-12-01\007_impl_codex_007p01'
$lock = Join-Path $Work 'RUNNING_IMPL_CODEX_007P01.lock'
if (-not (Test-Path -LiteralPath $lock)) { throw 'lock missing' }
$exited = Join-Path $Work 'RUNNING_IMPL_CODEX_007P01.lock.exited'
if (-not (Test-Path -LiteralPath $exited)) {
  Copy-Item -LiteralPath $lock -Destination $exited
  Write-Output 'WROTE_LOCK_EXITED'
} else {
  Write-Output 'LOCK_EXITED_ALREADY_EXISTS'
}
Write-Output '----- LOCK -----'
Get-Content -LiteralPath $lock -Raw
