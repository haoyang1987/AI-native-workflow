$ErrorActionPreference = 'Stop'
$Root = 'C:\Users\Administrator\workflow_astra_restructure_20261213'
$LogDir = Join-Path $Root 'logs'
$Phase = 'restructure_apply'
$Lock = Join-Path $Root 'RUNNING.lock'
$TryLog = Join-Path $LogDir ("codex_{0}_try.log" -f $Phase)
$OutLog = Join-Path $LogDir ("codex_{0}_exec.log" -f $Phase)
$HeaderFile = Join-Path $LogDir ("HEADER_{0}.txt" -f $Phase)
$DoneFlag = Join-Path $LogDir ("RUNNER_{0}_DONE.flag" -f $Phase)
$PromptFile = Join-Path $Root 'PROMPT_apply.txt'
$NotifyPy = Join-Path $env:USERPROFILE '.config\codex-dispatch\notify_exit.py'
$Model = 'gpt-6.3-astra'
$Effort = 'ultra'
$Session = '01a26f67-5f57-7050-89ab-e5d706a2cef1'
function Now { (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz') }
function Say([string]$m) { $line = "[{0}] {1}" -f (Now), $m; Add-Content -Path $OutLog -Value $line -Encoding UTF8 }
$cx = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1209.5187.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
if (Test-Path $Lock) { Say 'ABORT lock exists'; exit 2 }
$lockObj = [ordered]@{ task='WORKFLOW_ASTRA_RESTRUCTURE_20261213'; stage=$Phase; state='running'; runner_pid=$PID; session=$Session; started=(Now); heartbeat=(Now); model=$Model; effort=$Effort }
function Write-Lock { $lockObj.heartbeat = (Now); [IO.File]::WriteAllText($Lock, ($lockObj | ConvertTo-Json), (New-Object Text.UTF8Encoding $false)) }
Write-Lock
Say ("RESUME session={0} model={1} effort={2}" -f $Session,$Model,$Effort)
$args = @('exec','resume',$Session,'-m',$Model,'-c',"model_reasoning_effort=$Effort",'--skip-git-repo-check','-')
$cmdLine = '/c ""' + $cx + '" ' + ($args -join ' ') + ' < "' + $PromptFile + '" > "' + $TryLog + '" 2>&1"'
$p = Start-Process -FilePath cmd.exe -ArgumentList $cmdLine -WorkingDirectory $Root -WindowStyle Hidden -PassThru
$null = $p.Handle
$lockObj.codex_pid = $p.Id
while (-not $p.WaitForExit(60000)) { Write-Lock }
$rc = $p.ExitCode
$t = Get-Content $TryLog -Raw -ErrorAction SilentlyContinue
if ($t) {
  $m = [regex]::Match($t,'(?im)^\s*model:\s*(\S+)')
  $e = [regex]::Match($t,'(?im)^\s*reasoning effort:\s*(\S+)')
  $s = [regex]::Match($t,'(?im)^\s*session id:\s*(\S+)')
  $h = "checked={0}`r`nmodel={1}`r`neffort={2}`r`nsession={3}`r`nrc={4}" -f (Now),$m.Groups[1].Value,$e.Groups[1].Value,$s.Groups[1].Value,$rc
  Set-Content -Path $HeaderFile -Value $h -Encoding UTF8
  Say ("HEADER " + ($h -replace "`r`n",' '))
}
$exitResult = 'NONE'
$exitPath = Join-Path $Root 'EXIT.json'
if (Test-Path $exitPath) { try { $exitResult = [string](Get-Content $exitPath -Raw | ConvertFrom-Json).result } catch { $exitResult = 'EXIT_PARSE_FAIL' } }
Set-Content -Path $DoneFlag -Value ("DONE rc=$rc exit=$exitResult") -Encoding UTF8
if (Test-Path $NotifyPy) {
  $py = Get-Command python -ErrorAction SilentlyContinue
  if (-not $py) { $py = Get-Command python3 -ErrorAction SilentlyContinue }
  if ($py) {
    Start-Process -FilePath $py.Source -ArgumentList @($NotifyPy,'--task','WORKFLOW_ASTRA_RESTRUCTURE_20261213','--result',$exitResult,'--path',$exitPath,'--dispatcher','Jarvis') -Wait -WindowStyle Hidden | Out-Null
    Say 'NOTIFY_ATTEMPTED'
  }
}
if (Test-Path $Lock) { Remove-Item $Lock -Force -ErrorAction SilentlyContinue }
Say ("RUNNER_DONE rc={0} exit={1}" -f $rc,$exitResult)
exit $rc
