$ErrorActionPreference = 'Stop'
$Work = 'C:\Users\Administrator\Documents\Codex\2026-12-01\007_tech_plan_007p01'
$RunnerPid = 27760
$CodexPid = 35912
$Deadline = [datetime]::Parse('2026-12-01T18:04:04+08:00')
$Mode = 'status'
if ($args.Count -ge 1) { $Mode = [string]$args[0] }
$WaitUntil = $Deadline
if ($args.Count -ge 2) { $WaitUntil = [datetime]::Parse([string]$args[1]) }

function Write-Proc([int]$ProcId, [string]$Label) {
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
    'EXIT_TECH_PLAN_007P01.json',
    'STATUS_TECH_PLAN_007P01.md',
    'TECH_PLAN_007P01.md',
    'ASK_TECH_PLAN_007P01.json',
    'RUNNING_TECH_PLAN_007P01.lock',
    'HEADER_OK.flag',
    'HEADER_TECH_PLAN_007P01.json',
    'runner\EXIT_runner_TECH_PLAN_007P01.flag',
    'runner\RUNNER_ERROR_TECH_PLAN_007P01.json',
    'runner\STATUS_runner_TECH_PLAN_007P01.md',
    'CAPACITY_WAIT_TECH_PLAN_007P01.json',
    'NOTIFICATION_PENDING_TECH_PLAN_007P01.json'
  )
  foreach ($f in $files) { Write-File $f }
  $lock = Join-Path $Work 'RUNNING_TECH_PLAN_007P01.lock'
  if (Test-Path -LiteralPath $lock) {
    Write-Output '----- LOCK -----'
    Get-Content -LiteralPath $lock -Raw
  }
  $log = Join-Path $Work 'runner\runner_tech_plan_007p01.log'
  if (Test-Path -LiteralPath $log) {
    Write-Output '----- RUNNER LOG TAIL -----'
    Get-Content -LiteralPath $log -Tail 40
  }
  $err = Join-Path $Work 'runner\start_tech_plan_007p01.err.log'
  if ((Test-Path -LiteralPath $err) -and ((Get-Item -LiteralPath $err).Length -gt 0)) {
    Write-Output '----- START ERR TAIL -----'
    Get-Content -LiteralPath $err -Tail 20
  }
}

function Has-Exit {
  $p = Join-Path $Work 'EXIT_TECH_PLAN_007P01.json'
  $flag = Join-Path $Work 'runner\EXIT_runner_TECH_PLAN_007P01.flag'
  if (Test-Path -LiteralPath $p) { return $true }
  if (Test-Path -LiteralPath $flag) { return $true }
  return $false
}

function Test-Alive([int]$ProcId) {
  return [bool](Get-Process -Id $ProcId -ErrorAction SilentlyContinue)
}

if ($Mode -eq 'status') {
  Dump-State 'STATUS'
  if (Has-Exit) { exit 0 } else { exit 10 }
}

Dump-State 'WAIT_START'
while ((Get-Date) -lt $WaitUntil) {
  if (Has-Exit) {
    Dump-State 'EXIT_SEEN'
    exit 0
  }
  if (-not (Test-Alive $RunnerPid)) {
    Start-Sleep -Seconds 5
    if (Has-Exit) {
      Dump-State 'EXIT_AFTER_RUNNER_DEAD'
      exit 0
    }
    Dump-State 'RUNNER_DEAD_NO_EXIT'
    exit 2
  }
  Start-Sleep -Seconds 20
}
if (Has-Exit) {
  Dump-State 'EXIT_SEEN_AT_DEADLINE'
  exit 0
}
Dump-State 'DEADLINE_NO_EXIT'
exit 4
