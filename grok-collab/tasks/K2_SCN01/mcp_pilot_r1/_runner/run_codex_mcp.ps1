<#
KOA generic Codex runner, MCP pilot variant (copy of koa_18149u01\_runner\run_codex_koa.ps1 + -McpCommand / -PreScript / -PostScript; original file untouched).
Rules: (a) new session by default, resume only with explicit -Resume <SID>; new session reads only BRIEF.md + AGENTS.md 2/4/6 (+ project rules); BRIEF and TASK are checked before launch.
       (b) model / effort / speed come from parameters, nothing hard-coded; priority is always refused.
       (c) RUNNING.lock holds runner pid, codex pid, start time and heartbeat; heartbeat refreshed every -HeartbeatSec; a lock without heartbeat for > -StaleMin (90) minutes is stale.
Launch detached:  start "" /min powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Administrator\koa_18149u01\_runner\run_codex_koa.ps1 -Phase X -Prompt P -Model M -Effort E
Self-test:        add -DryRun (Codex is never started, nothing is written to WorkDir).
#>
param(
  [Parameter(Mandatory=$true)][string]$Phase,
  [Parameter(Mandatory=$true)][string]$Prompt,
  [Parameter(Mandatory=$true)][string]$Model,
  [Parameter(Mandatory=$true)][string]$Effort,
  [string]$Speed = 'default',
  [string]$Root = 'C:\Users\Administrator\koa_18149u01',
  [string]$WorkDir = '',
  [string]$Resume = '',
  [int]$MaxTries = 18,
  [int]$RetryWaitSec = 600,
  [int]$HeartbeatSec = 60,
  [int]$StaleMin = 90,
  [string]$Codex = 'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin\08d187884f2330d1\codex.exe',
  [string]$McpCommand = '',
  [int]$McpToolTimeoutSec = 900,
  [string]$PreScript = '',
  [string]$PostScript = '',
  [switch]$AllowStaleBrief,
  [switch]$DryRun
)
$ErrorActionPreference = 'Stop'
if (-not $WorkDir) { $WorkDir = $Root }
$LogDir = Join-Path $WorkDir 'logs'
$Lock = Join-Path $WorkDir 'RUNNING.lock'
$OutLog = Join-Path $LogDir ("codex_{0}_exec.log" -f $Phase)
$TryLog = Join-Path $LogDir ("codex_{0}_try.log" -f $Phase)
function Now { (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz') }
function Say([string]$m) { $line = "[{0}] {1}" -f (Now), $m; Write-Output $line; if (-not $DryRun) { Add-Content -Path $OutLog -Value $line -Encoding UTF8 } }
function Fail([string]$m) { Say ("ABORT " + $m); exit 2 }

if (-not $DryRun) { New-Item -ItemType Directory -Force $LogDir | Out-Null }
Say ("RUNNER phase={0} model={1} effort={2} speed={3} resume={4} dryrun={5}" -f $Phase,$Model,$Effort,$Speed,($(if($Resume){$Resume}else{'NEW'})),[bool]$DryRun)

# (b) tier/speed from params, priority refused
if ("$Model $Effort $Speed" -match 'priority') { Fail 'priority is not allowed (rule b)' }
$speedArgs = @()
if ($Speed -ne 'default') { $speedArgs = @('-c', "service_tier=$Speed") }

# (a) BRIEF / TASK check
$brief = Join-Path $Root 'BRIEF.md'; $task = Join-Path $Root 'TASK.md'
$agents = Join-Path $Root '_rules\AGENTS.md'
foreach ($f in @($brief,$task,$agents,$Prompt)) { if (-not (Test-Path $f)) { Fail "missing $f" } }
$bi = Get-Item $brief; $ti = Get-Item $task
Say ("BRIEF sha={0} mtime={1}" -f (Get-FileHash $brief -Algorithm SHA256).Hash, $bi.LastWriteTime.ToString('s'))
Say ("TASK  sha={0} mtime={1}" -f (Get-FileHash $task -Algorithm SHA256).Hash, $ti.LastWriteTime.ToString('s'))
if ($ti.LastWriteTime -gt $bi.LastWriteTime) {
  if ($AllowStaleBrief) { Say 'WARN TASK newer than BRIEF (override -AllowStaleBrief)' } else { Fail 'TASK.md is newer than BRIEF.md: refresh BRIEF before a new session (or pass -AllowStaleBrief)' }
}
$header = "NEW SESSION. Read ONLY: $brief ; $agents sections 2, 4, 6 ; project rules in $Root\_rules\K2.md. Do NOT read TASK.md or previous session history. Do not sleep, wait or poll processes inside this session. NOTE: $Lock is held by THIS runner (runner_pid $PID) for this session; it is NOT another runner. Do not stop because of it and do not delete or edit it.`r`n`r`n"
$body = [IO.File]::ReadAllText($Prompt)
if ($Resume) { $finalPrompt = $body } else { $finalPrompt = $header + $body }
$finalPromptPath = Join-Path $LogDir ("codex_{0}_prompt_final.txt" -f $Phase)

# (c) lock with pid + heartbeat, stale after StaleMin
function Read-Lock {
  if (-not (Test-Path $Lock)) { return $null }
  try { $j = Get-Content $Lock -Raw | ConvertFrom-Json; $hb = [DateTimeOffset]::Parse($j.heartbeat).LocalDateTime } catch { $j = $null; $hb = (Get-Item $Lock).LastWriteTime }
  [pscustomobject]@{ json = $j; heartbeat = $hb; age_min = ((Get-Date) - $hb).TotalMinutes }
}
$existing = Read-Lock
if ($existing) {
  if ($existing.age_min -gt $StaleMin) {
    $stale = "$Lock.stale_" + (Get-Date -Format 'yyyyMMdd_HHmmss')
    Say ("STALE_LOCK age={0:N1}min > {1}min -> move to {2}" -f $existing.age_min, $StaleMin, $stale)
    if (-not $DryRun) { Move-Item $Lock $stale }
  } else {
    Fail ("RUNNING.lock alive (heartbeat {0:N1} min ago, pid {1}); only one runner at a time" -f $existing.age_min, $(if($existing.json){$existing.json.runner_pid}else{'?'}))
  }
}
$script:lockObj = [ordered]@{ phase=$Phase; runner_pid=$PID; codex_pid=$null; started=(Now); heartbeat=(Now); model=$Model; effort=$Effort; speed=$Speed; session=$(if($Resume){$Resume}else{'new'}); host=$env:COMPUTERNAME; stale_after_min=$StaleMin }
function Write-Lock { $script:lockObj.heartbeat = (Now); if ($DryRun) { return }; [IO.File]::WriteAllText($Lock, ($script:lockObj | ConvertTo-Json), (New-Object Text.UTF8Encoding $false)) }

$codexArgs = @('exec','-m',$Model,'-c',"model_reasoning_effort=$Effort") + $speedArgs + @('-s','danger-full-access','--skip-git-repo-check')
if ($McpCommand) { $codexArgs += @('-c',"mcp_servers.blender.command='$McpCommand'",'-c','mcp_servers.blender.startup_timeout_sec=60','-c',"mcp_servers.blender.tool_timeout_sec=$McpToolTimeoutSec",'-c',"mcp_servers.blender.default_tools_approval_mode='approve'"); foreach ($t in @('execute_blender_code','get_scene_info','get_object_info','get_addon_status')) { $codexArgs += @('-c',"mcp_servers.blender.tools.$t.approval_mode='approve'") } }
if ($Resume) { $codexArgs += @('resume',$Resume) }
$codexArgs += '-'
$cmdLine = '/c ""' + $Codex + '" ' + ($codexArgs -join ' ') + ' < "' + $finalPromptPath + '" > "' + $TryLog + '" 2>&1"'

if ($DryRun) {
  Say ("DRYRUN lock would be: " + (($script:lockObj | ConvertTo-Json -Compress)))
  Say ("DRYRUN cmd.exe " + $cmdLine)
  Say ("DRYRUN prompt header: " + $(if($Resume){'(resume: none)'}else{$header.Trim()}))
  Say 'DRYRUN OK (codex not started, nothing written)'
  exit 0
}

[IO.File]::WriteAllText($finalPromptPath, $finalPrompt, (New-Object Text.UTF8Encoding $true))
Write-Lock
$rc = 1
try {
  if ($PreScript) { Say "PRE $PreScript"; $pre = & powershell -NoProfile -ExecutionPolicy Bypass -File $PreScript 2>&1; $pre | % { Say ("PRE> " + $_) }; if ($LASTEXITCODE -ne 0) { Say "PRE_FAIL rc=$LASTEXITCODE"; $rc = 3; throw 'prescript failed' } }
  for ($try = 1; $try -le $MaxTries; $try++) {
    Say "=== TRY $try"
    $p = Start-Process -FilePath cmd.exe -ArgumentList $cmdLine -WorkingDirectory $Root -WindowStyle Hidden -PassThru
    $script:lockObj.codex_pid = $p.Id; Write-Lock
    while (-not $p.WaitForExit($HeartbeatSec * 1000)) { Write-Lock }
    $rc = $p.ExitCode
    Get-Content $TryLog -Raw -ErrorAction SilentlyContinue | Add-Content -Path $OutLog -Encoding UTF8
    Say "CODEX_EXIT $rc TRY $try"
    if ($rc -eq 0) { break }
    $t = Get-Content $TryLog -Raw -ErrorAction SilentlyContinue
    if ($t -notmatch '(?i)rate limit|429|capacity|overloaded|usage limit') { break }
    Say "WAIT_$RetryWaitSec (capacity; same model, no downgrade)"
    $script:lockObj.codex_pid = $null
    $end = (Get-Date).AddSeconds($RetryWaitSec)
    while ((Get-Date) -lt $end) { Write-Lock; Start-Sleep -Seconds ([Math]::Min($HeartbeatSec, [Math]::Max(1,($end-(Get-Date)).TotalSeconds))) }
  }
} catch { Say ("RUNNER_ERROR " + $_) } finally {
  if ($PostScript) { $post = & powershell -NoProfile -ExecutionPolicy Bypass -File $PostScript 2>&1; $post | % { Say ("POST> " + $_) } }
  Remove-Item $Lock -ErrorAction SilentlyContinue
  Say "RUNNER_DONE rc=$rc"
}
exit $rc