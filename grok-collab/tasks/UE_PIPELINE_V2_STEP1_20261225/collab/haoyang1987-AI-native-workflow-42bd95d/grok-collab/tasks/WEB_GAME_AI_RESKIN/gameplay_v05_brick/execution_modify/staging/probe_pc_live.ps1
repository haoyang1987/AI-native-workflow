$ErrorActionPreference = 'Continue'
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output '======= OFFICIAL EXE ======='
$Official = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
$Service = Join-Path (Split-Path -Parent $Official) 'codex-windows-sandbox-service.exe'
Write-Output ('official_exists=' + (Test-Path -LiteralPath $Official))
Write-Output ('service_exists=' + (Test-Path -LiteralPath $Service))
if (Test-Path -LiteralPath $Official) {
  $item = Get-Item -LiteralPath $Official
  Write-Output ('official_length=' + $item.Length)
  Write-Output ('official_mtime=' + $item.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'))
  try { Write-Output ('official_version=' + (& $Official --version)) } catch { Write-Output ('official_version_error=' + $_) }
}
if (Test-Path -LiteralPath $Service) {
  $sitem = Get-Item -LiteralPath $Service
  Write-Output ('service_length=' + $sitem.Length)
}
Write-Output '======= OPENAI CODEX PACKAGES ======='
Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -like 'OpenAI.Codex_*' } | ForEach-Object {
  $exe = Join-Path $_.FullName 'app\resources\codex.exe'
  $svc = Join-Path $_.FullName 'app\resources\codex-windows-sandbox-service.exe'
  Write-Output ('pkg=' + $_.Name + ' exe=' + (Test-Path -LiteralPath $exe) + ' svc=' + (Test-Path -LiteralPath $svc))
}

Write-Output '======= CODEX PROCS ======='
Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'codex|Codex' } | ForEach-Object {
  Write-Output ('PID=' + $_.ProcessId + ' PPID=' + $_.ParentProcessId + ' NAME=' + $_.Name)
  Write-Output $_.CommandLine
  Write-Output '----'
}

Write-Output '======= SESSION 01a21797 / 01a21aff IN CMDLINE ======='
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -and ($_.CommandLine -match '01a21797|01a21aff|board_next|006_gameplay_v05') } | ForEach-Object {
  Write-Output ('PID=' + $_.ProcessId + ' NAME=' + $_.Name)
  Write-Output $_.CommandLine
  Write-Output '----'
}

Write-Output '======= BOARD_NEXT LOCKS (read only) ======='
$board = 'C:\Users\Administrator\codex-runs\board_next'
Write-Output ('board_exists=' + (Test-Path -LiteralPath $board))
Get-ChildItem -Path $board -Recurse -Force -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'RUNNING|lock|LOCK' } | ForEach-Object {
  Write-Output ('BOARDLOCK ' + $_.FullName + ' len=' + $_.Length + ' mtime=' + $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'))
}
$boardLock = Join-Path $board 'RUNNING_BOARD_NEXT.lock'
if (Test-Path -LiteralPath $boardLock) {
  Write-Output '--- RUNNING_BOARD_NEXT.lock content ---'
  Get-Content -LiteralPath $boardLock -Raw
}

Write-Output '======= V05_WALL LOCKS (read only) ======='
$wall = 'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall'
Write-Output ('wall_exists=' + (Test-Path -LiteralPath $wall))
Get-ChildItem -Path $wall -Force -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'RUNNING|lock|LOCK|HEADER|EXIT|STATUS' } | ForEach-Object {
  Write-Output ('WALL ' + $_.Name + ' len=' + $_.Length + ' mtime=' + $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'))
}
Write-Output '======= V05_WALL TOP ======='
Get-ChildItem -Path $wall -Force -ErrorAction SilentlyContinue | ForEach-Object {
  Write-Output (($_.Mode) + ' ' + $_.Name + ' ' + $_.Length)
}

Write-Output '======= V05_WALL APP SHAS (read only) ======='
$sha = [System.Security.Cryptography.SHA256]::Create()
function Show-Sha($path) {
  if (-not (Test-Path -LiteralPath $path)) { Write-Output ("MISSING " + $path); return }
  $fs = [System.IO.File]::OpenRead($path)
  try {
    $hash = [System.BitConverter]::ToString($sha.ComputeHash($fs)).Replace('-', '').ToLowerInvariant()
  } finally { $fs.Close() }
  $item = Get-Item -LiteralPath $path
  Write-Output ('SHA ' + $path + ' ' + $hash + ' len=' + $item.Length)
}
Show-Sha (Join-Path $wall 'app\config.json')
Show-Sha (Join-Path $wall 'app\src\layout.js')
Show-Sha (Join-Path $wall 'app\src\art.js')
Show-Sha (Join-Path $wall 'app\src\sim.js')

Write-Output '======= V05_BRICK DEST ======='
$brick = 'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick'
Write-Output ('brick_exists=' + (Test-Path -LiteralPath $brick))
if (Test-Path -LiteralPath $brick) {
  Get-ChildItem -Path $brick -Force -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ('BRICK ' + $_.Name) }
}

Write-Output '======= TEMP PROBE ======='
$probe = 'C:\Users\Administrator\codex-runs\_probe_v05_brick.ps1'
Write-Output ('temp_probe_exists=' + (Test-Path -LiteralPath $probe))
if (Test-Path -LiteralPath $probe) {
  $pitem = Get-Item -LiteralPath $probe
  Write-Output ('temp_probe_len=' + $pitem.Length + ' mtime=' + $pitem.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'))
}

Write-Output '======= PYTHON ======='
$Py = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
Write-Output ('python_exists=' + (Test-Path -LiteralPath $Py))
if (Test-Path -LiteralPath $Py) { Write-Output ('python_version=' + (& $Py --version)) }

Write-Output '======= CHROME (info only, do not touch) ======='
Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'chrome|msedge' } | ForEach-Object {
  Write-Output ('PID=' + $_.ProcessId + ' NAME=' + $_.Name)
}

Write-Output '======= DONE ======='
