# Inspect company PC before 007 G2 dispatch. ASCII only. Do not kill any process.
$ErrorActionPreference = 'Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }

Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output '=== LOCKS ==='
$lockPaths = @(
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_stitch\RUNNING.lock'
)
foreach ($lp in $lockPaths) {
  if (Test-Path -LiteralPath $lp) { Write-Output ('LOCK_EXISTS ' + $lp); Get-Content -LiteralPath $lp -Raw } else { Write-Output ('LOCK_ABSENT ' + $lp) }
}

Write-Output '=== PORT 9876 ==='
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } } else { Write-Output 'PORT9876_NO_LISTENER' }

Write-Output '=== BLENDER ==='
$bl = Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER pid={0} start={1}' -f $_.Id,$_.StartTime) } } else { Write-Output 'NO_BLENDER' }

Write-Output '=== FROZEN SHA ==='
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$G1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
Write-Output ('mother_assembled=' + (Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"))
Write-Output ('mother_modules=' + (Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"))
Write-Output ('g1_work_blend=' + (Get-Sha256 "$G1\work\K2_007A01_greybox_g1.blend"))
Write-Output ('g1_film=' + (Get-Sha256 "$G1\out\K2_007A01_g1_S01-S04.mp4"))
Write-Output ('g1_exit_r2=' + (Get-Sha256 "$G1\EXIT_G1_r2.json"))
Write-Output ('l2_src=' + (Get-Sha256 "$L2\work\K2_007A01_layout_l2_copy.blend"))
Write-Output ('l2_exit=' + (Get-Sha256 "$L2\EXIT_L2.json"))
Write-Output ('ref_in_g1=' + (Get-Sha256 "$G1\ref\1614_20260917-150825.mp4"))
Write-Output ('ref_in_l2=' + (Get-Sha256 "$L2\ref\1614_20260917-150825.mp4"))
Write-Output ('cam_params=' + (Get-Sha256 "$G1\qa\camera_parameters.json"))

Write-Output '=== G2 DIR ==='
$W='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
if (Test-Path -LiteralPath $W) { Write-Output 'G2_DIR_EXISTS'; Get-ChildItem -LiteralPath $W -Force | ForEach-Object { Write-Output ('  ' + $_.Name) } } else { Write-Output 'G2_DIR_ABSENT' }

Write-Output '=== PLAYERS ==='
foreach ($c in @(
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffplay.exe',
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe'
)) { if (Test-Path $c) { Write-Output ('HAVE ' + $c) } else { Write-Output ('MISS ' + $c) } }
foreach ($name in @('mpc-hc64','mpc-hc','vlc','wmplayer','ffplay')) {
  $p = Get-Process -Name $name -ErrorAction SilentlyContinue
  if ($p) { $p | ForEach-Object { Write-Output ('PROC ' + $name + ' pid=' + $_.Id) } }
}

Write-Output '=== PLAYBACK SCRIPT ==='
$pb = "$G1\qa\g5_playback_r2\run_live_playback.py"
if (Test-Path $pb) { Write-Output ('PLAYBACK_SCRIPT ' + $pb + ' sha=' + (Get-Sha256 $pb)) } else { Write-Output 'PLAYBACK_SCRIPT_MISSING' }

Write-Output '=== LAYOUT CANDIDATES S05 S06 ==='
foreach ($n in @('K2_007A01_layout_S05.png','K2_007A01_layout_S06.png','K2_007A01_layout_overview.png','K2_007A01_shotlist.json','K2_007A01_tile_note.md')) {
  foreach ($base in @("$L2\out","$L2\ref","$L2\ref\layouts","$G1\ref","$G1\ref\layouts")) {
    $f = Join-Path $base $n
    if (Test-Path $f) { Write-Output ('LAYOUT ' + $f + ' ' + (Get-Sha256 $f)) }
  }
}

Write-Output '=== OTHER CODEX / CHATGPT (do not kill) ==='
Get-CimInstance Win32_Process -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -match 'codex|ChatGPT|ChatGPT.exe|sandbox' } |
  Select-Object ProcessId,ParentProcessId,Name,CommandLine |
  ForEach-Object {
    $cl = [string]$_.CommandLine
    if ($cl.Length -gt 180) { $cl = $cl.Substring(0,180) }
    Write-Output ('OTHER pid={0} ppid={1} name={2} cmd={3}' -f $_.ProcessId,$_.ParentProcessId,$_.Name,$cl)
  }

Write-Output 'INSPECT_DONE'
