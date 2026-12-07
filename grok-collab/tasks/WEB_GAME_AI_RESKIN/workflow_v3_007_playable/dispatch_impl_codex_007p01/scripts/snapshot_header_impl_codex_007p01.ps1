$ErrorActionPreference = 'Stop'
$Work = 'C:\Users\Administrator\Documents\Codex\2026-12-01\007_impl_codex_007p01'
$lock = Join-Path $Work 'RUNNING_IMPL_CODEX_007P01.lock'
if (-not (Test-Path -LiteralPath $lock)) { throw 'lock missing; cannot snapshot .pc' }
$pc = Join-Path $Work 'RUNNING_IMPL_CODEX_007P01.lock.pc'
if (-not (Test-Path -LiteralPath $pc)) {
  Copy-Item -LiteralPath $lock -Destination $pc
  Write-Output 'WROTE_LOCK_PC'
} else {
  Write-Output 'LOCK_PC_ALREADY_EXISTS'
}
function Write-Hash([string]$Rel) {
  $fp = Join-Path $Work $Rel
  if (Test-Path -LiteralPath $fp) {
    $h = (Get-FileHash -LiteralPath $fp -Algorithm SHA256).Hash.ToLower()
    $n = (Get-Item -LiteralPath $fp).Length
    $m = (Get-Item -LiteralPath $fp).LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz')
    Write-Output ($h + '  ' + $n + '  ' + $m + '  ' + $Rel)
  } else {
    Write-Output ('MISSING  0  -  ' + $Rel)
  }
}
$rels = @(
  'HEADER_OK.flag',
  'HEADER_IMPL_CODEX_007P01.json',
  'LAUNCH_IMPL_CODEX_007P01.json',
  'DEADLINE_IMPL_CODEX_007P01.json',
  'RUNNING_IMPL_CODEX_007P01.lock',
  'RUNNING_IMPL_CODEX_007P01.lock.pc',
  'runner\START_IMPL_CODEX_007P01_PROCESS.json',
  'MODEL_AVAILABILITY_IMPL_CODEX_007P01.json',
  'HEADER_ROLLOUT_SOURCE.json',
  'HEADER_IMPL_CODEX_007P01_BLOCK.json',
  'CAPACITY_WAIT_IMPL_CODEX_007P01.json',
  'runner\runner_impl_codex_007p01.log'
)
foreach ($rel in $rels) { Write-Hash $rel }
if (Test-Path -LiteralPath (Join-Path $Work 'HEADER_IMPL_CODEX_007P01.json')) {
  Write-Output '----- HEADER -----'
  Get-Content -LiteralPath (Join-Path $Work 'HEADER_IMPL_CODEX_007P01.json') -Raw
}
if (Test-Path -LiteralPath $lock) {
  Write-Output '----- LOCK -----'
  Get-Content -LiteralPath $lock -Raw
}
if (Test-Path -LiteralPath (Join-Path $Work 'LAUNCH_IMPL_CODEX_007P01.json')) {
  Write-Output '----- LAUNCH -----'
  Get-Content -LiteralPath (Join-Path $Work 'LAUNCH_IMPL_CODEX_007P01.json') -Raw
}
if (Test-Path -LiteralPath (Join-Path $Work 'DEADLINE_IMPL_CODEX_007P01.json')) {
  Write-Output '----- DEADLINE -----'
  Get-Content -LiteralPath (Join-Path $Work 'DEADLINE_IMPL_CODEX_007P01.json') -Raw
}
