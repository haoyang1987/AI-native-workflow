# r8 deadline inspect — read only; do not kill processes
$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
Write-Output ('NOW=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Write-Output ('HOST=' + $env:COMPUTERNAME)
Write-Output ('W_EXISTS=' + (Test-Path -LiteralPath $W))

Write-Output '=== PC LOCK ==='
$lockPath = Join-Path $W 'RUNNING.lock'
if (Test-Path -LiteralPath $lockPath) {
  $li = Get-Item -LiteralPath $lockPath
  Write-Output ('LOCK_PRESENT bytes=' + $li.Length + ' mtime=' + $li.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'))
  Get-Content $lockPath -Raw
} else { Write-Output 'NO_PC_LOCK' }

Write-Output '=== FLAGS / EXIT / ASK / FILM ==='
foreach ($f in @(
  'EXIT_G1_FLAIL_r8.json',
  'EXIT_G1_FLAIL_r8.validation.json',
  'STATUS.md',
  'ASK_G1_FLAIL_r8.json',
  'logs\RUNNER_G1_FLAIL_r8_DONE.flag',
  'logs\CAPACITY_EXHAUSTED.flag',
  'logs\HEADER_G1_FLAIL_r8.txt',
  'logs\SESSION_G1_FLAIL_r8_START.txt',
  'logs\VALIDATE.err.log',
  'logs\VALIDATE.out.log',
  'logs\RUNNER_G1_FLAIL_r8.log',
  'logs\runner_stdout.log',
  'logs\POST.out.log',
  'out\K2_006A01_g1_flail_L7.mp4',
  'work\K2_006A01_greybox_g1_flail.blend',
  'qa\blender_version.json',
  'qa\flail_setup.json',
  'qa\flail_bake.json',
  'qa\furniture_break.json',
  'qa\wall_impact.json',
  'qa\hero_wall_mesh_overlap.json',
  'qa\cache_probe.json',
  'qa\base_sha_before.json',
  'qa\base_sha_after.json',
  'qa\K2_006A01_g1_flail_collision_summary.json',
  'qa\greybox_review.json',
  'qa\g5_playback.json',
  'qa\camera_vs_ref.json',
  'BRIEF.md',
  'run_live_playback.py',
  '_rules\AGENTS.md',
  '_rules\K2.md'
)) {
  $p = Join-Path $W $f
  if (Test-Path -LiteralPath $p) {
    $i = Get-Item -LiteralPath $p
    Write-Output ("PRESENT {0} bytes={1} mtime={2} sha={3}" -f $f, $i.Length, $i.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), (Get-Sha256 $p))
  } else {
    Write-Output ("MISSING {0}" -f $f)
  }
}

Write-Output '=== EXIT bak / validation variants ==='
if (Test-Path -LiteralPath $W) {
  Get-ChildItem -LiteralPath $W -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Name -match 'EXIT|ASK|STATUS|DONE|FAIL' } |
    ForEach-Object { Write-Output ("ROOT {0} bytes={1} mtime={2} sha={3}" -f $_.Name, $_.Length, $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), (Get-Sha256 $_.FullName)) }
}

Write-Output '=== logs dir ==='
$logDir = Join-Path $W 'logs'
if (Test-Path -LiteralPath $logDir) {
  Get-ChildItem -LiteralPath $logDir -File -ErrorAction SilentlyContinue |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 80 |
    ForEach-Object { Write-Output ("LOG {0} {1} {2} sha={3}" -f $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $_.Length, $_.Name, (Get-Sha256 $_.FullName)) }
} else { Write-Output 'NO_LOGS_DIR' }

Write-Output '=== qa dir ==='
$qaDir = Join-Path $W 'qa'
if (Test-Path -LiteralPath $qaDir) {
  Get-ChildItem -LiteralPath $qaDir -Recurse -File -ErrorAction SilentlyContinue |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 100 |
    ForEach-Object { Write-Output ("QA {0} {1} {2} sha={3}" -f $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $_.Length, $_.FullName.Substring($W.Length+1), (Get-Sha256 $_.FullName)) }
} else { Write-Output 'NO_QA_DIR' }

Write-Output '=== recent files under W (mtime desc, top 100) ==='
if (Test-Path -LiteralPath $W) {
  Get-ChildItem -LiteralPath $W -Recurse -File -ErrorAction SilentlyContinue |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 100 |
    ForEach-Object { Write-Output ("{0} {1} {2}" -f $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $_.Length, $_.FullName.Substring($W.Length+1)) }
}

$pids = @(50664, 52900, 41840, 37416, 51304)
Write-Output '=== lock pids ==='
foreach ($procId in $pids) {
  $p = Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($p) { Write-Output ("ALIVE name={0} id={1} start={2} cpu={3}s ws={4}MB path={5}" -f $p.Name,$p.Id,$p.StartTime.ToString('yyyy-MM-dd HH:mm:ss'),[math]::Round($p.CPU,1),[math]::Round($p.WorkingSet64/1MB,1),$p.Path) } else { Write-Output ("DEAD id={0}" -f $procId) }
}

Write-Output '=== related processes ==='
try {
  Get-CimInstance Win32_Process | Where-Object {
    $_.Name -match 'codex|mcp-for-blender|blender|ffplay|node|ChatGPT' -or $_.ProcessId -in $pids -or $_.ParentProcessId -in $pids -or ($_.CommandLine -and $_.CommandLine -match 'g1_flail_r8|EXIT_G1_FLAIL_r8|K2_006A01_greybox_g1_flail_r8|blender-5.2.4|01a1e415')
  } | ForEach-Object {
    $cl = if ($_.CommandLine) { $_.CommandLine } else { '' }
    if ($cl.Length -gt 400) { $cl = $cl.Substring(0,400) + '...' }
    Write-Output ("CIM name={0} pid={1} parent={2} start={3} exe={4} cmd={5}" -f $_.Name,$_.ProcessId,$_.ParentProcessId,$_.CreationDate,$_.ExecutablePath,$cl)
  }
} catch { Write-Output ("CIM_FAIL " + $_) }

Write-Output '=== port 9876 ==='
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }

Write-Output '=== FROZEN SHA ==='
$rows = @(
  @('R7_BLEND_START','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7\work\K2_006A01_greybox_g1_flail.blend','78b11bea815866381f9209848211c01e75a4ff2ec270f745b5eef0581bd103ab'),
  @('R7_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7\EXIT_G1_FLAIL_r7.json','036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce'),
  @('R7_VAL','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7\EXIT_G1_FLAIL_r7.validation.json','396f2bd3b2145cd3bcab308cd7a54ba7a1b972aba2cdc2041e9f13f6c5344044'),
  @('R2_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\out\K2_006A01_g1_flail_L7.mp4','493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50'),
  @('R2_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\EXIT_G1_FLAIL_r2.json','e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748'),
  @('MOTHER_ASSEMBLED','C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend','9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'),
  @('MOTHER_MODULES','C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_modules_v3e_r9.blend','17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'),
  @('BRIEF_R8','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8\BRIEF.md','0619fc06ed0852532b66dd891b7a77cc6413b172aae1968783e5db0b8f57a5c7'),
  @('K2_MD','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8\_rules\K2.md','6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'),
  @('AGENTS_MD','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8\_rules\AGENTS.md','d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96'),
  @('G5_SCRIPT_R8','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8\run_live_playback.py','bdd27e85c106d27ec3e324b6603f089cfd3cb3b43258f0e629c5e97f5c6281df')
)
foreach ($r in $rows) {
  $sha = Get-Sha256 $r[1]
  $ok = if ($sha -eq $r[2]) { 'OK' } else { 'MISMATCH_OR_MISSING' }
  $exists = Test-Path -LiteralPath $r[1]
  $mtime = if ($exists) { (Get-Item -LiteralPath $r[1]).LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss') } else { 'NA' }
  Write-Output ("{0} {1} exists={2} mtime={3} sha={4} expected={5}" -f $ok, $r[0], $exists, $mtime, $sha, $r[2])
}

Write-Output '=== DONE ==='
