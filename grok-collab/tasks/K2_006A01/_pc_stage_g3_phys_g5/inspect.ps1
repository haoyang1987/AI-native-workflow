$ErrorActionPreference='Continue'
function Get-Sha256($f){
  if (-not (Test-Path -LiteralPath $f)) { return 'MISSING' }
  return (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower()
}
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
Write-Output '=== TIME ==='
Write-Output ((Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output '=== BOX-EQUIV LOCKS ON PC ==='
$locks = @(
  "$W\RUNNING.lock",
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_full\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_layout_l4\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\KOA_18149U01\RUNNING.lock',
  'C:\Users\Administrator\k2_scn01\RUNNING.lock'
)
Get-ChildItem -Path 'C:\Users\Administrator\k2_replica' -Filter 'RUNNING.lock' -Recurse -ErrorAction SilentlyContinue |
  ForEach-Object { Write-Output ("FOUND_LOCK " + $_.FullName + " mtime=" + $_.LastWriteTime.ToString('s')) }
Get-ChildItem -Path 'C:\Users\Administrator' -Filter 'RUNNING.lock' -Recurse -Depth 5 -ErrorAction SilentlyContinue |
  ForEach-Object { Write-Output ("FOUND_LOCK2 " + $_.FullName + " mtime=" + $_.LastWriteTime.ToString('s')) }
foreach ($p in $locks) {
  if (Test-Path $p) { Write-Output ("LOCK_PRESENT " + $p); Get-Content $p -Raw } else { Write-Output ("LOCK_ABSENT " + $p) }
}
Write-Output '=== PORT 9876 ==='
$lis = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($lis) {
  foreach ($c in $lis) { Write-Output ("PORT pid={0} state={1} addr={2}" -f $c.OwningProcess, $c.State, $c.LocalAddress) }
} else { Write-Output 'NO_LISTENER' }
Write-Output '=== PROCESS SNAPSHOT (do not kill leftovers) ==='
Get-CimInstance Win32_Process -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -match 'blender|mcp-for-blender|codex|chatgpt|ffplay|ffmpeg|echo' } |
  Select-Object ProcessId,Name,ParentProcessId,CommandLine |
  ForEach-Object {
    $cl = $_.CommandLine
    if ($cl -and $cl.Length -gt 260) { $cl = $cl.Substring(0,260) }
    Write-Output ("PROC pid={0} name={1} ppid={2} cmd={3}" -f $_.ProcessId,$_.Name,$_.ParentProcessId,$cl)
  }
Write-Output '=== W TREE TOP ==='
if (Test-Path $W) {
  Write-Output "W_EXISTS $W"
  Get-ChildItem -LiteralPath $W -Force | ForEach-Object { Write-Output ("W_ITEM " + $_.Name + " " + $_.Mode) }
} else { Write-Output "W_MISSING $W" }
Write-Output '=== FROZEN SHA ==='
Write-Output ("film=" + (Get-Sha256 "$W\out\K2_006A01_g3_phys_L11.mp4"))
Write-Output ("blend=" + (Get-Sha256 "$W\work\K2_006A01_greybox_g3_phys.blend"))
Write-Output ("exit_orig=" + (Get-Sha256 "$W\EXIT_G3_PHYS.json"))
Write-Output ("validation_orig=" + (Get-Sha256 "$W\EXIT_G3_PHYS.validation.json"))
Write-Output ("status=" + (Get-Sha256 "$W\STATUS.md"))
Write-Output ("playback_script_ref=" + (Get-Sha256 "$W\ref\run_live_playback.py"))
Write-Output ("g5_json=" + (Get-Sha256 "$W\qa\g5_playback.json"))
Write-Output ("g5_start=" + (Get-Sha256 "$W\qa\g5_playback\start.png"))
Write-Output ("g5_end=" + (Get-Sha256 "$W\qa\g5_playback\end.png"))
Write-Output ("assembled=" + (Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"))
Write-Output ("modules=" + (Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"))
Write-Output ("brief=" + (Get-Sha256 "$W\BRIEF.md"))
Write-Output ("task=" + (Get-Sha256 "$W\TASK.md"))
Write-Output '=== G5 DIR ==='
if (Test-Path "$W\qa\g5_playback") {
  Get-ChildItem "$W\qa\g5_playback" -Force | ForEach-Object { Write-Output ("G5 " + $_.Name + " len=" + $_.Length) }
}
Write-Output '=== LOGS DONE FLAG ==='
foreach ($p in @(
  "$W\logs\RUNNER_G3_PHYS_DONE.flag",
  "$W\RUNNING.lock",
  "$W\qa\g5_failure_analysis.json"
)) { Write-Output ("FILE " + $p + " " + (Test-Path $p) + " sha=" + (Get-Sha256 $p)) }
Write-Output 'INSPECT_DONE'
