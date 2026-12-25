<#
CREATIVE_VALUE_REVIEW_20261214 supplement runner (resume same session)
- resume session 01a272a3-9aa4-70f0-b0eb-c139c96ea132
- model gpt-6.3-astra / ultra / default; no priority; no silent downgrade
- resume subcommand has no -s; sandbox kept via -c sandbox_mode="danger-full-access" (same as round 1)
- notify via %USERPROFILE%\.config\codex-dispatch\notify_exit.py
#>
param(
  [string]$Root = 'C:\Users\Administrator\creative_value_review_20261214',
  [string]$Model = 'gpt-6.3-astra',
  [string]$Effort = 'ultra',
  [string]$Speed = 'default',
  [string]$Session = '01a272a3-9aa4-70f0-b0eb-c139c96ea132',
  [string]$Phase = 'supplement',
  [int]$HeartbeatSec = 60
)
$ErrorActionPreference = 'Stop'
$LogDir = Join-Path $Root 'logs'
$Lock = Join-Path $Root 'RUNNING.lock'
$OutLog = Join-Path $LogDir ("codex_{0}_exec.log" -f $Phase)
$TryLog = Join-Path $LogDir ("codex_{0}_try.log" -f $Phase)
$HeaderFile = Join-Path $LogDir ("HEADER_{0}.txt" -f $Phase)
$DoneFlag = Join-Path $LogDir ("RUNNER_{0}_DONE.flag" -f $Phase)
$PromptFile = Join-Path $Root 'PROMPT_SUPPLEMENT.txt'
$NotifyPy = Join-Path $env:USERPROFILE '.config\codex-dispatch\notify_exit.py'
$extra = 'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links;C:\Users\Administrator\AppData\Local\Programs\Python\Python312;C:\Users\Administrator\AppData\Local\Programs\Python\Python312\Scripts'
$env:PATH = $extra + ';' + $env:PATH
if (-not $env:USERPROFILE) { $env:USERPROFILE = 'C:\Users\Administrator' }
function Now { (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz') }
function Say([string]$m) { $line = "[{0}] {1}" -f (Now), $m; Write-Output $line; Add-Content -Path $OutLog -Value $line -Encoding UTF8 }
function Fail([string]$m) { Say ("ABORT " + $m); Set-Content -Path $DoneFlag -Value ("ABORT " + $m) -Encoding UTF8; if (Test-Path $Lock) { Remove-Item $Lock -Force -ErrorAction SilentlyContinue }; exit 2 }

$cx = Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -Filter 'OpenAI.Codex_*' -ErrorAction SilentlyContinue |
  ForEach-Object { $p = Join-Path $_.FullName 'app\resources\codex.exe'; if (Test-Path $p) { Get-Item $p } } |
  Sort-Object { [version]((($_.FullName -split 'OpenAI.Codex_')[1] -split '_')[0]) } -Descending | Select-Object -First 1
if (-not $cx) { Fail 'codex.exe not found' }
$Codex = $cx.FullName
Say ("RUNNER phase={0} model={1} effort={2} speed={3} resume_session={4} codex={5}" -f $Phase,$Model,$Effort,$Speed,$Session,$Codex)
if ("$Model $Effort $Speed" -match 'priority') { Fail 'priority is not allowed' }
if (-not (Test-Path $PromptFile)) { Fail 'missing PROMPT_SUPPLEMENT.txt' }
if (Test-Path $Lock) { Fail 'RUNNING.lock present; not starting' }
$sessFile = Get-ChildItem 'C:\Users\Administrator\.codex\sessions' -Recurse -Filter ("*" + $Session + ".jsonl") -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $sessFile) { Fail 'session rollout file not found; cannot resume' }

$finalPrompt = [IO.File]::ReadAllText($PromptFile)
$finalPromptPath = Join-Path $LogDir ("codex_{0}_prompt_final.txt" -f $Phase)
[IO.File]::WriteAllText($finalPromptPath, $finalPrompt, (New-Object Text.UTF8Encoding $true))

$script:lockObj = [ordered]@{ task='CREATIVE_VALUE_REVIEW_20261214'; stage=$Phase; state='running'; hop=1; runner_pid=$PID; codex_pid=$null; session=$Session; started=(Now); heartbeat=(Now); model=$Model; effort=$Effort; speed=$Speed; host=$env:COMPUTERNAME; exec_machine='BJQJPC-0853'; try=1 }
function Write-Lock { $script:lockObj.heartbeat = (Now); [IO.File]::WriteAllText($Lock, ($script:lockObj | ConvertTo-Json), (New-Object Text.UTF8Encoding $false)) }

$speedArgs = @(); if ($Speed -ne 'default') { $speedArgs = @('-c', "service_tier=$Speed") }
$codexArgs = @('exec','resume',$Session,'-m',$Model,'-c',"model_reasoning_effort=$Effort",'-c','sandbox_mode="danger-full-access"') + $speedArgs + @('--skip-git-repo-check','-')
$cmdLine = '/c ""' + $Codex + '" ' + ($codexArgs -join ' ') + ' < "' + $finalPromptPath + '" > "' + $TryLog + '" 2>&1"'
Say ("CMDLINE " + ($codexArgs -join ' '))

Remove-Item $DoneFlag -ErrorAction SilentlyContinue
Write-Lock

function Check-Header {
  $t = Get-Content $TryLog -Raw -ErrorAction SilentlyContinue
  if (-not $t) { return $false }
  $m = [regex]::Match($t,'(?im)^\s*model:\s*(\S+)')
  $e = [regex]::Match($t,'(?im)^\s*reasoning effort:\s*(\S+)')
  $s = [regex]::Match($t,'(?im)^\s*session id:\s*(\S+)')
  if (-not $m.Success) { return $false }
  $sid = if ($s.Success) { $s.Groups[1].Value } else { '' }
  $ok = ($m.Groups[1].Value -eq $Model) -and ($e.Success -and $e.Groups[1].Value -eq $Effort) -and ($sid -eq $Session)
  $h = "checked={0}`r`nmodel={1}`r`neffort={2}`r`nsession={3}`r`nexpected={4}/{5}/{6}`r`nresult={7}" -f (Now),$m.Groups[1].Value,$e.Groups[1].Value,$sid,$Model,$Effort,$Session,$(if($ok){'HEADER_OK'}else{'HEADER_MISMATCH'})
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
    $p = Start-Process -FilePath $py.Source -ArgumentList @($NotifyPy,'--task','CREATIVE_VALUE_REVIEW_20261214','--result',$result,'--path',$path,'--dispatcher','Jarvis') -Wait -PassThru -WindowStyle Hidden -RedirectStandardOutput (Join-Path $LogDir 'notify_exit_supplement.out.log') -RedirectStandardError (Join-Path $LogDir 'notify_exit_supplement.err.log')
    if ($p.ExitCode -eq 0) { Say 'NOTIFY_OK via notify_exit.py' } else { Say ("NOTIFY_FAIL rc={0}; deadline fallback" -f $p.ExitCode) }
  } catch { Say 'NOTIFY_FAIL exception; deadline fallback' }
}

$rc = 1; $exitResult = 'NONE'
$ErrorActionPreference = 'Continue'
try {
  $p = Start-Process -FilePath cmd.exe -ArgumentList $cmdLine -WorkingDirectory $Root -WindowStyle Hidden -PassThru
  $null = $p.Handle
  $script:lockObj.codex_pid = $p.Id; Write-Lock
  $hdr = $false
  while (-not $p.WaitForExit($HeartbeatSec * 1000)) { if (-not $hdr) { $hdr = Check-Header }; Write-Lock }
  if (-not $hdr) { $hdr = Check-Header }
  $rc = $p.ExitCode
  Get-Content $TryLog -Raw -ErrorAction SilentlyContinue | Add-Content -Path $OutLog -Encoding UTF8
  Say "CODEX_EXIT $rc"
} finally {
  $exitPath = Join-Path $Root 'EXIT.json'
  $fresh = (Test-Path $exitPath) -and ((Get-Item $exitPath).LastWriteTime -gt [datetime]$script:lockObj.started)
  if ($fresh) {
    try { $ej = Get-Content $exitPath -Raw | ConvertFrom-Json; $exitResult = [string]$ej.result } catch { $exitResult = 'EXIT_PARSE_FAIL' }
  } elseif ($rc -eq 0) { $exitResult = 'MISSING_FRESH_EXIT' } else { $exitResult = 'CODEX_FAIL' }
  if ((Test-Path $HeaderFile) -and ((Get-Content $HeaderFile -Raw) -match 'HEADER_MISMATCH')) { $exitResult = 'HEADER_MISMATCH' }
  Set-Content -Path $DoneFlag -Value ("DONE rc=$rc exit=$exitResult session=$Session") -Encoding UTF8
  $notifyPath = if ($fresh) { $exitPath } else { $DoneFlag }
  Invoke-ExitNotify $exitResult $notifyPath
  if (Test-Path $Lock) { Remove-Item $Lock -Force -ErrorAction SilentlyContinue }
  Say ("RUNNER_DONE rc={0} exit={1} session={2}" -f $rc,$exitResult,$Session)
}
exit $rc
