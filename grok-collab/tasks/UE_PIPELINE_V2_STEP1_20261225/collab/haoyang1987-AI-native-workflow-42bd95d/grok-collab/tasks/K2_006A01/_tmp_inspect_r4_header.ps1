$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4'
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output '=== HEADER ==='
Get-Content "$W\logs\HEADER_G1_FLAIL_r4.txt" -Raw
Write-Output '=== LOCK ==='
Get-Content "$W\RUNNING.lock" -Raw
Write-Output '=== PRE.out ==='
if (Test-Path "$W\logs\PRE.out.log") { Get-Content "$W\logs\PRE.out.log" -Raw } else { 'NO_PRE_OUT' }
Write-Output '=== host_ready ==='
if (Test-Path "$W\_mcp\state\host_ready.json") { Get-Content "$W\_mcp\state\host_ready.json" -Raw } else { 'NO_HOST_READY' }
Write-Output '=== runner_launch ==='
if (Test-Path "$W\logs\runner_launch.txt") { Get-Content "$W\logs\runner_launch.txt" -Raw }

Write-Output '=== SHAs ==='
$rows = @(
  @('R4_WORK',"$W\work\K2_006A01_greybox_g1_flail.blend",'d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'),
  @('R2_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\K2_006A01_greybox_g1_flail.blend','d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'),
  @('R2_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\out\K2_006A01_g1_flail_L7.mp4','493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50'),
  @('R2_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\EXIT_G1_FLAIL_r2.json','e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748'),
  @('R3_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\EXIT_G1_FLAIL_r3.json','d84d805432b0cdc330b105ab4688addec7ac872b4878c8714e9f03a10eef5ce7'),
  @('R3_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\out\K2_006A01_g1_flail_L7.mp4','d192e3b1aa9c76aed98bb450c32565a7d86458f3bec1122a84e0575fb23b5578'),
  @('R3_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3\work\K2_006A01_greybox_g1_flail.blend','c92de9eed1212011a131653e5346112c8ae8a9a18390e6a7656e56e180a6e93a'),
  @('R1_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\EXIT_G1_FLAIL.json','24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d'),
  @('G1P_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\work\K2_006A01_greybox_g1_phys.blend','3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'),
  @('G1P_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\out\K2_006A01_g1_phys_L7.mp4','80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'),
  @('MOTHER_A','C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend','9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'),
  @('MOTHER_M','C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_modules_v3e_r9.blend','17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'),
  @('G5SCRIPT',"$W\ref\run_live_playback.py",'6fd0c55999ce09cf561c4f27699f5eab061b8d585af0b12a95144a26208ef97d'),
  @('AGENTS',"$W\_rules\AGENTS.md",'0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc'),
  @('K2',"$W\_rules\K2.md",'6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'),
  @('BRIEF',"$W\BRIEF.md",'76c508e4cae61771524bafa937759377ffaba0dd334278beb23b917e29b2ae7e'),
  @('TASK',"$W\TASK.md",'1e6c3992e71ec68ee42fa6299bc92d1c7819a0c2fd93b84c318358bfccfb840d')
)
foreach ($r in $rows) {
  $got = Get-Sha256 $r[1]
  $ok = if ($got -eq $r[2]) { 'OK' } else { 'MISMATCH' }
  Write-Output ("{0} {1} {2}" -f $r[0], $ok, $got)
}

Write-Output '=== C18 ==='
if (Test-Path "$W\work\assets\C18") { Write-Output 'R4_C18_EXISTS' } else { Write-Output 'R4_C18_MISSING' }

Write-Output '=== process tree ==='
$runnerId = 45320
$lockWrapperId = 27032
$hostId = 33848
foreach ($procId in @($runnerId, $lockWrapperId, $hostId)) {
  $p = Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($p) { Write-Output ("ALIVE name={0} id={1} start={2} path={3}" -f $p.Name,$p.Id,$p.StartTime,$p.Path) } else { Write-Output ("DEAD id={0}" -f $procId) }
}

Write-Output '=== CIM processes of interest ==='
Get-CimInstance Win32_Process | Where-Object {
  $_.CommandLine -and (
    $_.CommandLine -match 'g1_flail_r4|mcp_bg_host|mcp-for-blender|K2_006A01_greybox_g1_flail_r4' -or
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

Write-Output '=== confirm no write into old trees: W children only ==='
Write-Output ('W_EXISTS=' + (Test-Path $W))
Get-ChildItem $W -Force | ForEach-Object { Write-Output ('W_ENTRY ' + $_.Name) }
Write-Output 'INSPECT_HEADER_DONE'
