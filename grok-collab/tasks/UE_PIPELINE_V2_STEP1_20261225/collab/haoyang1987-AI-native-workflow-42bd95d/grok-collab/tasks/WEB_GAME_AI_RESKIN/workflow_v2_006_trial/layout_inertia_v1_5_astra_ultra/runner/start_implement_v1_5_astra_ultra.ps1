$ErrorActionPreference = 'Stop'
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Root = (Resolve-Path (Join-Path $ScriptDir '..')).Path
$Preferred = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
$Py = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$Runner = Join-Path $ScriptDir 'run_implement_v1_5_astra_ultra.py'
$Expected = 'C:\Users\Administrator\Documents\Codex\2026-12-01\006_layout_inertia_v1_5_astra_ultra'
if ($Root -ne $Expected) { throw "refuse to start outside layout inertia v1.5 astra ultra workdir: $Root" }
if (-not (Test-Path -LiteralPath $Preferred)) { throw "official Codex missing: $Preferred" }
if (-not (Test-Path -LiteralPath $Py)) { throw "python missing: $Py" }
if (-not (Test-Path -LiteralPath $Runner)) { throw "run_implement_v1_5_astra_ultra.py missing: $Runner" }
$LockPath = Join-Path $Root 'RUNNING_IMPLEMENT_v1_5_ASTRA_ULTRA.lock'
if (Test-Path -LiteralPath $LockPath) {
  $alive = $false
  try {
    $lk = Get-Content -LiteralPath $LockPath -Raw | ConvertFrom-Json
    if ($lk.pid) {
      $proc = Get-Process -Id $lk.pid -ErrorAction SilentlyContinue
      if ($proc) { $alive = $true }
    }
  } catch {}
  if ($alive) { throw 'RUNNING_IMPLEMENT_v1_5_ASTRA_ULTRA.lock exists and pid is alive; refuse to start second IMPLEMENT_v1_5_ASTRA_ULTRA runner' }
}
$ver = & $Preferred --version
$quotedRunner = '"' + $Runner + '"'
$quotedExe = '"' + $Preferred + '"'
$argLine = '-X utf8 ' + $quotedRunner + ' --model gpt-6.2-astra --effort ultra --tier default --codex-exe ' + $quotedExe
$outLog = Join-Path $ScriptDir 'start_implement_v1_5_astra_ultra.out.log'
$errLog = Join-Path $ScriptDir 'start_implement_v1_5_astra_ultra.err.log'
$runnerProc = Start-Process -FilePath $Py -ArgumentList $argLine -WorkingDirectory $Root -WindowStyle Hidden -PassThru -RedirectStandardOutput $outLog -RedirectStandardError $errLog
$started = [ordered]@{
  time = (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  runner_proc_id = $runnerProc.Id
  official_exe = $Preferred
  official_version = "$ver"
  preferred_official = $Preferred
  used_preferred = $true
  workdir = $Root
  stage = 'IMPLEMENT_v1_5_ASTRA_ULTRA'
  hop = 1
  model = 'gpt-6.2-astra'
  effort = 'ultra'
  tier = 'default'
  priority_forbidden = $true
  ignore_user_config = $true
  windows_sandbox_override = 'elevated'
  never_delete = $true
  new_session_not_resume = $true
  brief_sha256 = '5a35628f85e96971178a7d3f8ffc8ca8fe5dd1d38a982d1db4709c0d5f6f3e8e'
  arg_line = $argLine
}
$started | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $ScriptDir 'START_IMPLEMENT_v1_5_ASTRA_ULTRA_PROCESS.json') -Encoding UTF8
Write-Output ($started | ConvertTo-Json)
