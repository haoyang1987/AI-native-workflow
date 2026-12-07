$ErrorActionPreference = 'Stop'
$Work = 'C:\Users\Administrator\Documents\Codex\2026-12-01\007_impl_codex_007p01'
$TimeoutSec = 180
if ($args[0]) { $TimeoutSec = [int]$args[0] }
$deadline = (Get-Date).AddSeconds($TimeoutSec)
$flag = Join-Path $Work 'HEADER_OK.flag'
$header = Join-Path $Work 'HEADER_IMPL_CODEX_007P01.json'
$block = Join-Path $Work 'HEADER_IMPL_CODEX_007P01_BLOCK.json'
$err = Join-Path $Work 'runner\RUNNER_ERROR_IMPL_CODEX_007P01.json'
$cap = Join-Path $Work 'CAPACITY_WAIT_IMPL_CODEX_007P01.json'
$startOut = Join-Path $Work 'runner\start_impl_codex_007p01.out.log'
$startErr = Join-Path $Work 'runner\start_impl_codex_007p01.err.log'
$runnerLog = Join-Path $Work 'runner\runner_impl_codex_007p01.log'
$lock = Join-Path $Work 'RUNNING_IMPL_CODEX_007P01.lock'
function Show-Tail([string]$Path, [int]$N=20) {
  if (Test-Path -LiteralPath $Path) {
    Write-Output ("----- " + $Path + " -----")
    Get-Content -LiteralPath $Path -Tail $N -ErrorAction SilentlyContinue
  }
}
while ((Get-Date) -lt $deadline) {
  if (Test-Path -LiteralPath $block) {
    Write-Output 'HEADER_BLOCK'
    Get-Content -LiteralPath $block -Raw
    exit 2
  }
  if (Test-Path -LiteralPath $flag) {
    Write-Output 'HEADER_OK_FLAG'
    Get-Content -LiteralPath $flag -Raw
    if (Test-Path -LiteralPath $header) { Write-Output 'HEADER_JSON_PRESENT' }
    exit 0
  }
  if (Test-Path -LiteralPath $err) {
    Write-Output 'RUNNER_ERROR'
    Get-Content -LiteralPath $err -Raw
    Show-Tail $runnerLog 40
    Show-Tail $startErr 40
    exit 3
  }
  if (Test-Path -LiteralPath $cap) {
    Write-Output 'CAPACITY_WAIT'
    Get-Content -LiteralPath $cap -Raw
  }
  Start-Sleep -Seconds 3
}
Write-Output 'HEADER_WAIT_TIMEOUT'
Show-Tail $runnerLog 40
Show-Tail $startOut 20
Show-Tail $startErr 40
if (Test-Path -LiteralPath $lock) { Get-Content -LiteralPath $lock -Raw }
exit 4
