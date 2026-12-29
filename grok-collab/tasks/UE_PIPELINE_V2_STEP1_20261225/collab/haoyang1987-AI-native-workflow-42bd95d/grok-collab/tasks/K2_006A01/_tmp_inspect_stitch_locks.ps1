$ErrorActionPreference = 'Continue'
Write-Output "=== TIME ==="
Write-Output (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
Write-Output "=== HOST ==="
Write-Output $env:COMPUTERNAME
Write-Output "=== BOX-LIKE LOCKS ON REPLICA ==="
$roots = @(
  'C:\Users\Administrator\k2_replica',
  'C:\Users\Administrator\k2_scn01'
)
foreach ($r in $roots) {
  if (Test-Path $r) {
    Get-ChildItem -Path $r -Filter 'RUNNING.lock' -Recurse -ErrorAction SilentlyContinue |
      ForEach-Object { Write-Output ("LOCK: " + $_.FullName + " mtime=" + $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss') + " size=" + $_.Length) }
  }
}
Write-Output "=== DIRECT LOCK CHECKS ==="
$cands = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys_g5\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_stitch\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_stitch_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\RUNNING.lock'
)
foreach ($p in $cands) {
  if (Test-Path $p) { Write-Output ("EXISTS " + $p) } else { Write-Output ("ABSENT " + $p) }
}
Write-Output "=== EXISTING STITCH / G3 DIRS ==="
$dirs = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_stitch_phys',
  'C:\Users\Administrator\k2_replica\K2_006A01_stitch',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys',
  'C:\Users\Administrator\k2_replica\K2_007A01_stitch'
)
foreach ($d in $dirs) {
  if (Test-Path $d) { Write-Output ("DIR " + $d) } else { Write-Output ("NO_DIR " + $d) }
}
Write-Output "=== SOURCE MP4 ==="
$srcs = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\out\K2_006A01_g1_phys_L7.mp4',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys\out\K2_006A01_g2_phys_L10.mp4',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\out\K2_006A01_g3_phys_L11.mp4'
)
foreach ($s in $srcs) {
  if (Test-Path $s) {
    $sha = (Get-FileHash -Algorithm SHA256 -Path $s).Hash.ToLower()
    $fi = Get-Item $s
    Write-Output ("MP4 " + $s + " size=" + $fi.Length + " sha=" + $sha)
  } else {
    Write-Output ("MISSING " + $s)
  }
}
Write-Output "=== PROCESSES (codex/blender/ffplay/python related, info only) ==="
Get-CimInstance Win32_Process | Where-Object {
  $_.Name -match 'codex|blender|ffplay|node|python|ChatGPT|Echo' -or
  ($_.CommandLine -and $_.CommandLine -match 'codex|blender|run_codex|k2_006|k2_007|stitch')
} | ForEach-Object {
  $cl = $_.CommandLine
  if ($cl -and $cl.Length -gt 300) { $cl = $cl.Substring(0,300) }
  Write-Output ("PID=" + $_.ProcessId + " PPID=" + $_.ParentProcessId + " NAME=" + $_.Name + " CL=" + $cl)
}
Write-Output "=== DONE ==="
