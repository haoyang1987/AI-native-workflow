$ErrorActionPreference = 'Continue'
$wd = 'C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_2'
$exitName = 'EXIT_IMPLEMENT.json'
$exitPath = Join-Path $wd $exitName
$runnerPid = 59368
$codexPid = 58580
$deadline = [datetimeoffset]::Parse('2026-11-28T20:18:49+08:00')
$resultPath = 'C:\Users\Administrator\codex-runs\hop3_watch_01a221c5_result.txt'
$logPath = 'C:\Users\Administrator\codex-runs\hop3_watch_01a221c5_wait.log'

function Write-Log([string]$msg) {
  $line = (Get-Date -Format 'yyyy-MM-ddTHH:mm:ssK') + ' ' + $msg
  Add-Content -LiteralPath $logPath -Value $line -Encoding UTF8
  Write-Output $line
}

function Get-ProcState {
  $out = @()
  foreach ($procId in @($runnerPid, $codexPid)) {
    $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
    if ($proc) {
      $out += ('ALIVE pid=' + $proc.Id + ' name=' + $proc.ProcessName)
    } else {
      $out += ('GONE pid=' + $procId)
    }
  }
  return ($out -join '; ')
}

function Test-OfficialExit {
  if (Test-Path -LiteralPath $exitPath) {
    $item = Get-Item -LiteralPath $exitPath -ErrorAction SilentlyContinue
    if ($item -and -not $item.PSIsContainer) {
      return $item
    }
  }
  return $null
}

function Test-PidsAlive {
  $r = Get-Process -Id $runnerPid -ErrorAction SilentlyContinue
  $c = Get-Process -Id $codexPid -ErrorAction SilentlyContinue
  return [bool]($r -or $c)
}

function Write-Result([string]$outcome, [string]$detail) {
  $item = Test-OfficialExit
  $sha = ''
  $bytes = 0
  $mtime = ''
  if ($item) {
    $sha = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLower()
    $bytes = $item.Length
    $mtime = $item.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss')
  }
  $now = Get-Date -Format 'yyyy-MM-ddTHH:mm:ssK'
  $text = @(
    ('OUTCOME=' + $outcome)
    ('DETAIL=' + $detail)
    ('NOW=' + $now)
    ('EXIT_PRESENT=' + [bool]$item)
    ('EXIT_BYTES=' + $bytes)
    ('EXIT_MTIME=' + $mtime)
    ('EXIT_SHA=' + $sha)
    ('PROCS=' + (Get-ProcState))
  ) -join [Environment]::NewLine
  Set-Content -LiteralPath $resultPath -Value $text -Encoding UTF8
  Write-Log ('RESULT ' + $outcome + ' ' + $detail)
}

Write-Log 'WAIT_START'
Write-Log (Get-ProcState)

$existing = Test-OfficialExit
if ($existing) {
  Write-Result 'EXIT_PRESENT' 'already existed at wait start'
  exit 0
}

$fsw = $null
try {
  $fsw = New-Object System.IO.FileSystemWatcher
  $fsw.Path = $wd
  $fsw.Filter = $exitName
  $fsw.IncludeSubdirectories = $false
  $fsw.NotifyFilter = [System.IO.NotifyFilters]::FileName -bor [System.IO.NotifyFilters]::LastWrite -bor [System.IO.NotifyFilters]::Size -bor [System.IO.NotifyFilters]::CreationTime
  $fsw.EnableRaisingEvents = $false

  while ($true) {
    $item = Test-OfficialExit
    if ($item) {
      Write-Result 'EXIT_WRITTEN' 'official EXIT_IMPLEMENT.json appeared'
      exit 0
    }

    $nowOff = [datetimeoffset]::Now
    if ($nowOff -ge $deadline) {
      Write-Result 'DEADLINE_NO_EXIT' 'deadline reached and official EXIT not present'
      exit 2
    }

    $alive = Test-PidsAlive
    if (-not $alive) {
      Write-Log 'BOTH_PIDS_GONE grace_wait_45s'
      $graceUntil = (Get-Date).AddSeconds(45)
      while ((Get-Date) -lt $graceUntil) {
        $item = Test-OfficialExit
        if ($item) {
          Write-Result 'EXIT_WRITTEN_AFTER_PROCESS_EXIT' 'official EXIT appeared during grace wait'
          exit 0
        }
        $remainGraceMs = [int]([math]::Max(1, ($graceUntil - (Get-Date)).TotalMilliseconds))
        $waitMs = [math]::Min(5000, $remainGraceMs)
        $change = $fsw.WaitForChanged([System.IO.WatcherChangeTypes]::Created -bor [System.IO.WatcherChangeTypes]::Changed -bor [System.IO.WatcherChangeTypes]::Renamed, $waitMs)
        if (-not $change.TimedOut) {
          Write-Log ('FSW_EVENT ' + $change.ChangeType + ' ' + $change.Name)
        }
      }
      $item = Test-OfficialExit
      if ($item) {
        Write-Result 'EXIT_WRITTEN_AFTER_PROCESS_EXIT' 'official EXIT appeared at end of grace wait'
        exit 0
      }
      Write-Result 'PROCESSES_EXITED_NO_EXIT' 'runner and codex gone; official EXIT still absent after 45s grace'
      exit 3
    }

    $remainMs = [int]([math]::Max(1000, ($deadline - [datetimeoffset]::Now).TotalMilliseconds))
    # Block on file watcher up to 3 minutes, or remaining time, whichever is smaller.
    $waitMs = [math]::Min(180000, $remainMs)
    $change = $fsw.WaitForChanged([System.IO.WatcherChangeTypes]::Created -bor [System.IO.WatcherChangeTypes]::Changed -bor [System.IO.WatcherChangeTypes]::Renamed, $waitMs)
    if ($change.TimedOut) {
      Write-Log ('STILL_WAITING ' + (Get-ProcState))
    } else {
      Write-Log ('FSW_EVENT ' + $change.ChangeType + ' ' + $change.Name)
    }
  }
}
finally {
  if ($fsw) { $fsw.Dispose() }
}
