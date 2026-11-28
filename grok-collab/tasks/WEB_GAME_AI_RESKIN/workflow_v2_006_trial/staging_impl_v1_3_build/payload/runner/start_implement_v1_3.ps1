$ErrorActionPreference = 'Stop'
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Root = (Resolve-Path (Join-Path $ScriptDir '..')).Path
$Preferred = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
$Py = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$Runner = Join-Path $ScriptDir 'run_implement_v1_3.py'
$Forbidden = @(
  'C:\Users\Administrator\codex-runs\006_workflow_v2_impl',
  'C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_2',
  'C:\Users\Administrator\codex-runs\006_workflow_v2_revise_techplan',
  'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan',
  'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan_v1_3',
  'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick',
  'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall',
  'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale',
  'C:\Users\Administrator\codex-runs\board_next',
  'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2',
  'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3',
  'C:\Users\Administrator\codex-runs\006_gemini_codex_trial'
)
$Expected = 'C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_3'
if ($Root -ne $Expected) { throw "refuse to start outside impl_v1_3 workdir: $Root" }
if ($Forbidden -contains $Root) { throw "refuse to start inside forbidden workdir: $Root" }
if (-not (Test-Path -LiteralPath $Preferred)) { throw "official Codex missing: $Preferred" }
if (-not (Test-Path -LiteralPath $Py)) { throw "python missing: $Py" }
if (-not (Test-Path -LiteralPath $Runner)) { throw "run_implement_v1_3.py missing: $Runner" }
$LockPath = Join-Path $Root 'RUNNING_IMPLEMENT_v1_3.lock'
if (Test-Path -LiteralPath $LockPath) {
  $alive = $false
  try {
    $lk = Get-Content -LiteralPath $LockPath -Raw | ConvertFrom-Json
    if ($lk.pid) {
      $proc = Get-Process -Id $lk.pid -ErrorAction SilentlyContinue
      if ($proc) { $alive = $true }
    }
  } catch {}
  if ($alive) { throw 'RUNNING_IMPLEMENT_v1_3.lock exists and pid is alive; refuse to start second runner' }
}
$ver = & $Preferred --version
$quotedRunner = '"' + $Runner + '"'
$quotedExe = '"' + $Preferred + '"'
$argLine = '-X utf8 ' + $quotedRunner + ' --model gpt-6.2-sol --effort max --tier default --codex-exe ' + $quotedExe
$outLog = Join-Path $ScriptDir 'start_implement_v1_3.out.log'
$errLog = Join-Path $ScriptDir 'start_implement_v1_3.err.log'
$runnerProc = Start-Process -FilePath $Py -ArgumentList $argLine -WorkingDirectory $Root -WindowStyle Hidden -PassThru -RedirectStandardOutput $outLog -RedirectStandardError $errLog
$started = [ordered]@{
  time = (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  runner_proc_id = $runnerProc.Id
  official_exe = $Preferred
  official_version = "$ver"
  preferred_official = $Preferred
  used_preferred = $true
  workdir = $Root
  stage = 'IMPLEMENT_v1_3'
  hop = 1
  model = 'gpt-6.2-sol'
  effort = 'max'
  tier = 'default'
  priority_forbidden = $true
  ignore_user_config = $true
  windows_sandbox_override = 'elevated'
  never_delete = $true
  new_session_not_resume = $true
  lock_name = 'RUNNING_IMPLEMENT_v1_3.lock'
  arg_line = $argLine
}
$started | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $ScriptDir 'START_IMPLEMENT_PROCESS.json') -Encoding UTF8
Write-Output ($started | ConvertTo-Json)
