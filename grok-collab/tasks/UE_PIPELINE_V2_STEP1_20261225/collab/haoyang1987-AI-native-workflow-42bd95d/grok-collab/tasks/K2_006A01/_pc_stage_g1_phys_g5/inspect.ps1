$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
$W7g1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$W7g2='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output '=== LOCKS ==='
$locks = @(
  "$W\RUNNING.lock",
  "$W7g1\RUNNING.lock",
  "$W7g2\RUNNING.lock",
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_stitch\RUNNING.lock'
)
foreach ($p in $locks) {
  if (Test-Path $p) { Write-Output ("LOCK_PRESENT " + $p); Get-Content $p -Raw } else { Write-Output ("LOCK_ABSENT " + $p) }
}
Write-Output '=== PORT 9876 ==='
$lis = Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue
if ($lis) {
  foreach ($c in $lis) { Write-Output ("LISTEN pid={0} addr={1}" -f $c.OwningProcess, $c.LocalAddress) }
} else { Write-Output 'NO_LISTENER' }
Write-Output '=== PROCESS SNAPSHOT (do not kill leftovers) ==='
Get-CimInstance Win32_Process -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -match 'blender|mcp-for-blender|codex|chatgpt|ffplay' } |
  Select-Object ProcessId,Name,ParentProcessId,CommandLine |
  ForEach-Object {
    $cl = $_.CommandLine
    if ($cl -and $cl.Length -gt 220) { $cl = $cl.Substring(0,220) }
    Write-Output ("PROC pid={0} name={1} ppid={2} cmd={3}" -f $_.ProcessId,$_.Name,$_.ParentProcessId,$cl)
  }
Write-Output '=== FROZEN SHA ==='
Write-Output ("film=" + (Get-Sha256 "$W\out\K2_006A01_g1_phys_L7.mp4"))
Write-Output ("blend=" + (Get-Sha256 "$W\work\K2_006A01_greybox_g1_phys.blend"))
Write-Output ("exit_orig=" + (Get-Sha256 "$W\EXIT_G1_PHYS.json"))
Write-Output ("validation_orig=" + (Get-Sha256 "$W\EXIT_G1_PHYS.validation.json"))
Write-Output ("assembled=" + (Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"))
Write-Output ("modules=" + (Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"))
Write-Output '=== PLAYBACK SCRIPT ==='
$pb="$W7g1\qa\g5_playback_r2\run_live_playback.py"
Write-Output ("playback_script=" + $pb + " sha=" + (Get-Sha256 $pb))
Write-Output '=== PLAYERS ==='
foreach ($c in @(
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffplay.exe',
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe',
  'C:\Program Files\MPC-HC\mpc-hc64.exe',
  'C:\Program Files\VideoLAN\VLC\vlc.exe'
)) { if (Test-Path $c) { Write-Output ("PLAYER_OK $c") } else { Write-Output ("PLAYER_MISS $c") } }
Write-Output 'INSPECT_DONE'
