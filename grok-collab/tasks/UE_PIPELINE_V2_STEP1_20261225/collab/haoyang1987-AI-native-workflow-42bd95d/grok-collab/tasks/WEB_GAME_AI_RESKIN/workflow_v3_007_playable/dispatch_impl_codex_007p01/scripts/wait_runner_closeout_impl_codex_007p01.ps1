$ErrorActionPreference = 'Stop'
$Work = 'C:\Users\Administrator\Documents\Codex\2026-12-01\007_impl_codex_007p01'
$LockPath = Join-Path $Work 'RUNNING_IMPL_CODEX_007P01.lock'
$RunnerPid = 0
$CodexPid = 0
$Deadline = [datetime]::Parse('2026-12-01T23:51:08+08:00')
if (Test-Path -LiteralPath $LockPath) {
  $lk = Get-Content -LiteralPath $LockPath -Raw | ConvertFrom-Json
  if ($lk.pid) { $RunnerPid = [int]$lk.pid }
  if ($lk.codex_pid) { $CodexPid = [int]$lk.codex_pid }
  if ($lk.deadline) { $Deadline = [datetime]::Parse([string]$lk.deadline) }
}
$WaitUntil = $Deadline
if ($args.Count -ge 1 -and $args[0]) { $WaitUntil = [datetime]::Parse([string]$args[0]) }

function Write-Proc([int]$ProcId, [string]$Label) {
  if ($ProcId -le 0) { Write-Output ($Label + ' UNKNOWN'); return }
  $proc = Get-Process -Id $ProcId -ErrorAction SilentlyContinue
  if ($proc) {
    Write-Output ($Label + ' ALIVE id=' + $proc.Id + ' name=' + $proc.ProcessName)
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
  foreach ($f in @(
    'EXIT_IMPL_CODEX_007P01.json',
    'STATUS_IMPL_CODEX_007P01.md',
    'ASK_IMPL_CODEX_007P01.json',
    'RUNNING_IMPL_CODEX_007P01.lock',
    'runner\EXIT_runner_IMPL_CODEX_007P01.flag',
    'runner\RUNNER_ERROR_IMPL_CODEX_007P01.json',
    'runner\STATUS_runner_IMPL_CODEX_007P01.md',
    'NOTIFICATION_PENDING_IMPL_CODEX_007P01.json'
  )) { Write-File $f }
  if (Test-Path -LiteralPath $LockPath) {
    Write-Output '----- LOCK -----'
    Get-Content -LiteralPath $LockPath -Raw
  }
  $log = Join-Path $Work 'runner\runner_impl_codex_007p01.log'
  if (Test-Path -LiteralPath $log) {
    Write-Output '----- RUNNER LOG TAIL -----'
    Get-Content -LiteralPath $log -Tail 20
  }
  $flag = Join-Path $Work 'runner\EXIT_runner_IMPL_CODEX_007P01.flag'
  if (Test-Path -LiteralPath $flag) {
    Write-Output '----- RUNNER FLAG -----'
    Get-Content -LiteralPath $flag -Raw
  }
}
function Test-Alive([int]$ProcId) {
  if ($ProcId -le 0) { return $false }
  return [bool](Get-Process -Id $ProcId -ErrorAction SilentlyContinue)
}
function Has-RunnerFlag {
  return (Test-Path -LiteralPath (Join-Path $Work 'runner\EXIT_runner_IMPL_CODEX_007P01.flag'))
}
function Lock-Exited {
  if (-not (Test-Path -LiteralPath $LockPath)) { return $false }
  try {
    $lk = Get-Content -LiteralPath $LockPath -Raw | ConvertFrom-Json
    return ($lk.state -eq 'exited' -or $lk.state -eq 'waiting_ask')
  } catch { return $false }
}

Dump-State 'CLOSEOUT_WAIT_START'
while ((Get-Date) -lt $WaitUntil) {
  if ((Has-RunnerFlag) -and (Lock-Exited) -and (-not (Test-Alive $RunnerPid))) {
    Dump-State 'RUNNER_CLOSED'
    exit 0
  }
  if ((-not (Test-Alive $RunnerPid)) -and (-not (Has-RunnerFlag))) {
    Start-Sleep -Seconds 8
    if (Has-RunnerFlag) {
      Dump-State 'RUNNER_CLOSED'
      exit 0
    }
    Dump-State 'RUNNER_DEAD_WITHOUT_FLAG'
    exit 2
  }
  Start-Sleep -Seconds 5
}
if ((Has-RunnerFlag) -or (Lock-Exited)) {
  Dump-State 'RUNNER_CLOSED_AT_WAIT_END'
  exit 0
}
Dump-State 'WAIT_END_RUNNER_STILL_OPEN'
exit 4
