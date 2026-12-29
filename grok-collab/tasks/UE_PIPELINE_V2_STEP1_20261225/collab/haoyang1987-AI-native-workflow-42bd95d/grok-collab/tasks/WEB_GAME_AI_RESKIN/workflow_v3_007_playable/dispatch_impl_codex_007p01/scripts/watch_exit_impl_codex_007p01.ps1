$ErrorActionPreference = 'Stop'
$Work = 'C:\Users\Administrator\Documents\Codex\2026-12-01\007_impl_codex_007p01'
$LockPath = Join-Path $Work 'RUNNING_IMPL_CODEX_007P01.lock'
$RunnerPid = 0
$CodexPid = 0
$Deadline = [datetime]::MinValue
$Mode = 'status'
if ($args.Count -ge 1) { $Mode = [string]$args[0] }
if (Test-Path -LiteralPath $LockPath) {
  $lk = Get-Content -LiteralPath $LockPath -Raw | ConvertFrom-Json
  if ($lk.pid) { $RunnerPid = [int]$lk.pid }
  if ($lk.codex_pid) { $CodexPid = [int]$lk.codex_pid }
  if ($lk.deadline) { $Deadline = [datetime]::Parse([string]$lk.deadline) }
}
$WaitUntil = $Deadline
if ($args.Count -ge 2 -and $args[1]) { $WaitUntil = [datetime]::Parse([string]$args[1]) }

function Write-Proc([int]$ProcId, [string]$Label) {
  if ($ProcId -le 0) { Write-Output ($Label + ' UNKNOWN'); return }
  $proc = Get-Process -Id $ProcId -ErrorAction SilentlyContinue
  if ($proc) {
    Write-Output ($Label + ' ALIVE id=' + $proc.Id + ' name=' + $proc.ProcessName + ' start=' + $proc.StartTime.ToString('yyyy-MM-ddTHH:mm:sszzz'))
  } else {
    Write-Output ($Label + ' DEAD id=' + $ProcId)
  }
}
function Write-File([string]$Rel) {
  $p = Join-Path $Work $Rel
  if (Test-Path -LiteralPath $p) {
    $i = Get-Item -LiteralPath $p
    Write-Output ('EXISTS ' + $Rel + ' bytes=' + $i.Length + ' mtime=' + $i.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz'))
  } else {
    Write-Output ('MISSING ' + $Rel)
  }
}
function Dump-State([string]$Tag) {
  Write-Output ('===== ' + $Tag + ' ' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz') + ' =====')
  Write-Proc $RunnerPid 'RUNNER'
  Write-Proc $CodexPid 'CODEX'
  $files = @(
    'EXIT_IMPL_CODEX_007P01.json',
    'STATUS_IMPL_CODEX_007P01.md',
    'ASK_IMPL_CODEX_007P01.json',
    'RUNNING_IMPL_CODEX_007P01.lock',
    'HEADER_OK.flag',
    'HEADER_IMPL_CODEX_007P01.json',
    'runner\EXIT_runner_IMPL_CODEX_007P01.flag',
    'runner\RUNNER_ERROR_IMPL_CODEX_007P01.json',
    'runner\STATUS_runner_IMPL_CODEX_007P01.md',
    'CAPACITY_WAIT_IMPL_CODEX_007P01.json',
    'NOTIFICATION_PENDING_IMPL_CODEX_007P01.json'
  )
  foreach ($f in $files) { Write-File $f }
  if (Test-Path -LiteralPath $LockPath) {
    Write-Output '----- LOCK -----'
    Get-Content -LiteralPath $LockPath -Raw
  }
  $log = Join-Path $Work 'runner\runner_impl_codex_007p01.log'
  if (Test-Path -LiteralPath $log) {
    Write-Output '----- RUNNER LOG TAIL -----'
    Get-Content -LiteralPath $log -Tail 40
  }
  $err = Join-Path $Work 'runner\start_impl_codex_007p01.err.log'
  if ((Test-Path -LiteralPath $err) -and ((Get-Item -LiteralPath $err).Length -gt 0)) {
    Write-Output '----- START ERR TAIL -----'
    Get-Content -LiteralPath $err -Tail 20
  }
}
function Has-Exit {
  $p = Join-Path $Work 'EXIT_IMPL_CODEX_007P01.json'
  $flag = Join-Path $Work 'runner\EXIT_runner_IMPL_CODEX_007P01.flag'
  if (Test-Path -LiteralPath $p) { return $true }
  if (Test-Path -LiteralPath $flag) { return $true }
  return $false
}
function Test-Alive([int]$ProcId) {
  if ($ProcId -le 0) { return $false }
  return [bool](Get-Process -Id $ProcId -ErrorAction SilentlyContinue)
}
if ($Mode -eq 'status') {
  Dump-State 'STATUS'
  if (Has-Exit) { exit 0 } else { exit 10 }
}
Dump-State 'WAIT_START'
if ($WaitUntil -eq [datetime]::MinValue) { throw 'deadline unknown; pass wait-until as second arg' }
while ((Get-Date) -lt $WaitUntil) {
  if (Has-Exit) { Dump-State 'EXIT_SEEN'; exit 0 }
  if (-not (Test-Alive $RunnerPid)) {
    Start-Sleep -Seconds 5
    if (Has-Exit) { Dump-State 'EXIT_AFTER_RUNNER_DEAD'; exit 0 }
    Dump-State 'RUNNER_DEAD_NO_EXIT'
    exit 2
  }
  Start-Sleep -Seconds 20
}
if (Has-Exit) { Dump-State 'EXIT_SEEN_AT_DEADLINE'; exit 0 }
Dump-State 'DEADLINE_NO_EXIT'
exit 4
