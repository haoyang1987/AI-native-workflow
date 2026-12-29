$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$W='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$W6='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\work\K2_007A01_layout_l2_copy.blend'
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output '=== LOCKS ==='
foreach ($p in @("$W\RUNNING.lock", "$W6\RUNNING.lock", 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\RUNNING.lock', 'C:\Users\Administrator\k2_replica\K2_006A01_stitch\RUNNING.lock')) {
  if (Test-Path $p) { Write-Output ("LOCK_PRESENT " + $p); Get-Content $p -Raw } else { Write-Output ("LOCK_ABSENT " + $p) }
}
Write-Output '=== PORT 9876 ==='
$lis = Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue
if ($lis) {
  foreach ($c in $lis) { Write-Output ("LISTEN pid={0} addr={1}" -f $c.OwningProcess, $c.LocalAddress) }
} else { Write-Output 'NO_LISTENER' }
Write-Output '=== PROCESS SNAPSHOT (do not kill leftovers) ==='
$keep = @(30652,35456,15548,12056)
Get-CimInstance Win32_Process -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -match 'blender|mcp-for-blender|codex|chatgpt' -or $_.ProcessId -in @(30652,35456,15548,12056) } |
  Select-Object ProcessId,Name,ParentProcessId,CommandLine |
  ForEach-Object {
    $tag = 'OTHER'
    if ($_.ProcessId -in $keep) { $tag = 'LEFTOVER_NOV9_DO_NOT_KILL' }
    $cl = $_.CommandLine
    if ($cl -and $cl.Length -gt 220) { $cl = $cl.Substring(0,220) }
    Write-Output ("PROC tag={0} pid={1} name={2} ppid={3} cmd={4}" -f $tag,$_.ProcessId,$_.Name,$_.ParentProcessId,$cl)
  }
Write-Output '=== FROZEN SHA ==='
Write-Output ("film=" + (Get-Sha256 "$W\out\K2_007A01_g1_S01-S04.mp4"))
Write-Output ("blend=" + (Get-Sha256 "$W\work\K2_007A01_greybox_g1.blend"))
Write-Output ("collision=" + (Get-Sha256 "$W\qa\K2_007A01_g1_collision_summary.json"))
Write-Output ("assembled=" + (Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"))
Write-Output ("modules=" + (Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"))
Write-Output ("l2copy=" + (Get-Sha256 $L2))
Write-Output ("exit_g1=" + (Get-Sha256 "$W\EXIT_G1.json"))
Write-Output '=== PLAYERS ==='
foreach ($c in @(
  'C:\Program Files\MPC-HC\mpc-hc64.exe',
  'C:\Program Files (x86)\MPC-HC\mpc-hc.exe',
  'C:\Program Files\VideoLAN\VLC\vlc.exe',
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffplay.exe',
  'C:\Windows\System32\wmplayer.exe'
)) { if (Test-Path $c) { Write-Output ("PLAYER_OK $c") } else { Write-Output ("PLAYER_MISS $c") } }
$cmds = @('mpc-hc64','mpc-hc','vlc','ffplay')
foreach ($n in $cmds) { $g=Get-Command $n -ErrorAction SilentlyContinue; if ($g) { Write-Output ("PATH_OK $($g.Source)") } }
Write-Output 'INSPECT_DONE'
