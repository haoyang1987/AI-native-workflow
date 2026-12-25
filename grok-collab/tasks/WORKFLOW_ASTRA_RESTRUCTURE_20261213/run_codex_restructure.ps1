<#
WORKFLOW_ASTRA_RESTRUCTURE_20261213 runner
- model gpt-6.3-astra / ultra / default
- HEADER must match; no silent downgrade; no priority
- notify via %USERPROFILE%\.config\codex-dispatch\notify_exit.py
- Does NOT inject AGENTS section6-only / hop limits into Codex prompt
#>
param(
  [string]$Root = 'C:\Users\Administrator\workflow_astra_restructure_20261213',
  [string]$Model = 'gpt-6.3-astra',
  [string]$Effort = 'ultra',
  [string]$Speed = 'default',
  [string]$Phase = 'restructure_review',
  [int]$MaxTries = 6,
  [int]$RetryWaitSec = 600,
  [int]$HeartbeatSec = 60,
  [int]$StaleMin = 90
)
$ErrorActionPreference = 'Stop'
$LogDir = Join-Path $Root 'logs'
$Lock = Join-Path $Root 'RUNNING.lock'
$OutLog = Join-Path $LogDir ("codex_{0}_exec.log" -f $Phase)
$TryLog = Join-Path $LogDir ("codex_{0}_try.log" -f $Phase)
$HeaderFile = Join-Path $LogDir ("HEADER_{0}.txt" -f $Phase)
$DoneFlag = Join-Path $LogDir ("RUNNER_{0}_DONE.flag" -f $Phase)
$PromptFile = Join-Path $Root 'PROMPT.txt'
$NotifyPy = Join-Path $env:USERPROFILE '.config\codex-dispatch\notify_exit.py'
$Repo = 'D:\orca\AI-native-workflow'
$extra = 'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links;C:\Users\Administrator\AppData\Local\Programs\Python\Python312;C:\Users\Administrator\AppData\Local\Programs\Python\Python312\Scripts'
$env:PATH = $extra + ';' + $env:PATH
if (-not $env:USERPROFILE) { $env:USERPROFILE = 'C:\Users\Administrator' }
if (-not $env:HOME) { $env:HOME = $env:USERPROFILE }
function Now { (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz') }
function Say([string]$m) { $line = "[{0}] {1}" -f (Now), $m; Write-Output $line; Add-Content -Path $OutLog -Value $line -Encoding UTF8 }
function Fail([string]$m) { Say ("ABORT " + $m); Set-Content -Path $DoneFlag -Value ("ABORT " + $m) -Encoding UTF8; exit 2 }

New-Item -ItemType Directory -Force $LogDir | Out-Null
New-Item -ItemType Directory -Force (Join-Path $Root 'deliverables') | Out-Null
New-Item -ItemType Directory -Force (Join-Path $Root 'evidence') | Out-Null

$cx = Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -Filter 'OpenAI.Codex_*' -ErrorAction SilentlyContinue |
  ForEach-Object { $p = Join-Path $_.FullName 'app\resources\codex.exe'; if (Test-Path $p) { Get-Item $p } } |
  Sort-Object { [version]((($_.FullName -split 'OpenAI.Codex_')[1] -split '_')[0]) } -Descending | Select-Object -First 1
if (-not $cx) {
  $alt = 'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin\0c5c13f43ecf19fd\codex.exe'
  if (Test-Path $alt) { $cx = Get-Item $alt } else {
    $alts = Get-ChildItem 'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin' -Recurse -Filter 'codex.exe' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending
    if ($alts) { $cx = $alts[0] } else { Fail 'codex.exe not found' }
  }
}
$Codex = $cx.FullName
Say ("RUNNER phase={0} model={1} effort={2} speed={3} codex={4}" -f $Phase,$Model,$Effort,$Speed,$Codex)
if ("$Model $Effort $Speed" -match 'priority') { Fail 'priority is not allowed' }
if (-not (Test-Path $PromptFile)) { Fail "missing PROMPT.txt" }
if (-not (Test-Path $Repo)) { Fail "missing repo $Repo" }

$finalPrompt = [IO.File]::ReadAllText($PromptFile)
$finalPromptPath = Join-Path $LogDir ("codex_{0}_prompt_final.txt" -f $Phase)
[IO.File]::WriteAllText($finalPromptPath, $finalPrompt, (New-Object Text.UTF8Encoding $true))

if (Test-Path $Lock) {
  $hb = (Get-Item $Lock).LastWriteTime; $st = 'running'
  try { $j = Get-Content $Lock -Raw | ConvertFrom-Json; if ($j.heartbeat) { $hb = [DateTimeOffset]::Parse($j.heartbeat).LocalDateTime }; if ($j.state) { $st = $j.state } elseif ($j.status) { $st = $j.status } } catch {}
  $age = ((Get-Date) - $hb).TotalMinutes
  if ($st -eq 'waiting_ask') { Fail 'RUNNING.lock state=waiting_ask; not taking over' }
  if ($age -gt $StaleMin) { $stale = "$Lock.stale_" + (Get-Date -Format 'yyyyMMdd_HHmmss'); Say ("STALE_LOCK age={0:N1}min -> {1}" -f $age,$stale); Move-Item $Lock $stale }
  else { Fail ("RUNNING.lock alive (heartbeat {0:N1} min ago); only one runner" -f $age) }
}

$script:lockObj = [ordered]@{ task='WORKFLOW_ASTRA_RESTRUCTURE_20261213'; stage=$Phase; state='running'; hop=1; runner_pid=$PID; codex_pid=$null; session='pending'; started=(Now); heartbeat=(Now); model=$Model; effort=$Effort; speed=$Speed; host=$env:COMPUTERNAME; exec_machine='BJQJPC-0853'; repo=$Repo; stale_after_min=$StaleMin; try=0 }
function Write-Lock { $script:lockObj.heartbeat = (Now); [IO.File]::WriteAllText($Lock, ($script:lockObj | ConvertTo-Json), (New-Object Text.UTF8Encoding $false)) }

$speedArgs = @(); if ($Speed -ne 'default') { $speedArgs = @('-c', "service_tier=$Speed") }
$codexArgs = @('exec','-m',$Model,'-c',"model_reasoning_effort=$Effort") + $speedArgs + @('-s','danger-full-access','--skip-git-repo-check','-')
$cmdLine = '/c ""' + $Codex + '" ' + ($codexArgs -join ' ') + ' < "' + $finalPromptPath + '" > "' + $TryLog + '" 2>&1"'

Remove-Item $DoneFlag -ErrorAction SilentlyContinue
$sessionStart = Get-Date
Set-Content -Path (Join-Path $LogDir ("SESSION_{0}_START.txt" -f $Phase)) -Value $sessionStart.ToString('o') -Encoding ASCII
Write-Lock

function Check-Header {
  $t = Get-Content $TryLog -Raw -ErrorAction SilentlyContinue
  if (-not $t) { return $false }
  $m = [regex]::Match($t,'(?im)^\s*model:\s*(\S+)')
  $e = [regex]::Match($t,'(?im)^\s*reasoning effort:\s*(\S+)')
  $s = [regex]::Match($t,'(?im)^\s*session id:\s*(\S+)')
  if (-not $m.Success) { return $false }
  $ok = ($m.Groups[1].Value -eq $Model) -and ($e.Success -and $e.Groups[1].Value -eq $Effort)
  if ($s.Success) { $script:lockObj.session = $s.Groups[1].Value }
  $h = "checked={0}`r`nmodel={1}`r`neffort={2}`r`nsession={3}`r`nexpected={4}/{5}`r`nresult={6}" -f (Now),$m.Groups[1].Value,$e.Groups[1].Value,$script:lockObj.session,$Model,$Effort,$(if($ok){'HEADER_OK'}else{'HEADER_MISMATCH'})
  Set-Content -Path $HeaderFile -Value $h -Encoding UTF8
  Say ("HEADER " + ($h -replace "`r`n",' '))
  return $true
}
function Invoke-ExitNotify([string]$result,[string]$path) {
  if (-not (Test-Path $NotifyPy)) { Say 'NOTIFY_PENDING notify_exit.py missing; deadline fallback'; return }
  try {
    $py = Get-Command python -ErrorAction SilentlyContinue
    if (-not $py) { $py = Get-Command python3 -ErrorAction SilentlyContinue }
    if (-not $py) { Say 'NOTIFY_PENDING python missing; deadline fallback'; return }
    $p = Start-Process -FilePath $py.Source -ArgumentList @($NotifyPy,'--task','WORKFLOW_ASTRA_RESTRUCTURE_20261213','--result',$result,'--path',$path,'--dispatcher','Jarvis') -Wait -PassThru -WindowStyle Hidden -RedirectStandardOutput (Join-Path $LogDir 'notify_exit.out.log') -RedirectStandardError (Join-Path $LogDir 'notify_exit.err.log')
    if ($p.ExitCode -eq 0) { Say 'NOTIFY_OK via notify_exit.py' } else { Say ("NOTIFY_FAIL rc={0}; deadline fallback" -f $p.ExitCode) }
  } catch { Say 'NOTIFY_FAIL exception; deadline fallback' }
}

$rc = 1; $exitResult = 'NONE'
$ErrorActionPreference = 'Continue'
try {
  for ($try = 1; $try -le $MaxTries; $try++) {
    Say "=== TRY $try/$MaxTries"; $script:lockObj.try = $try
    Remove-Item $HeaderFile -ErrorAction SilentlyContinue
    $p = Start-Process -FilePath cmd.exe -ArgumentList $cmdLine -WorkingDirectory $Root -WindowStyle Hidden -PassThru
    $null = $p.Handle
    $script:lockObj.codex_pid = $p.Id; Write-Lock
    $hdr = $false
    while (-not $p.WaitForExit($HeartbeatSec * 1000)) { if (-not $hdr) { $hdr = Check-Header }; Write-Lock }
    if (-not $hdr) { $hdr = Check-Header }
    if ((Test-Path $HeaderFile) -and ((Get-Content $HeaderFile -Raw) -match 'HEADER_MISMATCH')) { Fail ("HEADER_MISMATCH: refusing silent fallback; expected $Model / $Effort") }
    $rc = $p.ExitCode
    Get-Content $TryLog -Raw -ErrorAction SilentlyContinue | Add-Content -Path $OutLog -Encoding UTF8
    Say "CODEX_EXIT $rc TRY $try"
    if ($rc -eq 0) { break }
    $t = Get-Content $TryLog -Raw -ErrorAction SilentlyContinue
    if ($t -notmatch '(?i)rate limit|429|capacity|overloaded|usage limit|at capacity') { break }
    if ($try -ge $MaxTries) { Say "CAPACITY_EXHAUSTED after $MaxTries tries"; Set-Content -Path (Join-Path $LogDir 'CAPACITY_EXHAUSTED.flag') -Value (Now) -Encoding ASCII; break }
    Say "WAIT_$RetryWaitSec (capacity; same model, no downgrade)"
    $script:lockObj.codex_pid = $null
    $end = (Get-Date).AddSeconds($RetryWaitSec)
    while ((Get-Date) -lt $end) { Write-Lock; Start-Sleep -Seconds ([Math]::Min($HeartbeatSec, [Math]::Max(1,($end-(Get-Date)).TotalSeconds))) }
  }
} finally {
  $exitPath = Join-Path $Root 'EXIT.json'
  if (Test-Path $exitPath) {
    try { $ej = Get-Content $exitPath -Raw | ConvertFrom-Json; $exitResult = [string]$ej.result } catch { $exitResult = 'EXIT_PARSE_FAIL' }
  } elseif ($rc -eq 0) { $exitResult = 'MISSING_EXIT' } else { $exitResult = 'CODEX_FAIL' }
  $script:lockObj.state = 'done'; $script:lockObj.codex_pid = $null; $script:lockObj.exit_result = $exitResult; Write-Lock
  Set-Content -Path $DoneFlag -Value ("DONE rc=$rc exit=$exitResult session=$($script:lockObj.session)") -Encoding UTF8
  $notifyPath = if (Test-Path $exitPath) { $exitPath } else { $DoneFlag }
  Invoke-ExitNotify $exitResult $notifyPath
  if (Test-Path $Lock) { Remove-Item $Lock -Force -ErrorAction SilentlyContinue }
  Say ("RUNNER_DONE rc={0} exit={1} session={2}" -f $rc,$exitResult,$script:lockObj.session)
}
exit $rc
