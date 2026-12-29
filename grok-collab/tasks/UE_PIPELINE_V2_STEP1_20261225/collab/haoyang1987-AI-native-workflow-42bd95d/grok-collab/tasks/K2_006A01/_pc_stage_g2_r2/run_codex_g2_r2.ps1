<#
K2_006A01 greybox G2 r2 runner (EXIT rewrite + revalidate only; no Blender).
Derived from run_codex_g2.ps1; original untouched.
- SessionStartOverride must be the original production start 2026-11-12T01:59:15+08:00
- logs use LogTag (default G2_r2) so r1 logs are kept; EXIT/validator still use Phase=G2
- new session only; model/effort/speed from params; priority refused
- RUNNING.lock: state, hop, runner_pid, codex_pid, session, heartbeat (every HeartbeatSec)
- capacity: same model retry every RetryWaitSec, MaxTries (6) then CAPACITY_EXHAUSTED flag (no downgrade)
- codex.exe resolved dynamically under C:\Program Files\WindowsApps\OpenAI.Codex_* (newest)
- header check (model/effort/session) -> logs\HEADER_<Phase>.txt
- EXIT machine gate: validate_exit.ps1 after Codex returns
#>
param(
  [Parameter(Mandatory=$true)][string]$Phase,
  [Parameter(Mandatory=$true)][string]$Prompt,
  [Parameter(Mandatory=$true)][string]$Model,
  [Parameter(Mandatory=$true)][string]$Effort,
  [string]$Speed = 'default',
  [string]$Root = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2',
  [int]$Hop = 1,
  [int]$MaxTries = 6,
  [int]$RetryWaitSec = 600,
  [int]$HeartbeatSec = 60,
  [int]$StaleMin = 90,
  [string]$McpCommand = '',
  [int]$McpToolTimeoutSec = 900,
  [string]$PreScript = '',
  [string]$PostScript = '',
  [string]$Validator = '',
  [string]$SessionStartOverride = '',
  [string]$LogTag = 'G2_r2',
  [switch]$DryRun
)
$ErrorActionPreference = 'Stop'
$WorkDir = $Root
$LogDir = Join-Path $WorkDir 'logs'
$Lock = Join-Path $WorkDir 'RUNNING.lock'
$OutLog = Join-Path $LogDir ("codex_{0}_exec.log" -f $LogTag)
$TryLog = Join-Path $LogDir ("codex_{0}_try.log" -f $LogTag)
$HeaderFile = Join-Path $LogDir ("HEADER_{0}.txt" -f $LogTag)
$DoneFlag = Join-Path $LogDir ("RUNNER_{0}_DONE.flag" -f $LogTag)
$extra = 'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links;C:\Users\Administrator\AppData\Local\Programs\Python\Python312'
$env:PATH = $extra + ';' + $env:PATH
if (-not $env:USERPROFILE) { $env:USERPROFILE = 'C:\Users\Administrator' }
if (-not $env:HOME) { $env:HOME = $env:USERPROFILE }
function Now { (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz') }
function Say([string]$m) { $line = "[{0}] {1}" -f (Now), $m; Write-Output $line; if (-not $DryRun) { Add-Content -Path $OutLog -Value $line -Encoding UTF8 } }
function Fail([string]$m) { Say ("ABORT " + $m); if (-not $DryRun) { Set-Content -Path $DoneFlag -Value ("ABORT " + $m) -Encoding UTF8 }; exit 2 }

if (-not $DryRun) { New-Item -ItemType Directory -Force $LogDir | Out-Null }
$cx = Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -Filter 'OpenAI.Codex_*' -ErrorAction SilentlyContinue |
  ForEach-Object { $p = Join-Path $_.FullName 'app\resources\codex.exe'; if (Test-Path $p) { Get-Item $p } } |
  Sort-Object { [version]((($_.FullName -split 'OpenAI.Codex_')[1] -split '_')[0]) } -Descending | Select-Object -First 1
if (-not $cx) { Fail 'codex.exe not found under C:\Program Files\WindowsApps\OpenAI.Codex_*' }
$Codex = $cx.FullName
Say ("RUNNER phase={0} logtag={1} model={2} effort={3} speed={4} hop={5} codex={6} dryrun={7} session_start_override={8}" -f $Phase,$LogTag,$Model,$Effort,$Speed,$Hop,$Codex,[bool]$DryRun,$SessionStartOverride)
if ("$Model $Effort $Speed" -match 'priority') { Fail 'priority is not allowed' }
if ($Hop -gt 3) { Fail "hop=$Hop > 3, not starting" }
$speedArgs = @(); if ($Speed -ne 'default') { $speedArgs = @('-c', "service_tier=$Speed") }

$brief = Join-Path $Root 'BRIEF.md'; $task = Join-Path $Root 'TASK.md'; $agents = Join-Path $Root '_rules\AGENTS.md'
foreach ($f in @($brief,$task,$agents,$Prompt)) { if (-not (Test-Path $f)) { Fail "missing $f" } }
$bi = Get-Item $brief; $ti = Get-Item $task
Say ("BRIEF sha={0} mtime={1}" -f (Get-FileHash $brief -Algorithm SHA256).Hash, $bi.LastWriteTime.ToString('s'))
Say ("TASK  sha={0} mtime={1}" -f (Get-FileHash $task -Algorithm SHA256).Hash, $ti.LastWriteTime.ToString('s'))
if ($ti.LastWriteTime -gt $bi.LastWriteTime) { Fail 'TASK.md is newer than BRIEF.md' }

$header = "NEW SESSION. Read ONLY: $brief ; $agents section 6 ; project rules in $Root\_rules\K2.md. Do NOT read TASK.md or previous session history. Do not sleep, wait or poll processes inside this session. NOTE: $Lock is held by THIS runner (runner_pid $PID) for this session; it is NOT another runner. Do not stop because of it and do not delete or edit it.`r`n`r`n"
$finalPrompt = $header + [IO.File]::ReadAllText($Prompt)
$finalPromptPath = Join-Path $LogDir ("codex_{0}_prompt_final.txt" -f $LogTag)

if (Test-Path $Lock) {
  $hb = (Get-Item $Lock).LastWriteTime; $st = 'running'
  try { $j = Get-Content $Lock -Raw | ConvertFrom-Json; if ($j.heartbeat) { $hb = [DateTimeOffset]::Parse($j.heartbeat).LocalDateTime }; if ($j.state) { $st = $j.state } elseif ($j.status) { $st = $j.status } } catch {}
  $age = ((Get-Date) - $hb).TotalMinutes
  if ($st -eq 'waiting_ask') { Fail 'RUNNING.lock state=waiting_ask; not taking over' }
  if ($age -gt $StaleMin) { $stale = "$Lock.stale_" + (Get-Date -Format 'yyyyMMdd_HHmmss'); Say ("STALE_LOCK age={0:N1}min -> {1}" -f $age,$stale); if (-not $DryRun) { Move-Item $Lock $stale } }
  else { Fail ("RUNNING.lock alive (heartbeat {0:N1} min ago); only one runner per task" -f $age) }
}
$script:lockObj = [ordered]@{ task='K2_006A01 greybox G2 r2'; stage=$Phase; state='running'; hop=$Hop; runner_pid=$PID; codex_pid=$null; session='pending'; started=(Now); heartbeat=(Now); model=$Model; effort=$Effort; speed=$Speed; host=$env:COMPUTERNAME; exec_machine='BJQJPC-0853'; stale_after_min=$StaleMin; try=0 }
function Write-Lock { $script:lockObj.heartbeat = (Now); if ($DryRun) { return }; [IO.File]::WriteAllText($Lock, ($script:lockObj | ConvertTo-Json), (New-Object Text.UTF8Encoding $false)) }

$codexArgs = @('exec','-m',$Model,'-c',"model_reasoning_effort=$Effort") + $speedArgs + @('-s','danger-full-access','--skip-git-repo-check')
if ($McpCommand) { $codexArgs += @('-c',"mcp_servers.blender.command='$McpCommand'",'-c','mcp_servers.blender.startup_timeout_sec=60','-c',"mcp_servers.blender.tool_timeout_sec=$McpToolTimeoutSec",'-c',"mcp_servers.blender.default_tools_approval_mode='approve'"); foreach ($t in @('execute_blender_code','get_scene_info','get_object_info','get_addon_status')) { $codexArgs += @('-c',"mcp_servers.blender.tools.$t.approval_mode='approve'") } }
$codexArgs += '-'
$cmdLine = '/c ""' + $Codex + '" ' + ($codexArgs -join ' ') + ' < "' + $finalPromptPath + '" > "' + $TryLog + '" 2>&1"'

if ($DryRun) { Say ("DRYRUN cmd.exe " + $cmdLine); Say 'DRYRUN OK'; exit 0 }

[IO.File]::WriteAllText($finalPromptPath, $finalPrompt, (New-Object Text.UTF8Encoding $true))
Remove-Item $DoneFlag -ErrorAction SilentlyContinue
if ($SessionStartOverride) {
  $sessionStart = [DateTimeOffset]::Parse($SessionStartOverride).LocalDateTime
  $sessionStartArg = $SessionStartOverride
  Say ("SESSION_START_OVERRIDE " + $SessionStartOverride)
} else {
  $sessionStart = Get-Date
  $sessionStartArg = $sessionStart.ToString('o')
}
Set-Content -Path (Join-Path $LogDir ("SESSION_{0}_START.txt" -f $LogTag)) -Value @(
  ('runner_now=' + (Get-Date).ToString('o')),
  ('session_start_arg=' + $sessionStartArg)
) -Encoding ASCII
Write-Lock
function Run-Ps([string]$tag, [string[]]$psArgs) {
  # Start-Process + WaitForExit (process only, not its children) with file redirects:
  # a detached Blender host started by the script must not hold our stdout pipe open.
  $o = Join-Path $LogDir ("{0}.out.log" -f $tag); $e = Join-Path $LogDir ("{0}.err.log" -f $tag)
  $q = $psArgs | ForEach-Object { if ($_ -match '\s') { '"' + $_ + '"' } else { $_ } }
  $pp = Start-Process -FilePath powershell.exe -ArgumentList (@('-NoProfile','-ExecutionPolicy','Bypass') + $q) -WindowStyle Hidden -PassThru -RedirectStandardOutput $o -RedirectStandardError $e
  $null = $pp.Handle
  while (-not $pp.WaitForExit($HeartbeatSec * 1000)) { Write-Lock }
  Get-Content $o -Encoding UTF8 -ErrorAction SilentlyContinue | ForEach-Object { $null = Say ("{0}> {1}" -f $tag, $_) }
  Get-Content $e -Encoding UTF8 -ErrorAction SilentlyContinue | ForEach-Object { $null = Say ("{0}! {1}" -f $tag, $_) }
  return $pp.ExitCode
}
$rc = 1; $exitResult = 'NONE'; $keepLock = $false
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
try {
  if ($PreScript) { Say "PRE $PreScript"; $prc = Run-Ps 'PRE' @('-File',$PreScript); if ($prc -ne 0) { Say "PRE_FAIL rc=$prc"; $rc = 3; throw 'prescript failed' } }
  for ($try = 1; $try -le $MaxTries; $try++) {
    Say "=== TRY $try/$MaxTries"; $script:lockObj.try = $try
    Remove-Item $HeaderFile -ErrorAction SilentlyContinue
    $p = Start-Process -FilePath cmd.exe -ArgumentList $cmdLine -WorkingDirectory $Root -WindowStyle Hidden -PassThru
    $null = $p.Handle
    $script:lockObj.codex_pid = $p.Id; Write-Lock
    $hdr = $false
    while (-not $p.WaitForExit($HeartbeatSec * 1000)) { if (-not $hdr) { $hdr = Check-Header }; Write-Lock }
    if (-not $hdr) { $hdr = Check-Header }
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
  # ask block
  $t = Get-Content $TryLog -Raw -Encoding UTF8 -ErrorAction SilentlyContinue
  if ($t) { $am = [regex]::Matches($t,'(?s)```ask\s*(\{.*?\})\s*```'); if ($am.Count -gt 0) { $askPath = Join-Path $Root ("ASK_{0}.json" -f $Phase); [IO.File]::WriteAllText($askPath, $am[$am.Count-1].Groups[1].Value, (New-Object Text.UTF8Encoding $false)); Say "ASK saved $askPath"; $script:lockObj.state='waiting_ask'; $keepLock = $true } }
} catch { Say ("RUNNER_ERROR " + $_) } finally {
  if ($PostScript) { [void](Run-Ps 'POST' @('-File',$PostScript)) }
  if ($Validator) { $vargs = @('-File',$Validator,'-Root',$Root,'-Phase',$Phase,'-SessionStart',$sessionStartArg); if ($keepLock) { $vargs += '-HasAsk' }; [void](Run-Ps 'VALIDATE' $vargs) }
  $ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
  if (Test-Path $ex) { try { $exitResult = (Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json).result } catch { $exitResult = 'UNREADABLE' } }
  if ($keepLock) { Write-Lock } else { Remove-Item $Lock -ErrorAction SilentlyContinue }
  Say "RUNNER_DONE rc=$rc exit=$exitResult"
  Set-Content -Path $DoneFlag -Value ("rc={0} exit={1} at={2}" -f $rc,$exitResult,(Now)) -Encoding ASCII
}
exit $rc
