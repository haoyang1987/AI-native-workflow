$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5'
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output '=== HEADER ==='
if (Test-Path "$W\logs\HEADER_G1_FLAIL_r5.txt") { Get-Content "$W\logs\HEADER_G1_FLAIL_r5.txt" -Raw } else { 'NO_HEADER' }
Write-Output '=== LOCK ==='
if (Test-Path "$W\RUNNING.lock") { Get-Content "$W\RUNNING.lock" -Raw } else { 'NO_LOCK' }
Write-Output '=== runner_launch ==='
if (Test-Path "$W\logs\runner_launch.txt") { Get-Content "$W\logs\runner_launch.txt" -Raw }
Write-Output '=== SESSION_START ==='
if (Test-Path "$W\logs\SESSION_G1_FLAIL_r5_START.txt") { Get-Content "$W\logs\SESSION_G1_FLAIL_r5_START.txt" -Raw }
Write-Output '=== PRE.out ==='
if (Test-Path "$W\logs\PRE.out.log") { Get-Content "$W\logs\PRE.out.log" -Raw } else { 'NO_PRE_OUT' }
Write-Output '=== PRE.err ==='
if (Test-Path "$W\logs\PRE.err.log") { Get-Content "$W\logs\PRE.err.log" -Raw } else { 'NO_PRE_ERR' }
Write-Output '=== host_ready ==='
if (Test-Path "$W\_mcp\state\host_ready.json") { Get-Content "$W\_mcp\state\host_ready.json" -Raw } else { 'NO_HOST_READY' }
Write-Output '=== blender_version.json ==='
if (Test-Path "$W\qa\blender_version.json") { Get-Content "$W\qa\blender_version.json" -Raw } else { 'NO_BV' }
Write-Output '=== mcp_listen_check ==='
if (Test-Path "$W\qa\mcp_listen_check.json") { Get-Content "$W\qa\mcp_listen_check.json" -Raw }
Write-Output '=== runner_input_sha ==='
if (Test-Path "$W\qa\runner_input_sha.json") { Get-Content "$W\qa\runner_input_sha.json" -Raw }

Write-Output '=== SHAs ==='
$rows = @(
  @('R5_WORK',"$W\work\K2_006A01_greybox_g1_flail.blend",'d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'),
  @('R2_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\K2_006A01_greybox_g1_flail.blend','d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'),
  @('R2_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\out\K2_006A01_g1_flail_L7.mp4','493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50'),
  @('R2_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\EXIT_G1_FLAIL_r2.json','e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748'),
  @('R4_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4\EXIT_G1_FLAIL_r4.json','085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6'),
  @('R4_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4\work\K2_006A01_greybox_g1_flail.blend','d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'),
  @('R3_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\EXIT_G1_FLAIL_r3.json','d84d805432b0cdc330b105ab4688addec7ac872b4878c8714e9f03a10eef5ce7'),
  @('R3_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\out\K2_006A01_g1_flail_L7.mp4','d192e3b1aa9c76aed98bb450c32565a7d86458f3bec1122a84e0575fb23b5578'),
  @('R3_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\work\K2_006A01_greybox_g1_flail.blend','c92de9eed1212011a131653e5346112c8ae8a9a18390e6a7656e56e180a6e93a'),
  @('R1_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\EXIT_G1_FLAIL.json','24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d'),
  @('G1P_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\work\K2_006A01_greybox_g1_phys.blend','3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'),
  @('G1P_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\out\K2_006A01_g1_phys_L7.mp4','80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'),
  @('MOTHER_A','C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend','9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'),
  @('MOTHER_M','C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_modules_v3e_r9.blend','17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'),
  @('REF',"$W\ref\1614_3588154883786494088.mp4",'42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671'),
  @('G5SCRIPT',"$W\ref\run_live_playback.py",'8132bc64c30e6684f1d965edc301a7f9efe76d4b7398b03ce0ff8680c51c2ee3'),
  @('AGENTS',"$W\_rules\AGENTS.md",'0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc'),
  @('K2',"$W\_rules\K2.md",'6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'),
  @('BRIEF',"$W\BRIEF.md",'df70d2dbb48d3dc7d399f13d6ee7974915e58b317341064e8c1b2229c9d0ed0d'),
  @('TASK',"$W\TASK.md",'86cd1dced4f2ed49f2e2892ae450e8ea2527d06a09879ea1fc338657dc603574')
)
foreach ($r in $rows) {
  $got = Get-Sha256 $r[1]
  $ok = if ($got -eq $r[2]) { 'OK' } else { 'MISMATCH' }
  Write-Output ("{0} {1} {2}" -f $r[0], $ok, $got)
}

Write-Output '=== C18 ==='
if (Test-Path "$W\work\assets\C18") { Write-Output 'R5_C18_EXISTS' } else { Write-Output 'R5_C18_MISSING' }

Write-Output '=== blender 5.2.4 and 5.2.1 ==='
$b524='C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
$b521='C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
$zip='C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip'
Write-Output ('EXE524_PATH=' + $b524)
Write-Output ('EXE524_EXISTS=' + (Test-Path $b524))
if (Test-Path $b524) {
  $ver = & $b524 --version 2>&1 | Out-String
  Write-Output ('EXE524_VERSION_LINE=' + (($ver -split "`n")[0]))
  Write-Output $ver.TrimEnd()
}
if (Test-Path $zip) { Write-Output ('ZIP_SHA=' + (Get-Sha256 $zip) + ' bytes=' + (Get-Item $zip).Length) }
if (Test-Path $b521) {
  $ei=Get-Item $b521
  Write-Output ('EXE521_SHA=' + (Get-Sha256 $b521))
  Write-Output ('EXE521_MTIME=' + $ei.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz'))
  Write-Output ('EXE521_BYTES=' + $ei.Length)
  $di=Get-Item 'C:\Program Files\Blender Foundation\Blender 5.2'
  Write-Output ('DIR521_MTIME=' + $di.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz'))
}

Write-Output '=== process tree ==='
$runnerId = 26036
$lockWrapperId = 44928
$hostId = 47672
foreach ($procId in @($runnerId, $lockWrapperId, $hostId)) {
  $p = Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($p) { Write-Output ("ALIVE name={0} id={1} start={2} path={3}" -f $p.Name,$p.Id,$p.StartTime,$p.Path) } else { Write-Output ("DEAD id={0}" -f $procId) }
}

Write-Output '=== CIM processes of interest ==='
Get-CimInstance Win32_Process | Where-Object {
  $_.CommandLine -and (
    $_.CommandLine -match 'g1_flail_r5|mcp_bg_host|mcp-for-blender|K2_006A01_greybox_g1_flail_r5' -or
    $_.Name -match '^(blender|codex|mcp-for-blender|ffplay)$' -or
    $_.ProcessId -eq $runnerId -or $_.ProcessId -eq $lockWrapperId -or $_.ProcessId -eq $hostId -or
    $_.ParentProcessId -eq $runnerId -or $_.ParentProcessId -eq $lockWrapperId -or $_.ParentProcessId -eq $hostId
  )
} | ForEach-Object {
  Write-Output ('CIM name={0} pid={1} parent={2} exe={3} line={4}' -f $_.Name,$_.ProcessId,$_.ParentProcessId,$_.ExecutablePath,$_.CommandLine)
}

Write-Output '=== blender count ==='
$bls = @(Get-Process -Name blender -ErrorAction SilentlyContinue)
Write-Output ('BLENDER_COUNT=' + $bls.Count)
$bls | ForEach-Object { Write-Output ('BLENDER pid={0} start={1} path={2}' -f $_.Id,$_.StartTime,$_.Path) }

Write-Output '=== leftover desktop pids ==='
foreach ($procId in @(20640,36816)) {
  $p = Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($p) { Write-Output ('FOREIGN_ALIVE name={0} id={1} start={2} path={3}' -f $p.Name,$p.Id,$p.StartTime,$p.Path) } else { Write-Output ('FOREIGN_ABSENT ' + $procId) }
}

Write-Output '=== port 9876 ==='
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }

Write-Output '=== BRIEF/TASK mtime ==='
$bi=Get-Item "$W\BRIEF.md"; $ti=Get-Item "$W\TASK.md"
Write-Output ('BRIEF_MTIME=' + $bi.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output ('TASK_MTIME=' + $ti.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz'))

Write-Output '=== W children only ==='
Write-Output ('W_EXISTS=' + (Test-Path $W))
Get-ChildItem $W -Force | ForEach-Object { Write-Output ('W_ENTRY ' + $_.Name) }
Write-Output 'INSPECT_HEADER_DONE'
