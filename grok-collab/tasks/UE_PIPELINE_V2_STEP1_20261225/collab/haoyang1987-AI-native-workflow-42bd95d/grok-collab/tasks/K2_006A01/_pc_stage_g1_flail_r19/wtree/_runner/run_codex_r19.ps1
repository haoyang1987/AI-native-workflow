<#
K2_006A01 greybox G1_FLAIL_r19 runner (derived from G1_FLAIL r17/r16/r15/r14/r3 runner; r18/r17/r16/r15/r14/r13/r12/r3/r2/r1 trees and EXIT untouched). New session only, hop=1, do not resume cache_dynamic 01a1e8e5-aa44-7650-b61f-6355d81e7619, cache_cause 01a1e82c-9a4d-7b83-ab48-1720486e7567, r10 01a1e788-b72c-7c91-8e29-47e7a2971d48, r9 01a1e482-a9be-7673-9cde-66997152ab18, r8 01a1e415-9c29-73c0-868e-607b72f2ad3e, r7 01a1e3a6-8014-73d2-b193-fc23f65291c8, r6 01a1e336-31dd-75d0-8d4d-93a63d65a9ee, r5 01a1ddee-e34e-7273-bcce-13f4c35cb4dc, r4 01a1dd77-909c-7e80-86d5-d4fd4776feae, r3 01a1d8f4-b7e5-7a20-a735-2dbf6d04e946, r2 01a1d5f0-f940-7b82-bba3-521837043812 r11 01a1e9ba-ed8e-7c61-bb5c-7ab9152f0d58, r12 01a1f218-2d73-7ba1-b3b0-a4b07f61e3b0, r18 01a20e23-4bfe-7cb3-9197-77438456913e, r17 01a20dbb-60c0-76a1-bc94-b785b648408c, r16 01a20d1f-077d-72a1-a48e-5fde64955a4b, r15 01a207cd-450c-7503-a83e-2d44f98ba8f9, r14 01a206e8-6d91-7af3-acb5-dcfc974486e0, r13 01a20628-2a1d-78d0-8be6-4922355980db or r1 01a1d58c-2245-7892-9d0c-7973c65159f5.
- new session only; model/effort/speed from params; priority refused
- RUNNING.lock: state, hop, runner_pid, codex_pid, session, heartbeat (every HeartbeatSec)
- capacity: same model retry every RetryWaitSec, MaxTries (6) then CAPACITY_EXHAUSTED flag (no downgrade)
- codex.exe resolved dynamically under C:\Program Files\WindowsApps\OpenAI.Codex_* (newest)
- header check (model/effort/session; speed omitted in header + runner -Speed default = OK) -> logs\HEADER_<Phase>.txt
- EXIT machine gate: validate_exit.ps1 after Codex returns
#>
param(
  [Parameter(Mandatory=$true)][string]$Phase,
  [Parameter(Mandatory=$true)][string]$Prompt,
  [Parameter(Mandatory=$true)][string]$Model,
  [Parameter(Mandatory=$true)][string]$Effort,
  [string]$Speed = 'default',
  [string]$Root = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r19',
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
$speedArgs = @(); if ($Speed -ne 'default') { $speedArgs = @('-c', "service_tier=$Speed") }

$brief = Join-Path $Root 'BRIEF.md'; $task = Join-Path $Root 'TASK.md'; $agents = Join-Path $Root '_rules\AGENTS.md'
$skill = Join-Path $Root '_rules\codex-dispatch.md'
$grey = Join-Path $Root '_rules\blender-greybox-delivery.md'
foreach ($f in @($brief,$task,$agents,$skill,$grey,$Prompt)) { if (-not (Test-Path $f)) { Fail "missing $f" } }
$bi = Get-Item $brief; $ti = Get-Item $task
Say ("BRIEF sha={0} mtime={1}" -f (Get-FileHash $brief -Algorithm SHA256).Hash, $bi.LastWriteTime.ToString('s'))
Say ("TASK  sha={0} mtime={1}" -f (Get-FileHash $task -Algorithm SHA256).Hash, $ti.LastWriteTime.ToString('s'))
if ($ti.LastWriteTime -gt $bi.LastWriteTime) { Fail 'TASK.md is newer than BRIEF.md' }

$header = "NEW SESSION. Read ONLY: $brief ; $agents section 6 ; project rules in $Root\_rules\K2.md. Also read $Root\_rules\codex-dispatch.md and $Root\_rules\blender-greybox-delivery.md (complete skill texts). Do NOT read TASK.md or previous session history. Do not resume 01a20e23-4bfe-7cb3-9197-77438456913e or any earlier session. Do not sleep, wait or poll processes inside this session. NOTE: $Lock is held by THIS runner (runner_pid $PID) for this session; it is NOT another runner. Do not stop because of it and do not delete or edit it.`r`n`r`n"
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
$script:lockObj = [ordered]@{ task='K2_006A01 greybox G1_FLAIL_r19'; stage=$Phase; state='running'; hop=$Hop; runner_pid=$PID; codex_pid=$null; session='pending'; started=(Now); heartbeat=(Now); model=$Model; effort=$Effort; speed=$Speed; host=$env:COMPUTERNAME; exec_machine='BJQJPC-0853'; stale_after_min=$StaleMin; try=0 }
function Write-Lock { $script:lockObj.heartbeat = (Now); if ($DryRun) { return }; [IO.File]::WriteAllText($Lock, ($script:lockObj | ConvertTo-Json), (New-Object Text.UTF8Encoding $false)) }

$codexArgs = @('exec','-m',$Model,'-c',"model_reasoning_effort=$Effort") + $speedArgs + @('-s','danger-full-access','--skip-git-repo-check')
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
  $m = [regex]::Match($t,'(?im)^\s*model:\s*(\S+)'); $e = [regex]::Match($t,'(?im)^\s*reasoning effort:\s*(\S+)'); $s = [regex]::Match($t,'(?im)^\s*session id:\s*(\S+)'); $sp = [regex]::Match($t,'(?im)^\s*(?:speed|service[ _]?tier):\s*(\S+)')
  if (-not $m.Success) { return $false }
  $ok = ($m.Groups[1].Value -eq $Model) -and ($e.Success -and $e.Groups[1].Value -eq $Effort)
  if ($s.Success) { $script:lockObj.session = $s.Groups[1].Value }
  $speedVal = $(if($sp.Success){$sp.Groups[1].Value}else{'not_in_header'})
  # Session headers may omit speed; runner -Speed default then counts as OK. Only fail if header explicitly shows priority.
  if ($sp.Success -and ($Speed -eq 'default') -and ($speedVal -notmatch '^(default|standard)$') -and ($speedVal -match 'priority')) { $ok = $false }
  $h = "checked={0}`r`nmodel={1}`r`neffort={2}`r`nspeed={3}`r`nsession={4}`r`nexpected={5}/{6}/{7}`r`nresult={8}" -f (Now),$m.Groups[1].Value,$e.Groups[1].Value,$speedVal,$script:lockObj.session,$Model,$Effort,$Speed,$(if($ok){'HEADER_OK'}else{'HEADER_MISMATCH'})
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
  $missingExit=Join-Path $Root ("EXIT_{0}.json" -f $Phase)
  if (-not(Test-Path $missingExit)) { [IO.File]::WriteAllText($missingExit, ([ordered]@{result='FAIL';stage=$Phase;session=$script:lockObj.session;reason='runner_exit_no_flag';evidence=@()}|ConvertTo-Json -Depth 5), (New-Object Text.UTF8Encoding $false)) }
  if ($Validator) { $vargs = @('-File',$Validator,'-Root',$Root,'-Phase',$Phase,'-SessionStart',$sessionStart.ToString('o')); if ($keepLock) { $vargs += '-HasAsk' }; [void](Run-Ps 'VALIDATE' $vargs) }
  $ex = Join-Path $Root ("EXIT_{0}.json" -f $Phase)
  if (Test-Path $ex) { try { $exitResult = (Get-Content $ex -Raw -Encoding UTF8 | ConvertFrom-Json).result } catch { $exitResult = 'UNREADABLE' } }
  if ($keepLock) { Write-Lock } else { Remove-Item $Lock -ErrorAction SilentlyContinue }
  Say "RUNNER_DONE rc=$rc exit=$exitResult"
  Set-Content -Path $DoneFlag -Value ("rc={0} exit={1} at={2}" -f $rc,$exitResult,(Now)) -Encoding ASCII
}
exit $rc
