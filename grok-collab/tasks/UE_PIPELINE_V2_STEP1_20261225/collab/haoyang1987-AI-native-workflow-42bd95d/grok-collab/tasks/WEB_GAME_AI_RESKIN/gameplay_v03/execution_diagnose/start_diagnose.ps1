$ErrorActionPreference = 'Stop'
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Root = (Resolve-Path (Join-Path $ScriptDir '..')).Path
$Official = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
$Service = Join-Path (Split-Path -Parent $Official) 'codex-windows-sandbox-service.exe'
$Py = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$Runner = Join-Path $ScriptDir 'run_diagnose.py'
if (-not (Test-Path -LiteralPath $Official)) { throw "official Codex missing: $Official" }
if (-not (Test-Path -LiteralPath $Service)) { throw "sandbox-service missing: $Service" }
if (-not (Test-Path -LiteralPath $Py)) { throw "python missing: $Py" }
if (-not (Test-Path -LiteralPath $Runner)) { throw "run_diagnose.py missing: $Runner" }
if (Test-Path -LiteralPath (Join-Path $Root 'RUNNING.lock')) { throw 'RUNNING.lock exists; refuse to start second runner' }
$ver = & $Official --version
if ("$ver" -notmatch 'codex-cli 0\.171\.0-alpha\.13') { throw "unexpected official version: $ver" }
$outLog = Join-Path $ScriptDir 'start_diagnose.out.log'
$errLog = Join-Path $ScriptDir 'start_diagnose.err.log'
# Start-Process joins ArgumentList with spaces; quote paths that contain spaces.
# Avoid the automatic PowerShell process-id variable.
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
  stage = 'DIAGNOSE'
  arg_line = $argLine
}
$started | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $ScriptDir 'START_DIAGNOSE_PROCESS.json') -Encoding UTF8
Write-Output ($started | ConvertTo-Json)
