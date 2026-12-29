$ErrorActionPreference = 'Continue'
$destDir = 'C:\Users\Administrator\codex-runs\_staging_006_techplan'
New-Item -ItemType Directory -Force -Path $destDir | Out-Null
$out = [ordered]@{}
$out.time = (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
$out.hostname = $env:COMPUTERNAME

$exes = @()
Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -like 'OpenAI.Codex_*' } |
  ForEach-Object {
    $cand = Join-Path $_.FullName 'app\resources\codex.exe'
    if (Test-Path -LiteralPath $cand) {
      $exes += [ordered]@{
        path = $cand
        pkg = $_.Name
        service = Test-Path -LiteralPath (Join-Path (Split-Path $cand) 'codex-windows-sandbox-service.exe')
      }
    }
  }
$out.official_exes = $exes

$pref = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
$out.pref_exists = Test-Path -LiteralPath $pref
if ($out.pref_exists) {
  $out.pref_version = (& $pref --version | Out-String).Trim()
  $out.sandbox_service_exists = Test-Path -LiteralPath (Join-Path (Split-Path $pref) 'codex-windows-sandbox-service.exe')
}

$mc = Join-Path $env:USERPROFILE '.codex\models_cache.json'
$out.models_cache_exists = Test-Path -LiteralPath $mc
$out.models_cache_path = $mc
if ($out.models_cache_exists) {
  $out.models_cache_bytes = (Get-Item -LiteralPath $mc).Length
}

$py = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$out.python_exists = Test-Path -LiteralPath $py
$out.python_path = $py

$base = 'C:\Users\Administrator\codex-runs'
$out.base_exists = Test-Path -LiteralPath $base
$names = @('006_workflow_v2_techplan','006_gameplay_v05_brick','006_gameplay_v05_wall','board_next')
$info = [ordered]@{}
foreach ($n in $names) {
  $d = Join-Path $base $n
  $item = [ordered]@{ exists = (Test-Path -LiteralPath $d) }
  if ($item.exists) {
    foreach ($lf in @('RUNNING.lock','RUNNING_V05_BRICK.lock','RUNNING_BOARD_NEXT.lock','HEADER_TECH_PLAN.json','EXIT_TECH_PLAN.json','EXIT_MODIFY_V05_BRICK.json','MEASUREMENTS_V05_BRICK.md','BRIEF_TECH_PLAN.md')) {
      $fp = Join-Path $d $lf
      if (Test-Path -LiteralPath $fp) {
        $fi = Get-Item -LiteralPath $fp
        $item[$lf] = [ordered]@{ length = $fi.Length; last_write = $fi.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz') }
      }
    }
  }
  $info[$n] = $item
}
$out.dirs = $info

$brick = 'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick'
$out.measurement_paths = @()
$out.exit_brick_paths = @()
if (Test-Path -LiteralPath $brick) {
  $out.measurement_paths = @(Get-ChildItem -LiteralPath $brick -Recurse -Filter 'MEASUREMENTS_V05_BRICK.md' -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName)
  $out.exit_brick_paths = @(Get-ChildItem -LiteralPath $brick -Recurse -Filter 'EXIT_MODIFY_V05_BRICK.json' -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName)
}

# Do not write into other task workdirs. Only list lock contents if present in suggested new dir or trial staging.
$newDir = 'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan'
if (Test-Path -LiteralPath (Join-Path $newDir 'RUNNING.lock')) {
  $out.newdir_lock_text = Get-Content -LiteralPath (Join-Path $newDir 'RUNNING.lock') -Raw -Encoding UTF8
}

$jsonPath = Join-Path $destDir 'probe_result.json'
($out | ConvertTo-Json -Depth 8) | Set-Content -LiteralPath $jsonPath -Encoding UTF8
Write-Output $jsonPath
