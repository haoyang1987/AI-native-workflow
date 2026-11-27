$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$out = 'C:\Users\Administrator\k2_replica\_tmp_inspect_g1_flail_r5_pre.out.txt'
function W([string]$m){ $m | Tee-Object -FilePath $out -Append }

if (Test-Path $out) { Remove-Item -LiteralPath $out -Force }
W ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
W ('COMPUTERNAME=' + $env:COMPUTERNAME)
W ('USER=' + $env:USERNAME)

W '=== blender 5.2.4 portable ==='
$b524dir = 'C:\Users\Administrator\blender\blender-5.2.4-windows-x64'
$b524exe = Join-Path $b524dir 'blender.exe'
$b524zip = 'C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip'
W ('DIR_EXISTS=' + (Test-Path $b524dir))
W ('EXE_EXISTS=' + (Test-Path $b524exe))
W ('ZIP_EXISTS=' + (Test-Path $b524zip))
if (Test-Path $b524zip) {
  $zi = Get-Item $b524zip
  W ('ZIP_BYTES=' + $zi.Length)
  W ('ZIP_SHA=' + (Get-Sha256 $b524zip))
  W ('ZIP_MTIME=' + $zi.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz'))
}
if (Test-Path $b524exe) {
  $ei = Get-Item $b524exe
  W ('EXE_MTIME=' + $ei.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz'))
  W ('EXE_BYTES=' + $ei.Length)
  $ver = & $b524exe --version 2>&1 | Out-String
  W '--- --version ---'
  W $ver.TrimEnd()
}

W '=== blender 5.2.1 install (do not touch) ==='
$b521dir = 'C:\Program Files\Blender Foundation\Blender 5.2'
$b521exe = Join-Path $b521dir 'blender.exe'
W ('DIR_EXISTS=' + (Test-Path $b521dir))
W ('EXE_EXISTS=' + (Test-Path $b521exe))
if (Test-Path $b521dir) {
  $di = Get-Item $b521dir
  W ('DIR_MTIME=' + $di.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz'))
}
if (Test-Path $b521exe) {
  $ei = Get-Item $b521exe
  W ('EXE_MTIME=' + $ei.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz'))
  W ('EXE_BYTES=' + $ei.Length)
  W ('EXE_SHA=' + (Get-Sha256 $b521exe))
  $ver = & $b521exe --version 2>&1 | Out-String
  W '--- 5.2.1 --version ---'
  W $ver.TrimEnd()
}

W '=== other blender dirs ==='
@(
  'C:\Users\Administrator\blender',
  'C:\Program Files\Blender Foundation',
  'C:\Program Files (x86)\Steam\steamapps\common\Blender'
) | ForEach-Object {
  if (Test-Path $_) {
    Get-ChildItem $_ -ErrorAction SilentlyContinue | ForEach-Object { W ('ENTRY ' + $_.FullName) }
  } else { W ('ABSENT ' + $_) }
}

W '=== W dirs ==='
@(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5',
  'C:\Users\Administrator\k2_replica\_g1_flail_r5_stage',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4',
  'C:\Users\Administrator\k2_replica\_g1_flail_r4_stage'
) | ForEach-Object { W (('EXISTS=' + (Test-Path $_)) + ' ' + $_) }

W '=== locks ==='
@(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\RUNNING.lock'
) | ForEach-Object { if (Test-Path $_) { W ('LOCK_EXISTS ' + $_); Get-Content $_ -Raw | ForEach-Object { W $_ } } else { W ('LOCK_ABSENT ' + $_) } }

W '=== frozen SHAs ==='
$rows = @(
  @('R2_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\K2_006A01_greybox_g1_flail.blend','d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'),
  @('R2_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\out\K2_006A01_g1_flail_L7.mp4','493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50'),
  @('R2_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\EXIT_G1_FLAIL_r2.json','e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748'),
  @('R4_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4\EXIT_G1_FLAIL_r4.json','085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6'),
  @('R4_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4\work\K2_006A01_greybox_g1_flail.blend','d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'),
  @('R4_VAL','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4\EXIT_G1_FLAIL_r4.validation.json',''),
  @('R3_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\EXIT_G1_FLAIL_r3.json','d84d805432b0cdc330b105ab4688addec7ac872b4878c8714e9f03a10eef5ce7'),
  @('R3_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\out\K2_006A01_g1_flail_L7.mp4','d192e3b1aa9c76aed98bb450c32565a7d86458f3bec1122a84e0575fb23b5578'),
  @('R3_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\work\K2_006A01_greybox_g1_flail.blend','c92de9eed1212011a131653e5346112c8ae8a9a18390e6a7656e56e180a6e93a'),
  @('R1_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\EXIT_G1_FLAIL.json','24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d'),
  @('G1P_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\work\K2_006A01_greybox_g1_phys.blend','3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'),
  @('G1P_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\out\K2_006A01_g1_phys_L7.mp4','80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'),
  @('MOTHER_A','C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend','9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'),
  @('MOTHER_M','C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_modules_v3e_r9.blend','17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'),
  @('REF','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\ref\1614_3588154883786494088.mp4','42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671')
)
foreach ($r in $rows) {
  $got = Get-Sha256 $r[1]
  if ($r[2] -eq '') { W ("{0} SHA={1}" -f $r[0], $got) }
  else {
    $ok = if ($got -eq $r[2]) { 'OK' } else { 'MISMATCH' }
    W ("{0} {1} {2}" -f $r[0], $ok, $got)
  }
}

W '=== C18 r2 ==='
if (Test-Path 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\assets\C18') { W 'R2_C18_EXISTS' } else { W 'R2_C18_MISSING' }

W '=== port 9876 ==='
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { W ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } } else { W 'PORT9876_FREE' }

W '=== blender processes ==='
$bls = @(Get-Process -Name blender -ErrorAction SilentlyContinue)
W ('BLENDER_COUNT=' + $bls.Count)
$bls | ForEach-Object { W ('BLENDER pid={0} start={1} path={2}' -f $_.Id,$_.StartTime,$_.Path) }

W '=== leftover desktop pids ==='
foreach ($procId in @(20640,36816)) {
  $p = Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($p) { W ('FOREIGN_ALIVE name={0} id={1} start={2} path={3}' -f $p.Name,$p.Id,$p.StartTime,$p.Path) } else { W ('FOREIGN_ABSENT ' + $procId) }
}

W '=== CIM processes of interest (do not kill foreign) ==='
Get-CimInstance Win32_Process | Where-Object {
  $_.Name -match '^(blender|codex|mcp-for-blender|ffplay|ChatGPT|Echo)$' -or
  ($_.CommandLine -and $_.CommandLine -match 'g1_flail|mcp_bg_host|mcp-for-blender|K2_006A01_greybox_g1_flail|OpenAI.Codex')
} | ForEach-Object {
  W ('CIM name={0} pid={1} parent={2} exe={3} line={4}' -f $_.Name,$_.ProcessId,$_.ParentProcessId,$_.ExecutablePath,$_.CommandLine)
}

W '=== disk space ==='
Get-PSDrive -PSProvider FileSystem | ForEach-Object { W ('DRIVE {0} freeGB={1:N1} usedGB={2:N1}' -f $_.Name, ($_.Free/1GB), (($_.Used)/1GB)) }

W 'INSPECT_PRE_DONE'
