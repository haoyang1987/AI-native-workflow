$ErrorActionPreference = 'Stop'
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Root = (Resolve-Path (Join-Path $ScriptDir '..')).Path
$Preferred = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
$Py = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$Runner = Join-Path $ScriptDir 'run_tech_plan_007p01.py'
$Expected = 'C:\Users\Administrator\Documents\Codex\2026-12-01\007_tech_plan_007p01'
if ($Root -ne $Expected) { throw "refuse to start outside 007 tech plan workdir: $Root" }
if (-not (Test-Path -LiteralPath $Preferred)) { throw "official Codex missing: $Preferred" }
if (-not (Test-Path -LiteralPath $Py)) { throw "python missing: $Py" }
if (-not (Test-Path -LiteralPath $Runner)) { throw "run_tech_plan_007p01.py missing: $Runner" }
$LockPath = Join-Path $Root 'RUNNING_TECH_PLAN_007P01.lock'
if (Test-Path -LiteralPath $LockPath) {
  $alive = $false
  try {
    $lk = Get-Content -LiteralPath $LockPath -Raw | ConvertFrom-Json
    if ($lk.pid) {
      $proc = Get-Process -Id $lk.pid -ErrorAction SilentlyContinue
      if ($proc) { $alive = $true }
    }
  } catch {}
  if ($alive) { throw 'RUNNING_TECH_PLAN_007P01.lock exists and pid is alive; refuse to start second TECH_PLAN_007P01 runner' }
}
$ver = & $Preferred --version
$quotedRunner = '"' + $Runner + '"'
$quotedExe = '"' + $Preferred + '"'
$argLine = '-X utf8 ' + $quotedRunner + ' --model gpt-6.2-astra --effort ultra --tier default --codex-exe ' + $quotedExe
$outLog = Join-Path $ScriptDir 'start_tech_plan_007p01.out.log'
$errLog = Join-Path $ScriptDir 'start_tech_plan_007p01.err.log'
$runnerProc = Start-Process -FilePath $Py -ArgumentList $argLine -WorkingDirectory $Root -WindowStyle Hidden -PassThru -RedirectStandardOutput $outLog -RedirectStandardError $errLog
$started = [ordered]@{
  time = (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  runner_proc_id = $runnerProc.Id
  official_exe = $Preferred
  official_version = "$ver"
  preferred_official = $Preferred
  used_preferred = $true
  workdir = $Root
  stage = 'TECH_PLAN_007P01'
  hop = 1
  model = 'gpt-6.2-astra'
  effort = 'ultra'
  tier = 'default'
  priority_forbidden = $true
  ignore_user_config = $true
  windows_sandbox_override = 'elevated'
  never_delete = $true
  new_session_not_resume = $true
  brief_sha256 = '2e7949a4f8272b65e6b2730f5bb43c2c948a87920d3cd5054f9dcfb0a16bb199'
  arg_line = $argLine
}
$started | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $ScriptDir 'START_TECH_PLAN_007P01_PROCESS.json') -Encoding UTF8
Write-Output ($started | ConvertTo-Json)
