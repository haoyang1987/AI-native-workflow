<#
K2_007A01 rerender RG6 runner (derived from RG5 runner; RG5 originals untouched).
- new session only; no --resume; model/effort/speed from params; priority refused
- explicit service_tier=default and --ignore-user-config so default is confirmed by launch args
- RUNNING.lock: state, hop, runner_pid, wrapper_pid, codex_pid, session, heartbeat
- capacity: same model retry every RetryWaitSec, MaxTries (6) then CAPACITY_EXHAUSTED (no downgrade, no machine switch)
- codex.exe resolved dynamically under C:\Program Files\WindowsApps\OpenAI.Codex_* (newest official)
- HEADER check (model/effort); mismatch stops immediately, no silent fallback
- prompt is UTF-8 BOM, fed via cmd redirection (not PowerShell Get-Content); no timeout /t
- EXIT machine gate: validator after Codex returns
#>
param(
  [Parameter(Mandatory=$true)][string]$Phase,
  [Parameter(Mandatory=$true)][string]$Prompt,
  [Parameter(Mandatory=$true)][string]$Model,
  [Parameter(Mandatory=$true)][string]$Effort,
  [string]$Speed = 'default',
  [string]$Root = 'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg6',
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
  [switch]$DryRun
)
$ErrorActionPreference = 'Stop'
$WorkDir = $Root
$LogDir = Join-Path $WorkDir 'logs'
$Lock = Join-Path $WorkDir 'RUNNING.lock'
$OutLog = Join-Path $LogDir ("codex_{0}_exec.log" -f $Phase)
$TryLog = Join-Path $LogDir ("codex_{0}_try.log" -f $Phase)
$HeaderFile = Join-Path $LogDir ("HEADER_{0}.txt" -f $Phase)
$HeaderRaw = Join-Path $LogDir ("HEADER_{0}_RAW.txt" -f $Phase)
$DoneFlag = Join-Path $LogDir ("RUNNER_{0}_DONE.flag" -f $Phase)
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
Say ("RUNNER phase={0} model={1} effort={2} speed={3} hop={4} codex={5} dryrun={6}" -f $Phase,$Model,$Effort,$Speed,$Hop,$Codex,[bool]$DryRun)
if ("$Model $Effort $Speed" -match 'priority') { Fail 'priority is not allowed' }
if ($Hop -gt 3) { Fail "hop=$Hop > 3, not starting" }

# Always pass service_tier explicitly so default is confirmed by launch args (no user-config fallback).
$speedArgs = @('-c', "service_tier=$Speed")

$brief = Join-Path $Root 'BRIEF.md'; $task = Join-Path $Root 'TASK.md'; $agents = Join-Path $Root '_rules\AGENTS.md'
foreach ($f in @($brief,$task,$agents,$Prompt)) { if (-not (Test-Path $f)) { Fail "missing $f" } }
$bi = Get-Item $brief; $ti = Get-Item $task
Say ("BRIEF sha={0} mtime={1}" -f (Get-FileHash $brief -Algorithm SHA256).Hash, $bi.LastWriteTime.ToString('s'))
Say ("TASK  sha={0} mtime={1}" -f (Get-FileHash $task -Algorithm SHA256).Hash, $ti.LastWriteTime.ToString('s'))
if ($ti.LastWriteTime -gt $bi.LastWriteTime) { Fail 'TASK.md is newer than BRIEF.md' }

$header = "NEW SESSION. Read ONLY: $brief ; $agents section 6 ; project rules in $Root\_rules\K2.md ; skills in $Root\_rules\skills. Do NOT read TASK.md or previous session history. Do not sleep, wait or poll processes inside this session. Do not resume any prior session. NOTE: $Lock is held by THIS runner (runner_pid $PID) for this session; it is NOT another runner. Do not stop because of it and do not delete or edit it.`r`n`r`n"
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
$script:lockObj = [ordered]@{ task='K2_007A01 rerender RG6'; stage=$Phase; state='running'; hop=$Hop; runner_pid=$PID; wrapper_pid=$null; codex_pid=$null; session='pending'; started=(Now); heartbeat=(Now); model=$Model; effort=$Effort; speed=$Speed; host=$env:COMPUTERNAME; exec_machine='BJQJPC-0853'; stale_after_min=$StaleMin; try=0; header_ok=$null }
function Write-Lock { $script:lockObj.heartbeat = (Now); if ($DryRun) { return }; [IO.File]::WriteAllText($Lock, ($script:lockObj | ConvertTo-Json), (New-Object Text.UTF8Encoding $false)) }

# No --resume. Ignore user config so tier/model cannot silently change. project_doc_max_bytes=0 so TASK.md is not auto-ingested.
$codexArgs = @('exec','--ignore-user-config','--skip-git-repo-check','-s','danger-full-access','-m',$Model,'-c',"model_reasoning_effort=$Effort") + $speedArgs + @('-c','project_doc_max_bytes=0')
if ($McpCommand) { $codexArgs += @('-c',"mcp_servers.blender.command='$McpCommand'",'-c','mcp_servers.blender.startup_timeout_sec=60','-c',"mcp_servers.blender.tool_timeout_sec=$McpToolTimeoutSec",'-c',"mcp_servers.blender.default_tools_approval_mode='approve'"); foreach ($t in @('execute_blender_code','get_scene_info','get_object_info','get_addon_status')) { $codexArgs += @('-c',"mcp_servers.blender.tools.$t.approval_mode='approve'") } }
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
$rc = 1; $exitResult = 'NONE'; $keepLock = $false
$ErrorActionPreference = 'Continue'
function Stop-OurTree([System.Diagnostics.Process]$proc) {
  if (-not $proc) { return }
  if ($proc.HasExited) { return }
  # Only the process tree started by this runner.
  $null = Start-Process -FilePath 'taskkill.exe' -ArgumentList @('/PID', [string]$proc.Id, '/T', '/F') -WindowStyle Hidden -Wait
}
function Check-Header {
  $t = Get-Content $TryLog -Raw -ErrorAction SilentlyContinue
  if (-not $t) { return 'missing' }
  $m = [regex]::Match($t,'(?im)^\s*model:\s*(\S+)')
  $e = [regex]::Match($t,'(?im)^\s*reasoning effort:\s*(\S+)')
  $s = [regex]::Match($t,'(?im)^\s*session id:\s*(\S+)')
  $sp = [regex]::Match($t,'(?im)^\s*(?:speed|service[ _]?tier):\s*(\S+)')
  if (-not $m.Success) { return 'missing' }
  $ok = ($m.Groups[1].Value -eq $Model) -and ($e.Success -and $e.Groups[1].Value -eq $Effort)
  $speedVal = $(if($sp.Success){$sp.Groups[1].Value}else{'not_in_header'})
  if ($sp.Success -and ($Speed -eq 'default') -and ($speedVal -notmatch '^(default|standard)$')) { $ok = $false }
  if ($s.Success) { $script:lockObj.session = $s.Groups[1].Value }
  $raw = ''
  $um = [regex]::Match($t,'(?is)OpenAI Codex v.*?(?:\r?\n)--------(?:\r?\n)(.*?)(?:\r?\n)--------')
  if ($um.Success) { $raw = $um.Value }
  elseif ($t.Length -gt 0) { $raw = $t.Substring(0, [Math]::Min(2000, $t.Length)) }
  Set-Content -Path $HeaderRaw -Value $raw -Encoding UTF8
  $h = "checked={0}`r`nmodel={1}`r`neffort={2}`r`nspeed={3}`r`nsession={4}`r`nexpected={5}/{6}/{7}`r`nresult={8}`r`ncodex={9}" -f (Now),$m.Groups[1].Value,$(if($e.Success){$e.Groups[1].Value}else{''}),$speedVal,$script:lockObj.session,$Model,$Effort,$Speed,$(if($ok){'HEADER_OK'}else{'HEADER_MISMATCH'}),$Codex
  Set-Content -Path $HeaderFile -Value $h -Encoding UTF8
  Say ("HEADER " + ($h -replace "`r`n",' '))
  if ($ok) { $script:lockObj.header_ok = (Now); Write-Lock; return 'ok' }
  return 'mismatch'
}
try {
  if ($PreScript) { Say "PRE $PreScript"; $prc = Run-Ps 'PRE' @('-File',$PreScript); if ($prc -ne 0) { Say "PRE_FAIL rc=$prc"; $rc = 3; throw 'prescript failed' } }
  for ($try = 1; $try -le $MaxTries; $try++) {
    Say "=== TRY $try/$MaxTries"; $script:lockObj.try = $try
    Remove-Item $HeaderFile,$HeaderRaw -ErrorAction SilentlyContinue
    $p = Start-Process -FilePath cmd.exe -ArgumentList $cmdLine -WorkingDirectory $Root -WindowStyle Hidden -PassThru
    $null = $p.Handle
    $script:lockObj.wrapper_pid = $p.Id
    # inner codex.exe may appear shortly; recorded when found
    Write-Lock
    $hdr = 'missing'
    while (-not $p.WaitForExit($HeartbeatSec * 1000)) {
      $child = Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'codex' } | Select-Object -First 1
      if ($child) { $script:lockObj.codex_pid = $child.ProcessId }
      if ($hdr -eq 'missing') { $hdr = Check-Header }
      if ($hdr -eq 'mismatch') { Stop-OurTree $p; throw 'HEADER_MISMATCH' }
      Write-Lock
    }
    if ($hdr -eq 'missing') { $hdr = Check-Header }
    if ($hdr -eq 'mismatch') { throw 'HEADER_MISMATCH' }
    $rc = $p.ExitCode
    Get-Content $TryLog -Raw -ErrorAction SilentlyContinue | Add-Content -Path $OutLog -Encoding UTF8
    Say "CODEX_EXIT $rc TRY $try"
    if ($rc -eq 0) { break }
    $t = Get-Content $TryLog -Raw -ErrorAction SilentlyContinue
    if ($t -notmatch '(?i)rate limit|429|capacity|overloaded|usage limit|at capacity') { break }
    if ($try -ge $MaxTries) { Say "CAPACITY_EXHAUSTED after $MaxTries tries (same model, no downgrade)"; Set-Content -Path (Join-Path $LogDir 'CAPACITY_EXHAUSTED.flag') -Value (Now) -Encoding ASCII; break }
    Say "WAIT_$RetryWaitSec (capacity; same model, no downgrade)"
    $script:lockObj.codex_pid = $null; $script:lockObj.wrapper_pid = $null
    $end = (Get-Date).AddSeconds($RetryWaitSec)
    while ((Get-Date) -lt $end) { Write-Lock; Start-Sleep -Seconds ([Math]::Min($HeartbeatSec, [Math]::Max(1,($end-(Get-Date)).TotalSeconds))) }
  }
  $t = Get-Content $TryLog -Raw -Encoding UTF8 -ErrorAction SilentlyContinue
  if ($t) { $am = [regex]::Matches($t,'(?s)```ask\s*(\{.*?\})\s*```'); if ($am.Count -gt 0) { $askPath = Join-Path $Root ("ASK_{0}.json" -f $Phase); [IO.File]::WriteAllText($askPath, $am[$am.Count-1].Groups[1].Value, (New-Object Text.UTF8Encoding $false)); Say "ASK saved $askPath"; $script:lockObj.state='waiting_ask'; $keepLock = $true } }
} catch { Say ("RUNNER_ERROR " + $_) } finally {
  if ($PostScript) { [void](Run-Ps 'POST' @('-File',$PostScript)) }
  $ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
  if (-not (Test-Path $ex)) {
    $reason = 'runner_exit_no_flag'
    if ((Test-Path $HeaderFile) -and ((Get-Content $HeaderFile -Raw) -match 'HEADER_MISMATCH')) { $reason = 'header_mismatch' }
    elseif (Test-Path (Join-Path $LogDir 'CAPACITY_EXHAUSTED.flag')) { $reason = 'capacity_exhausted' }
    $missing = [ordered]@{ result='FAIL'; stage=$Phase; session=$script:lockObj.session; reason=$reason; evidence=@() }
    [IO.File]::WriteAllText($ex, ($missing | ConvertTo-Json -Depth 5), (New-Object Text.UTF8Encoding $false))
    Say "WROTE_MISSING_EXIT $ex reason=$reason"
  }
  if ($Validator) { $vargs = @('-File',$Validator,'-Root',$Root,'-Phase',$Phase,'-SessionStart',$sessionStart.ToString('o')); if ($keepLock) { $vargs += '-HasAsk' }; [void](Run-Ps 'VALIDATE' $vargs) }
  Say 'NOTIFY_PENDING webhook not verified; collection relies on deadline fallback'
  if (Test-Path $ex) { try { $exitResult = (Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json).result } catch { $exitResult = 'UNREADABLE' } }
  if ($keepLock) { Write-Lock } else { Remove-Item $Lock -ErrorAction SilentlyContinue }
  Say "RUNNER_DONE rc=$rc exit=$exitResult"
  Set-Content -Path $DoneFlag -Value ("rc={0} exit={1} at={2}" -f $rc,$exitResult,(Now)) -Encoding ASCII
}
exit $rc
