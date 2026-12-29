$ErrorActionPreference = 'Stop'
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Root = (Resolve-Path (Join-Path $ScriptDir '..')).Path
$Official = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
$Service = Join-Path (Split-Path -Parent $Official) 'codex-windows-sandbox-service.exe'
$Py = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$Runner = Join-Path $ScriptDir 'run_modify_v05_brick.py'
$Forbidden = @(
  'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall',
  'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale',
  'C:\Users\Administrator\codex-runs\board_next',
  'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2',
  'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3'
)
$Expected = 'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick'
if ($Root -ne $Expected) { throw "refuse to start outside v0.5 brick workdir: $Root" }
if ($Forbidden -contains $Root) { throw "refuse to start inside forbidden workdir: $Root" }
if (-not (Test-Path -LiteralPath $Official)) { throw "official Codex missing: $Official" }
if (-not (Test-Path -LiteralPath $Service)) { throw "sandbox-service missing: $Service" }
if (-not (Test-Path -LiteralPath $Py)) { throw "python missing: $Py" }
if (-not (Test-Path -LiteralPath $Runner)) { throw "run_modify_v05_brick.py missing: $Runner" }
if (Test-Path -LiteralPath (Join-Path $Root 'RUNNING.lock')) { throw 'RUNNING.lock exists; refuse to start second v0.5 brick runner' }
if (Test-Path -LiteralPath (Join-Path $Root 'RUNNING_V05_BRICK.lock')) { throw 'RUNNING_V05_BRICK.lock exists; refuse to start second v0.5 brick runner' }
if (Test-Path -LiteralPath (Join-Path $Root 'RUNNING_V05.lock')) { throw 'RUNNING_V05.lock exists in brick workdir; refuse to reuse that name or start' }
$ver = & $Official --version
if ("$ver" -notmatch 'codex-cli 0\.171\.0-alpha\.13') { throw "unexpected official version: $ver" }
$outLog = Join-Path $ScriptDir 'start_modify_v05_brick.out.log'
$errLog = Join-Path $ScriptDir 'start_modify_v05_brick.err.log'
# Start-Process joins ArgumentList with spaces; quote paths that contain spaces.
# Avoid the automatic PowerShell process-id variable.
# Do not put full-width parentheses next to unbraced variable names.
$quotedRunner = '"' + $Runner + '"'
$quotedExe = '"' + $Official + '"'
$argLine = '-X utf8 ' + $quotedRunner + ' --model gpt-6.2-astra --effort ultra --tier default --codex-exe ' + $quotedExe
$runnerProc = Start-Process -FilePath $Py -ArgumentList $argLine -WorkingDirectory $Root -WindowStyle Hidden -PassThru -RedirectStandardOutput $outLog -RedirectStandardError $errLog
$started = [ordered]@{
  time = (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  runner_proc_id = $runnerProc.Id
  official_exe = $Official
  official_version = "$ver"
  workdir = $Root
  stage = 'MODIFY_V05_BRICK'
  hop = 1
  priority_forbidden = $true
  arg_line = $argLine
}
$started | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $ScriptDir 'START_MODIFY_V05_BRICK_PROCESS.json') -Encoding UTF8
Write-Output ($started | ConvertTo-Json)
