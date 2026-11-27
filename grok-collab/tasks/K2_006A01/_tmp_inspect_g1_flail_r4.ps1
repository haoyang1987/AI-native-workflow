$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output ('HOST=' + $env:COMPUTERNAME)

Write-Output '=== RUNNING.lock under k2_replica ==='
Get-ChildItem -Path 'C:\Users\Administrator\k2_replica' -Filter 'RUNNING.lock' -Recurse -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ('FOUND_LOCK ' + $_.FullName + ' mtime=' + $_.LastWriteTime.ToString('s')) }
$paths = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_stitch_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\RUNNING.lock'
)
foreach ($p in $paths) { if (Test-Path $p) { Write-Output ('LOCK_EXISTS ' + $p); Get-Content $p -Raw } else { Write-Output ('LOCK_ABSENT ' + $p) } }

Write-Output '=== W r4 / r3 / stage dirs ==='
foreach ($d in @(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4',
  'C:\Users\Administrator\k2_replica\_g1_flail_r4_stage',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3',
  'C:\Users\Administrator\k2_replica\_g1_flail_r3_stage'
)) {
  if (Test-Path $d) { Write-Output ('DIR_EXISTS ' + $d) } else { Write-Output ('DIR_ABSENT ' + $d) }
}

Write-Output '=== port 9876 ==='
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }

Write-Output '=== processes of interest ==='
foreach ($n in @('blender','ffplay','codex','mcp-for-blender','ChatGPT','Echo')) {
  $ps = Get-Process -Name $n -ErrorAction SilentlyContinue
  if ($ps) { $ps | ForEach-Object { Write-Output ('PROC name={0} pid={1} start={2} path={3}' -f $_.Name,$_.Id,$_.StartTime,$_.Path) } }
  else { Write-Output ('PROC_NONE ' + $n) }
}
foreach ($pid in @(20640,36816,9444,1744,14312,28764,6772)) {
  $p = Get-Process -Id $pid -ErrorAction SilentlyContinue
  if ($p) { Write-Output ('KNOWN_PID_ALIVE name={0} pid={1} start={2} path={3}' -f $p.Name,$p.Id,$p.StartTime,$p.Path) } else { Write-Output ('KNOWN_PID_ABSENT ' + $pid) }
}

Write-Output '=== command lines containing flail/blender/codex exec/9876 ==='
Get-CimInstance Win32_Process | Where-Object {
  $_.CommandLine -and (
    $_.CommandLine -match 'g1_flail|mcp_bg_host|mcp-for-blender|9876|run_codex_g1_flail|EXIT_G1_FLAIL'
  )
} | ForEach-Object {
  Write-Output ('CMDLINE pid={0} name={1} ppid={2} line={3}' -f $_.ProcessId,$_.Name,$_.ParentProcessId,$_.CommandLine)
}

Write-Output '=== frozen SHA checks ==='
$rows = @(
  @('R2_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\K2_006A01_greybox_g1_flail.blend','d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'),
  @('R2_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\out\K2_006A01_g1_flail_L7.mp4','493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50'),
  @('R2_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\EXIT_G1_FLAIL_r2.json','e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748'),
  @('R2_VAL','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\EXIT_G1_FLAIL_r2.validation.json','feb9e981f64833a899ebc8fb1b5d601ece6ac44727f1ce191be114fe2247e83f'),
  @('R2_STATUS','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\STATUS.md','9b7d86be9f6fd3c80826f5cd3cb1a42b0488f08c7db06673dfa19ebe9bd1b47c'),
  @('R3_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\EXIT_G1_FLAIL_r3.json','d84d805432b0cdc330b105ab4688addec7ac872b4878c8714e9f03a10eef5ce7'),
  @('R3_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\out\K2_006A01_g1_flail_L7.mp4','d192e3b1aa9c76aed98bb450c32565a7d86458f3bec1122a84e0575fb23b5578'),
  @('R3_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\work\K2_006A01_greybox_g1_flail.blend','c92de9eed1212011a131653e5346112c8ae8a9a18390e6a7656e56e180a6e93a'),
  @('R3_VAL','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\EXIT_G1_FLAIL_r3.validation.json','94b901a2387f5111fd5eec25496e316f245dee301f238fa855b7c2d1974a5920'),
  @('R1_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\EXIT_G1_FLAIL.json','24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d'),
  @('R1_VAL','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\EXIT_G1_FLAIL.validation.json','b5515af803fb53ed71ccc349c867c955c3d370044ee55f102a88975c537a0998'),
  @('R1_STATUS','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\STATUS.md','8618c0663c93e9908ffcaaf1fb3642fa61abbbb9c94801e10dd684289108fd3e'),
  @('R1_EXIT_BAK','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\EXIT_G1_FLAIL.json.bak_20261113_234157','c7b64ef289fa8b13eee40126918de2cf1d9c5b79a72eee46ab3808e293ee5f00'),
  @('G1P_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\work\K2_006A01_greybox_g1_phys.blend','3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'),
  @('G1P_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\out\K2_006A01_g1_phys_L7.mp4','80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'),
  @('G1P_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\EXIT_G1_PHYS.json','db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c'),
  @('G1P_EXIT_G5','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\EXIT_G1_PHYS_G5.json','58dc182cd86394d752f59f0e845a9a3d3cd40214b5067afde26e5c019688656c'),
  @('G1P_CAM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\qa\camera_vs_ref.json','a487f6ebeaa0a58a5ad52d0a2c6f6db67d847c5c83c6189daf4109a4e084f2ca'),
  @('MOTHER_A','C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend','9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'),
  @('MOTHER_M','C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_modules_v3e_r9.blend','17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'),
  @('REF','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\ref\1614_3588154883786494088.mp4','42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671')
)
foreach ($r in $rows) {
  $got = Get-Sha256 $r[1]
  $ok = if ($got -eq $r[2]) { 'OK' } else { 'MISMATCH' }
  Write-Output ("{0} {1} {2}" -f $r[0], $ok, $got)
}

Write-Output '=== r2 assets / modules presence ==='
foreach ($p in @(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\assets\C18',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\assets\assets\C18',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\K2_SCN01_modules_v3e_r9.blend',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\ref\K2_006A01_shotlist.json'
)) { if (Test-Path $p) { Write-Output ('EXISTS ' + $p) } else { Write-Output ('ABSENT ' + $p) } }

Write-Output 'INSPECT_DONE'
