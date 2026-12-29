$ErrorActionPreference = 'Stop'
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Root = (Resolve-Path (Join-Path $ScriptDir '..')).Path
$Expected = 'C:\Users\Administrator\Documents\Codex\2026-11-29\006_workflow_v2_impl_v1_3_effect'
$Py = Join-Path $ScriptDir 'python-embed\python.exe'
$Runner = Join-Path $ScriptDir 'run_implement_v1_3_effect.py'
$LockPath = Join-Path $Root 'RUNNING_IMPLEMENT_v1_3_EFFECT.lock'
$Forbidden = @(
  'C:\Users\Administrator\codex-runs\006_workflow_v2_impl',
  'C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_2',
  'C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_3',
  'C:\Users\Administrator\codex-runs\006_workflow_v2_revise_techplan',
  'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan',
  'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan_v1_3',
  'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick',
  'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall',
  'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale',
  'C:\Users\Administrator\codex-runs\board_next',
  'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2',
  'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3',
  'C:\Users\Administrator\codex-runs\006_gemini_codex_trial',
  'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify',
  'C:\Users\Administrator\Documents\Codex\2026-11-26\board_next'
)
$ForbiddenExePrefixes = @(
  'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin',
  'C:\Users\Administrator\.local\bin'
)
if ($Root -ne $Expected) { throw "refuse to start outside impl_v1_3_effect workdir: $Root" }
if ($Forbidden -contains $Root) { throw "refuse to start inside forbidden workdir: $Root" }

$logon = @(Get-Process -Name LogonUI -ErrorAction SilentlyContinue)
if ($logon.Count -gt 0) { throw "LogonUI present count=$($logon.Count); refuse to start or unlock" }

function Find-OfficialCodex {
  $preferred = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
  if (Test-Path -LiteralPath $preferred) {
    $svcPref = Join-Path (Split-Path -Parent $preferred) 'codex-windows-sandbox-service.exe'
    if (Test-Path -LiteralPath $svcPref) { return $preferred }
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
if (-not $Official) { throw 'official Codex missing in WindowsApps on this home PC' }
foreach ($prefix in $ForbiddenExePrefixes) {
  if ($Official.StartsWith($prefix, [System.StringComparison]::OrdinalIgnoreCase)) {
    throw "refuse forbidden unofficial exe: $Official"
  }
}
$Service = Join-Path (Split-Path -Parent $Official) 'codex-windows-sandbox-service.exe'
if (-not (Test-Path -LiteralPath $Service)) { throw "sandbox-service missing: $Service" }
if (-not (Test-Path -LiteralPath $Py)) { throw "portable python missing: $Py" }
if (-not (Test-Path -LiteralPath $Runner)) { throw "run_implement_v1_3_effect.py missing: $Runner" }
if (Test-Path -LiteralPath $LockPath) {
  $alive = $false
  try {
    $lk = Get-Content -LiteralPath $LockPath -Raw | ConvertFrom-Json
    if ($lk.pid) {
      $proc = Get-Process -Id $lk.pid -ErrorAction SilentlyContinue
      if ($proc) { $alive = $true }
    }
  } catch {}
  if ($alive) { throw 'RUNNING_IMPLEMENT_v1_3_EFFECT.lock exists and pid is alive; refuse to start second runner' }
}
$ver = & $Official --version
$quotedRunner = '"' + $Runner + '"'
$quotedExe = '"' + $Official + '"'
$argLine = '-X utf8 ' + $quotedRunner + ' --model gpt-6.2-sol --effort max --tier default --codex-exe ' + $quotedExe
$outLog = Join-Path $ScriptDir 'start_implement_v1_3_effect.out.log'
$errLog = Join-Path $ScriptDir 'start_implement_v1_3_effect.err.log'
$runnerProc = Start-Process -FilePath $Py -ArgumentList $argLine -WorkingDirectory $Root -WindowStyle Hidden -PassThru -RedirectStandardOutput $outLog -RedirectStandardError $errLog
$started = [ordered]@{
  time = (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  runner_proc_id = $runnerProc.Id
  official_exe = $Official
  official_version = "$ver"
  used_windowsapps_official = $true
  python_exe = $Py
  workdir = $Root
  stage = 'IMPLEMENT_v1_3_EFFECT'
  hop = 1
  model = 'gpt-6.2-sol'
  effort = 'max'
  tier = 'default'
  priority_forbidden = $true
  ignore_user_config = $true
  windows_sandbox_override = 'elevated'
  sandbox_cli = 'workspace-write'
  never_delete = $true
  new_session_not_resume = $true
  lock_name = 'RUNNING_IMPLEMENT_v1_3_EFFECT.lock'
  machine = 'WIN-20261115RFX'
  machineId = '087ab802-b470-4619-a432-169f1d9776e8'
  machine_change_reason = 'Company PC BJQJPC-0853 has LogonUI.exe (locked); switched to home PC WIN-20261115RFX background Codex; no foreground, no unlock.'
  arg_line = $argLine
}
$jsonPath = Join-Path $ScriptDir 'START_IMPLEMENT_PROCESS.json'
$started | ConvertTo-Json | Set-Content -LiteralPath $jsonPath -Encoding UTF8
