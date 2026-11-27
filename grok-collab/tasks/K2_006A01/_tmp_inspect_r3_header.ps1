$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3'
Write-Output '=== HEADER ==='
Get-Content "$W\logs\HEADER_G1_FLAIL_r3.txt" -Raw
Write-Output '=== LOCK ==='
Get-Content "$W\RUNNING.lock" -Raw
Write-Output '=== PRE.out ==='
if (Test-Path "$W\logs\PRE.out.log") { Get-Content "$W\logs\PRE.out.log" -Raw } else { 'NO_PRE_OUT' }
Write-Output '=== host_ready ==='
Get-Content "$W\_mcp\state\host_ready.json" -Raw -ErrorAction SilentlyContinue
Write-Output '=== blend SHAs ==='
$rows = @(
  @('R3_WORK',"$W\work\K2_006A01_greybox_g1_flail.blend",'d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'),
  @('R2_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\K2_006A01_greybox_g1_flail.blend','d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'),
  @('R2_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\out\K2_006A01_g1_flail_L7.mp4','493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50'),
  @('R2_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\EXIT_G1_FLAIL_r2.json','e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748'),
  @('R1_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\EXIT_G1_FLAIL.json','24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d'),
  @('G1P_BLEND','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\work\K2_006A01_greybox_g1_phys.blend','3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'),
  @('G5SCRIPT',"$W\ref\run_live_playback.py",'2c46302d041c536066c5f85b607d79bb08bc87eb531c5d8f43f6a360f2020fbd')
)
foreach ($r in $rows) {
  $got = Get-Sha256 $r[1]
  $ok = if ($got -eq $r[2]) { 'OK' } else { 'MISMATCH' }
  Write-Output ("{0} {1} {2}" -f $r[0], $ok, $got)
}
Write-Output '=== process tree ==='
# lock codex_pid is likely cmd.exe; find real codex.exe and mcp-for-blender
$cmdId = 14312
$runnerId = 9444
$hostId = 28764
foreach ($procId in @($runnerId, $cmdId, $hostId)) {
  $p = Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($p) { Write-Output ("ALIVE name={0} id={1} start={2} path={3}" -f $p.Name,$p.Id,$p.StartTime,$p.Path) } else { Write-Output ("DEAD id={0}" -f $procId) }
}
# children of cmd 14312 and runner 9444 via CIM
try {
  Get-CimInstance Win32_Process | Where-Object { $_.ParentProcessId -eq $cmdId -or $_.ParentProcessId -eq $runnerId -or $_.ProcessId -eq $cmdId -or $_.Name -match 'codex|mcp-for-blender|blender|ffplay' } |
    ForEach-Object { Write-Output ("CIM name={0} pid={1} parent={2} exe={3}" -f $_.Name,$_.ProcessId,$_.ParentProcessId,$_.ExecutablePath) }
} catch { Write-Output ("CIM_FAIL " + $_) }
Write-Output '=== port 9876 ==='
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }
# confirm no second blender
$bls = Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bls) { $bls | ForEach-Object { Write-Output ('BLENDER pid={0}' -f $_.Id) } } else { Write-Output 'NO_BLENDER' }
Write-Output 'INSPECT_HEADER_DONE'
