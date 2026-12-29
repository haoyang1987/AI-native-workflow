$ErrorActionPreference = 'Stop'
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Root = (Resolve-Path (Join-Path $ScriptDir '..')).Path
$Preferred = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
$Py = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$Runner = Join-Path $ScriptDir 'run_revise_tech_plan.py'
$Forbidden = @(
  'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan',
  'C:\Users\Administrator\codex-runs\006_workflow_v2_impl',
  'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick',
  'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall',
  'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale',
  'C:\Users\Administrator\codex-runs\board_next',
  'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2',
  'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3',
  'C:\Users\Administrator\codex-runs\006_gemini_codex_trial'
)
$Expected = 'C:\Users\Administrator\codex-runs\006_workflow_v2_revise_techplan'
if ($Root -ne $Expected) { throw "refuse to start outside revise_techplan workdir: $Root" }
if ($Forbidden -contains $Root) { throw "refuse to start inside forbidden workdir: $Root" }

function Find-OfficialCodex {
  if (Test-Path -LiteralPath $Preferred) {
    $svcPref = Join-Path (Split-Path -Parent $Preferred) 'codex-windows-sandbox-service.exe'
    if (Test-Path -LiteralPath $svcPref) { return $Preferred }
  }
  $apps = 'C:\Program Files\WindowsApps'
  $found = @()
  if (Test-Path -LiteralPath $apps) {
    Get-ChildItem -LiteralPath $apps -Directory -ErrorAction SilentlyContinue |
      Where-Object { $_.Name -like 'OpenAI.Codex_*' } |
      ForEach-Object {
        $cand = Join-Path $_.FullName 'app\resources\codex.exe'
        $svc = Join-Path (Split-Path -Parent $cand) 'codex-windows-sandbox-service.exe'
        if ((Test-Path -LiteralPath $cand) -and (Test-Path -LiteralPath $svc)) {
          $found += $cand
        }
      }
  }
  if ($found.Count -gt 0) {
    return ($found | Sort-Object -Descending | Select-Object -First 1)
  }
  return $null
}

$Official = Find-OfficialCodex
if (-not $Official) { throw 'official Codex missing in WindowsApps' }
$Service = Join-Path (Split-Path -Parent $Official) 'codex-windows-sandbox-service.exe'
if (-not (Test-Path -LiteralPath $Service)) { throw "sandbox-service missing: $Service" }
if (-not (Test-Path -LiteralPath $Py)) { throw "python missing: $Py" }
if (-not (Test-Path -LiteralPath $Runner)) { throw "run_revise_tech_plan.py missing: $Runner" }
if (Test-Path -LiteralPath (Join-Path $Root 'RUNNING.lock')) { throw 'RUNNING.lock exists; refuse to start second REVISE_TECH_PLAN runner' }
$ver = & $Official --version
# Start-Process joins ArgumentList with spaces; quote paths that contain spaces.
# Avoid the automatic PowerShell process-id variable.
# Do not put full-width parentheses next to unbraced variable names.
$quotedRunner = '"' + $Runner + '"'
$quotedExe = '"' + $Official + '"'
$argLine = '-X utf8 ' + $quotedRunner + ' --model gpt-6.2-astra --effort ultra --tier default --codex-exe ' + $quotedExe
$outLog = Join-Path $ScriptDir 'start_revise_tech_plan.out.log'
$errLog = Join-Path $ScriptDir 'start_revise_tech_plan.err.log'
$runnerProc = Start-Process -FilePath $Py -ArgumentList $argLine -WorkingDirectory $Root -WindowStyle Hidden -PassThru -RedirectStandardOutput $outLog -RedirectStandardError $errLog
$started = [ordered]@{
  time = (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  runner_proc_id = $runnerProc.Id
  official_exe = $Official
  official_version = "$ver"
  preferred_official = $Preferred
  used_preferred = ($Official -eq $Preferred)
  workdir = $Root
  stage = 'REVISE_TECH_PLAN'
  hop = 1
  model = 'gpt-6.2-astra'
  effort = 'ultra'
  tier = 'default'
  priority_forbidden = $true
  arg_line = $argLine
}
$started | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $ScriptDir 'START_REVISE_TECH_PLAN_PROCESS.json') -Encoding UTF8
Write-Output ($started | ConvertTo-Json)
