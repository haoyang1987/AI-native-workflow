<#
PHASE2_PC_XPLAT runner (adapted from K2_007A01 _pc_stage_l4_r3; original untouched).
- new session; model/effort/speed from params; no priority
- RUNNING.lock: state, hop, runner_pid, codex_pid, session, heartbeat
- capacity: same model retry every RetryWaitSec, MaxTries then CAPACITY_EXHAUSTED (no downgrade)
- EXIT gate via validate_exit.ps1
- notify via %USERPROFILE%\.config\codex-dispatch\notify_exit.py when present (no secret print)
#>
param(
  [Parameter(Mandatory=$true)][string]$Phase,
  [Parameter(Mandatory=$true)][string]$Prompt,
  [Parameter(Mandatory=$true)][string]$Model,
  [Parameter(Mandatory=$true)][string]$Effort,
  [string]$Speed = 'default',
  [string]$Root = 'C:\Users\Administrator\phase2_pc\dispatch',
  [string]$Repo = 'C:\Users\Administrator\phase2_pc\AI-native-workflow',
  [int]$Hop = 1,
  [int]$MaxTries = 6,
  [int]$RetryWaitSec = 600,
  [int]$HeartbeatSec = 60,
  [int]$StaleMin = 90,
  [string]$Validator = '',
  [switch]$DryRun
)
$ErrorActionPreference = 'Stop'
$WorkDir = $Root
$LogDir = Join-Path $WorkDir 'logs'
$Lock = Join-Path $WorkDir 'RUNNING.lock'
$OutLog = Join-Path $LogDir ("codex_{0}_exec.log" -f $Phase)
$TryLog = Join-Path $LogDir ("codex_{0}_try.log" -f $Phase)
$HeaderFile = Join-Path $LogDir ("HEADER_{0}.txt" -f $Phase)
$DoneFlag = Join-Path $LogDir ("RUNNER_{0}_DONE.flag" -f $Phase)
$NotifyPy = Join-Path $env:USERPROFILE '.config\codex-dispatch\notify_exit.py'
$extra = 'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links;C:\Users\Administrator\AppData\Local\Programs\Python\Python312;C:\Users\Administrator\AppData\Local\Programs\Python\Python312\Scripts'
$env:PATH = $extra + ';' + $env:PATH
if (-not $env:USERPROFILE) { $env:USERPROFILE = 'C:\Users\Administrator' }
if (-not $env:HOME) { $env:HOME = $env:USERPROFILE }
function Now { (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz') }
function Say([string]$m) { $line = "[{0}] {1}" -f (Now), $m; Write-Output $line; if (-not $DryRun) { Add-Content -Path $OutLog -Value $line -Encoding UTF8 } }
function Fail([string]$m) { Say ("ABORT " + $m); if (-not $DryRun) { Set-Content -Path $DoneFlag -Value ("ABORT " + $m) -Encoding UTF8 }; exit 2 }

if (-not $DryRun) { New-Item -ItemType Directory -Force $LogDir | Out-Null; New-Item -ItemType Directory -Force (Join-Path $Root 'evidence') | Out-Null }
$cx = Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -Filter 'OpenAI.Codex_*' -ErrorAction SilentlyContinue |
  ForEach-Object { $p = Join-Path $_.FullName 'app\resources\codex.exe'; if (Test-Path $p) { Get-Item $p } } |
  Sort-Object { [version]((($_.FullName -split 'OpenAI.Codex_')[1] -split '_')[0]) } -Descending | Select-Object -First 1
if (-not $cx) {
  $alt = 'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin\79f2a96ec42073e9\codex.exe'
  if (Test-Path $alt) { $cx = Get-Item $alt } else { Fail 'codex.exe not found' }
}
$Codex = $cx.FullName
Say ("RUNNER phase={0} model={1} effort={2} speed={3} hop={4} codex={5} dryrun={6}" -f $Phase,$Model,$Effort,$Speed,$Hop,$Codex,[bool]$DryRun)
if ("$Model $Effort $Speed" -match 'priority') { Fail 'priority is not allowed' }
if ($Hop -gt 3) { Fail "hop=$Hop > 3, not starting" }
$speedArgs = @(); if ($Speed -ne 'default') { $speedArgs = @('-c', "service_tier=$Speed") }

$brief = Join-Path $Root 'BRIEF.md'; $task = Join-Path $Root 'TASK.md'; $agents = Join-Path $Root '_rules\AGENTS.md'
foreach ($f in @($brief,$task,$agents,$Prompt)) { if (-not (Test-Path $f)) { Fail "missing $f" } }
if (-not (Test-Path $Repo)) { Fail "missing repo $Repo" }
$bi = Get-Item $brief; $ti = Get-Item $task
Say ("BRIEF sha={0} mtime={1}" -f (Get-FileHash $brief -Algorithm SHA256).Hash, $bi.LastWriteTime.ToString('s'))
Say ("TASK  sha={0} mtime={1}" -f (Get-FileHash $task -Algorithm SHA256).Hash, $ti.LastWriteTime.ToString('s'))
if ($ti.LastWriteTime -gt $bi.LastWriteTime) { Fail 'TASK.md is newer than BRIEF.md' }
$head = (& git -C $Repo rev-parse HEAD).Trim()
Say ("REPO head={0}" -f $head)
if ($head -ne 'f97a01c038caee91d89f2ba3be7a4284d8e2cd0e') { Fail ("unexpected HEAD $head; expected f97a01c038caee91d89f2ba3be7a4284d8e2cd0e before first local commit") }

$header = "NEW SESSION. Read ONLY: $brief ; $agents section 6. Do NOT read TASK.md or previous session history. Work in repo $Repo ; write STATUS/EXIT/evidence under $Root. Do not sleep, wait or poll processes inside this session. NOTE: $Lock is held by THIS runner (runner_pid $PID) for this session; it is NOT another runner. Do not stop because of it and do not delete or edit it.`r`n`r`n"
$finalPrompt = $header + [IO.File]::ReadAllText($Prompt)
$finalPromptPath = Join-Path $LogDir ("codex_{0}_prompt_final.txt" -f $Phase)

if (Test-Path $Lock) {
  $hb = (Get-Item $Lock).LastWriteTime; $st = 'running'
  try { $j = Get-Content $Lock -Raw | ConvertFrom-Json; if ($j.heartbeat) { $hb = [DateTimeOffset]::Parse($j.heartbeat).LocalDateTime }; if ($j.state) { $st = $j.state } elseif ($j.status) { $st = $j.status } } catch {}
  $age = ((Get-Date) - $hb).TotalMinutes
  if ($st -eq 'waiting_ask') { Fail 'RUNNING.lock state=waiting_ask; not taking over' }
  if ($age -gt $StaleMin) { $stale = "$Lock.stale_" + (Get-Date -Format 'yyyyMMdd_HHmmss'); Say ("STALE_LOCK age={0:N1}min -> {1}" -f $age,$stale); if (-not $DryRun) { Move-Item $Lock $stale } }
  else { Fail ("RUNNING.lock alive (heartbeat {0:N1} min ago); only one runner per task" -f $age) }
}
$script:lockObj = [ordered]@{ task='PHASE2_PC_XPLAT'; stage=$Phase; state='running'; hop=$Hop; runner_pid=$PID; codex_pid=$null; session='pending'; started=(Now); heartbeat=(Now); model=$Model; effort=$Effort; speed=$Speed; host=$env:COMPUTERNAME; exec_machine='BJQJPC-0853'; repo=$Repo; stale_after_min=$StaleMin; try=0 }
function Write-Lock { $script:lockObj.heartbeat = (Now); if ($DryRun) { return }; [IO.File]::WriteAllText($Lock, ($script:lockObj | ConvertTo-Json), (New-Object Text.UTF8Encoding $false)) }

$codexArgs = @('exec','-m',$Model,'-c',"model_reasoning_effort=$Effort") + $speedArgs + @('-s','danger-full-access','--skip-git-repo-check')
$codexArgs += '-'
$cmdLine = '/c ""' + $Codex + '" ' + ($codexArgs -join ' ') + ' < "' + $finalPromptPath + '" > "' + $TryLog + '" 2>&1"'

if ($DryRun) { Say ("DRYRUN cmd.exe " + $cmdLine); Say 'DRYRUN OK'; exit 0 }

[IO.File]::WriteAllText($finalPromptPath, $finalPrompt, (New-Object Text.UTF8Encoding $true))
Remove-Item $DoneFlag -ErrorAction SilentlyContinue
$sessionStart = Get-Date
Set-Content -Path (Join-Path $LogDir ("SESSION_{0}_START.txt" -f $Phase)) -Value $sessionStart.ToString('o') -Encoding ASCII
Write-Lock
function Run-Ps([string]$tag, [string[]]$psArgs) {
  $o = Join-Path $LogDir ("{0}.out.log" -f $tag); $e = Join-Path $LogDir ("{0}.err.log" -f $tag)
  $q = $psArgs | ForEach-Object { if ($_ -match '\s') { '"' + $_ + '"' } else { $_ } }
  $pp = Start-Process -FilePath powershell.exe -ArgumentList (@('-NoProfile','-ExecutionPolicy','Bypass') + $q) -WindowStyle Hidden -PassThru -RedirectStandardOutput $o -RedirectStandardError $e
  $null = $pp.Handle
  while (-not $pp.WaitForExit($HeartbeatSec * 1000)) { Write-Lock }
  Get-Content $o -Encoding UTF8 -ErrorAction SilentlyContinue | ForEach-Object { $null = Say ("{0}> {1}" -f $tag, $_) }
  Get-Content $e -Encoding UTF8 -ErrorAction SilentlyContinue | ForEach-Object { $null = Say ("{0}! {1}" -f $tag, $_) }
  return $pp.ExitCode
}
$rc = 1; $exitResult = 'NONE'; $keepLock = $false; $notifyMode = 'deadline_fallback'
$ErrorActionPreference = 'Continue'
function Check-Header {
  $t = Get-Content $TryLog -Raw -ErrorAction SilentlyContinue
  if (-not $t) { return $false }
  $m = [regex]::Match($t,'(?im)^\s*model:\s*(\S+)'); $e = [regex]::Match($t,'(?im)^\s*reasoning effort:\s*(\S+)'); $s = [regex]::Match($t,'(?im)^\s*session id:\s*(\S+)')
  if (-not $m.Success) { return $false }
  $ok = ($m.Groups[1].Value -eq $Model) -and ($e.Success -and $e.Groups[1].Value -eq $Effort)
  if ($s.Success) { $script:lockObj.session = $s.Groups[1].Value }
  $h = "checked={0}`r`nmodel={1}`r`neffort={2}`r`nsession={3}`r`nexpected={4}/{5}`r`nresult={6}" -f (Now),$m.Groups[1].Value,$e.Groups[1].Value,$script:lockObj.session,$Model,$Effort,$(if($ok){'HEADER_OK'}else{'HEADER_MISMATCH'})
  Set-Content -Path $HeaderFile -Value $h -Encoding UTF8
  Say ("HEADER " + ($h -replace "`r`n",' '))
  return $true
}
function Invoke-ExitNotify([string]$result,[string]$path) {
  if (-not (Test-Path $NotifyPy)) { $script:notifyMode = 'deadline_fallback_missing_script'; Say 'NOTIFY_PENDING notify_exit.py missing; deadline fallback'; return }
  try {
    $py = Get-Command python -ErrorAction SilentlyContinue
    if (-not $py) { $py = Get-Command python3 -ErrorAction SilentlyContinue }
    if (-not $py) { $script:notifyMode = 'deadline_fallback_no_python'; Say 'NOTIFY_PENDING python missing; deadline fallback'; return }
    $p = Start-Process -FilePath $py.Source -ArgumentList @($NotifyPy,'--task','PHASE2_PC_XPLAT','--result',$result,'--path',$path,'--dispatcher','Jarvis') -Wait -PassThru -WindowStyle Hidden -RedirectStandardOutput (Join-Path $LogDir 'notify_exit.out.log') -RedirectStandardError (Join-Path $LogDir 'notify_exit.err.log')
    if ($p.ExitCode -eq 0) { $script:notifyMode = 'notify_exit_ok'; Say 'NOTIFY_OK via notify_exit.py' }
    else { $script:notifyMode = 'deadline_fallback_notify_failed'; Say ("NOTIFY_FAIL rc={0}; deadline fallback" -f $p.ExitCode) }
  } catch {
    $script:notifyMode = 'deadline_fallback_notify_exception'
    Say ('NOTIFY_FAIL exception; deadline fallback')
  }
}
try {
  for ($try = 1; $try -le $MaxTries; $try++) {
    Say "=== TRY $try/$MaxTries"; $script:lockObj.try = $try
    Remove-Item $HeaderFile -ErrorAction SilentlyContinue
    $p = Start-Process -FilePath cmd.exe -ArgumentList $cmdLine -WorkingDirectory $Repo -WindowStyle Hidden -PassThru
    $null = $p.Handle
    $script:lockObj.codex_pid = $p.Id; Write-Lock
    $hdr = $false
    while (-not $p.WaitForExit($HeartbeatSec * 1000)) { if (-not $hdr) { $hdr = Check-Header }; Write-Lock }
    if (-not $hdr) { $hdr = Check-Header }
    if ((Test-Path $HeaderFile) -and ((Get-Content $HeaderFile -Raw) -match 'HEADER_MISMATCH')) { Fail ("HEADER_MISMATCH: refusing to continue on a model/effort that does not match $Model / $Effort (no silent fallback)") }
    $rc = $p.ExitCode
    Get-Content $TryLog -Raw -ErrorAction SilentlyContinue | Add-Content -Path $OutLog -Encoding UTF8
    Say "CODEX_EXIT $rc TRY $try"
    if ($rc -eq 0) { break }
    $t = Get-Content $TryLog -Raw -ErrorAction SilentlyContinue
    if ($t -notmatch '(?i)rate limit|429|capacity|overloaded|usage limit|at capacity') { break }
    if ($try -ge $MaxTries) { Say "CAPACITY_EXHAUSTED after $MaxTries tries (same model, no downgrade)"; Set-Content -Path (Join-Path $LogDir 'CAPACITY_EXHAUSTED.flag') -Value (Now) -Encoding ASCII; break }
    Say "WAIT_$RetryWaitSec (capacity; same model, no downgrade)"
    $script:lockObj.codex_pid = $null
    $end = (Get-Date).AddSeconds($RetryWaitSec)
    while ((Get-Date) -lt $end) { Write-Lock; Start-Sleep -Seconds ([Math]::Min($HeartbeatSec, [Math]::Max(1,($end-(Get-Date)).TotalSeconds))) }
  }
  $t = Get-Content $TryLog -Raw -Encoding UTF8 -ErrorAction SilentlyContinue
  if ($t) { $am = [regex]::Matches($t,'(?s)```ask\s*(\{.*?\})\s*```'); if ($am.Count -gt 0) { $askPath = Join-Path $Root ("ASK_{0}.json" -f $Phase); [IO.File]::WriteAllText($askPath, $am[$am.Count-1].Groups[1].Value, (New-Object Text.UTF8Encoding $false)); Say "ASK saved $askPath"; $script:lockObj.state='waiting_ask'; $keepLock = $true } }
} catch { Say ("RUNNER_ERROR " + $_) } finally {
  $ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
  if (-not (Test-Path $ex)) {
    $missing = [ordered]@{ result='FAIL'; stage=$Phase; session=$script:lockObj.session; reason='runner_exit_no_flag'; evidence=@() }
    [IO.File]::WriteAllText($ex, ($missing | ConvertTo-Json -Depth 5), (New-Object Text.UTF8Encoding $false))
    Say "WROTE_MISSING_EXIT $ex reason=runner_exit_no_flag"
  }
  if (-not $Validator) { $Validator = Join-Path $Root 'validate_exit.ps1' }
  if (Test-Path $Validator) { $vargs = @('-File',$Validator,'-Root',$Root,'-Phase',$Phase,'-SessionStart',$sessionStart.ToString('o')); if ($keepLock) { $vargs += '-HasAsk' }; [void](Run-Ps 'VALIDATE' $vargs) }
  if (Test-Path $ex) { try { $exitResult = (Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json).result } catch { $exitResult = 'UNREADABLE' } }
  $notifyResult = $exitResult
  if ($keepLock) { $notifyResult = 'ASK' }
  Invoke-ExitNotify $notifyResult $ex
  Say ("NOTIFY_MODE " + $script:notifyMode)
  if ($keepLock) { Write-Lock } else { Remove-Item $Lock -ErrorAction SilentlyContinue }
  Say "RUNNER_DONE rc=$rc exit=$exitResult"
  Set-Content -Path $DoneFlag -Value ("rc={0} exit={1} notify={2} at={3}" -f $rc,$exitResult,$script:notifyMode,(Now)) -Encoding ASCII
}
exit $rc
