# r6 deadline inspect — read only
$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6'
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
  'EXIT_G1_FLAIL_r6.json',
  'EXIT_G1_FLAIL_r6.validation.json',
  'STATUS.md',
  'ASK_G1_FLAIL_r6.json',
  'logs\RUNNER_G1_FLAIL_r6_DONE.flag',
  'logs\CAPACITY_EXHAUSTED.flag',
  'logs\HEADER_G1_FLAIL_r6.txt',
  'logs\SESSION_G1_FLAIL_r6_START.txt',
  'logs\VALIDATE.err.log',
  'logs\RUNNER_G1_FLAIL_r6.log',
  'out\K2_006A01_g1_flail_L7.mp4',
  'work\K2_006A01_greybox_g1_flail.blend',
  'qa\blender_version.json',
  'qa\flail_setup.json',
  'qa\flail_bake.json',
  'qa\furniture_break.json',
  'qa\cache_probe.json',
  'qa\base_sha_before.json',
  'qa\base_sha_after.json',
  'qa\K2_006A01_g1_flail_collision_summary.json',
  'qa\greybox_review.json',
  'qa\g5_playback.json',
  'qa\camera_vs_ref.json',
  'BRIEF.md',
  'run_live_playback.py'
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
    Select-Object -First 50 |
    ForEach-Object { Write-Output ("LOG {0} {1} {2} sha={3}" -f $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $_.Length, $_.Name, (Get-Sha256 $_.FullName)) }
} else { Write-Output 'NO_LOGS_DIR' }

Write-Output '=== recent files under W (mtime desc, top 80) ==='
if (Test-Path -LiteralPath $W) {
  Get-ChildItem -LiteralPath $W -Recurse -File -ErrorAction SilentlyContinue |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 80 |
    ForEach-Object { Write-Output ("{0} {1} {2}" -f $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $_.Length, $_.FullName.Substring($W.Length+1)) }
}

$pids = @(49588, 50064, 46016, 46996, 48828)
Write-Output '=== lock pids ==='
foreach ($procId in $pids) {
  $p = Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($p) { Write-Output ("ALIVE name={0} id={1} start={2} cpu={3}s ws={4}MB path={5}" -f $p.Name,$p.Id,$p.StartTime.ToString('yyyy-MM-dd HH:mm:ss'),[math]::Round($p.CPU,1),[math]::Round($p.WorkingSet64/1MB,1),$p.Path) } else { Write-Output ("DEAD id={0}" -f $procId) }
}

Write-Output '=== related processes ==='
try {
  Get-CimInstance Win32_Process | Where-Object {
    $_.Name -match 'codex|mcp-for-blender|blender|ffplay|node|ChatGPT' -or $_.ProcessId -in $pids -or $_.ParentProcessId -in $pids -or ($_.CommandLine -and $_.CommandLine -match 'g1_flail_r6|EXIT_G1_FLAIL_r6|K2_006A01_greybox_g1_flail_r6|blender-5.2.4|01a1e336')
  } | ForEach-Object {
    $cl = if ($_.CommandLine) { $_.CommandLine } else { '' }
    if ($cl.Length -gt 400) { $cl = $cl.Substring(0,400) + '...' }
    Write-Output ("CIM name={0} pid={1} parent={2} start={3} exe={4} cmd={5}" -f $_.Name,$_.ProcessId,$_.ParentProcessId,$_.CreationDate,$_.ExecutablePath,$cl)
  }
} catch { Write-Output ("CIM_FAIL " + $_) }

Write-Output '=== port 9876 ==='
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }

Write-Output '=== blender 5.2.4 host ==='
$b524 = 'C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
$b521 = 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
Write-Output ('B524_EXISTS=' + (Test-Path -LiteralPath $b524) + ' sha=' + (Get-Sha256 $b524))
Write-Output ('B521_EXISTS=' + (Test-Path -LiteralPath $b521) + ' sha=' + (Get-Sha256 $b521))

Write-Output '=== FROZEN SHA ==='
$rows = @(
  @('R2_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\K2_006A01_greybox_g1_flail.blend','d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'),
  @('R2_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\out\K2_006A01_g1_flail_L7.mp4','493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50'),
  @('R2_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\EXIT_G1_FLAIL_r2.json','e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748'),
  @('R3_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\EXIT_G1_FLAIL_r3.json','d84d805432b0cdc330b105ab4688addec7ac872b4878c8714e9f03a10eef5ce7'),
  @('R3_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\work\K2_006A01_greybox_g1_flail.blend','c92de9eed1212011a131653e5346112c8ae8a9a18390e6a7656e56e180a6e93a'),
  @('R3_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\out\K2_006A01_g1_flail_L7.mp4','d192e3b1aa9c76aed98bb450c32565a7d86458f3bec1122a84e0575fb23b5578'),
  @('R1_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\EXIT_G1_FLAIL.json','24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d'),
  @('R4_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4\EXIT_G1_FLAIL_r4.json','085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6'),
  @('R5_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5\EXIT_G1_FLAIL_r5.json','fe624357adc61e5ef32c97c3d711c69f4786ba508a98ac5ae2178f33e38f7aec'),
  @('R5_VAL','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5\EXIT_G1_FLAIL_r5.validation.json','611ebb29c3ebde246dedceb4cf71007c59d6c8e156352577506822899ad79e02'),
  @('G1_PHYS_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\work\K2_006A01_greybox_g1_phys.blend','3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'),
  @('G1_PHYS_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\out\K2_006A01_g1_phys_L7.mp4','80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'),
  @('G1_PHYS_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\EXIT_G1_PHYS.json','db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c'),
  @('MOTHER_ASSEMBLED','C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend','9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'),
  @('MOTHER_MODULES','C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_modules_v3e_r9.blend','17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'),
  @('BRIEF_R6_SRC','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6\BRIEF.md','3996816ee6368b70cc36a03c472c886a1af4a076a1c808fca113442338ce5602'),
  @('K2_MD','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6\_rules\K2.md','6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'),
  @('AGENTS_MD','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6\_rules\AGENTS.md','d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96'),
  @('G5_SCRIPT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6\run_live_playback.py','a4e8169d0bf89d9f1c459af693d6fb0ece24d4bc067b1cad43d226115fb63d63')
)
foreach ($r in $rows) {
  $sha = Get-Sha256 $r[1]
  $ok = if ($sha -eq $r[2]) { 'OK' } else { 'MISMATCH_OR_MISSING' }
  $exists = Test-Path -LiteralPath $r[1]
  $mtime = if ($exists) { (Get-Item -LiteralPath $r[1]).LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss') } else { 'NA' }
  Write-Output ("{0} {1} exists={2} mtime={3} sha={4} expected={5}" -f $ok, $r[0], $exists, $mtime, $sha, $r[2])
}

Write-Output '=== DONE ==='
