# Inspect company PC before 007 L3 dispatch. ASCII only. Do not kill any process.
$ErrorActionPreference = 'Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }

Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output ('HOST=' + $env:COMPUTERNAME)

Write-Output '=== LOCKS ==='
$lockPaths = @(
  'C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2\RUNNING.lock',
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
$G2='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
Write-Output ('mother_assembled=' + (Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"))
Write-Output ('mother_modules=' + (Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"))
Write-Output ('g2_work_blend=' + (Get-Sha256 "$G2\work\K2_007A01_greybox_g2.blend"))
Write-Output ('g2_film=' + (Get-Sha256 "$G2\out\K2_007A01_g2_S05-S06.mp4"))
Write-Output ('g1_work_blend=' + (Get-Sha256 "$G1\work\K2_007A01_greybox_g1.blend"))
Write-Output ('g1_film=' + (Get-Sha256 "$G1\out\K2_007A01_g1_S01-S04.mp4"))
Write-Output ('l2_src=' + (Get-Sha256 "$L2\work\K2_007A01_layout_l2_copy.blend"))
Write-Output ('l2_exit=' + (Get-Sha256 "$L2\EXIT_L2.json"))
Write-Output ('l2_shotlist_out=' + (Get-Sha256 "$L2\out\K2_007A01_shotlist.json"))
Write-Output ('l2_shotlist_ref=' + (Get-Sha256 "$L2\ref\K2_007A01_shotlist.json"))
Write-Output ('l2_tile_out=' + (Get-Sha256 "$L2\out\K2_007A01_tile_note.md"))
Write-Output ('l2_tile_ref=' + (Get-Sha256 "$L2\ref\K2_007A01_tile_note.md"))

Write-Output '=== REF VIDEO CANDIDATES ==='
$refName='1614_20260917-150825.mp4'
$refExp='2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f'
$refBases = @(
  "$L2\ref",
  "$L2\out",
  "$G1\ref",
  "$G2\ref",
  'C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\ref'
)
foreach ($b in $refBases) {
  $f = Join-Path $b $refName
  if (Test-Path -LiteralPath $f) {
    $s = Get-Sha256 $f
    $ok = if ($s -eq $refExp) { 'MATCH' } else { 'MISMATCH' }
    Write-Output ('REF ' + $ok + ' ' + $f + ' ' + $s)
  } else {
    Write-Output ('REF_ABSENT ' + $f)
  }
}
# broader filename search under k2_replica (do not hash every file twice if already listed)
Write-Output '=== REF VIDEO SEARCH (k2_replica, name match) ==='
try {
  Get-ChildItem -Path 'C:\Users\Administrator\k2_replica' -Filter $refName -Recurse -File -ErrorAction SilentlyContinue |
    ForEach-Object { Write-Output ('REF_FOUND ' + $_.FullName + ' ' + (Get-Sha256 $_.FullName) + ' len=' + $_.Length) }
} catch { Write-Output ('REF_SEARCH_ERR ' + $_) }

Write-Output '=== SHOTLIST / TILE NOTE CANDIDATES ==='
foreach ($n in @('K2_007A01_shotlist.json','K2_007A01_tile_note.md')) {
  foreach ($base in @("$L2\out","$L2\ref","$L2\ref\layouts","$G1\ref","$G1\ref\layouts","$G2\ref","$G2\ref\layouts","$G2\ref\l2")) {
    $f = Join-Path $base $n
    if (Test-Path -LiteralPath $f) { Write-Output ('DOC ' + $f + ' ' + (Get-Sha256 $f)) }
  }
}

Write-Output '=== L3 DIR ==='
$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l3'
if (Test-Path -LiteralPath $W) {
  Write-Output 'L3_DIR_EXISTS'
  Get-ChildItem -LiteralPath $W -Force -Recurse -ErrorAction SilentlyContinue | Select-Object -First 80 | ForEach-Object { Write-Output ('  ' + $_.FullName + ' ' + $_.Length) }
} else { Write-Output 'L3_DIR_ABSENT' }

Write-Output '=== STAGE DIR ==='
$Stage='C:\Users\Administrator\k2_replica\_l3_stage'
if (Test-Path -LiteralPath $Stage) {
  Write-Output 'STAGE_DIR_EXISTS'
  Get-ChildItem -LiteralPath $Stage -Force -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ('  ' + $_.Name + ' ' + $_.Length) }
} else { Write-Output 'STAGE_DIR_ABSENT' }

Write-Output '=== G2 WORK TREE (assets / modules) ==='
if (Test-Path "$G2\work") {
  Get-ChildItem -LiteralPath "$G2\work" -Force -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ('G2WORK ' + $_.Name + ' dir=' + $_.PSIsContainer + ' ' + $_.Length) }
  if (Test-Path "$G2\work\assets") {
    Get-ChildItem -LiteralPath "$G2\work\assets" -Force -Recurse -ErrorAction SilentlyContinue | Select-Object -First 40 | ForEach-Object { Write-Output ('G2ASSET ' + $_.FullName + ' ' + $_.Length) }
  }
}

Write-Output '=== TOOLS ==='
foreach ($c in @(
  'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe',
  'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe',
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe',
  'C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv\Scripts\mcp-for-blender.exe'
)) { if (Test-Path $c) { Write-Output ('HAVE ' + $c) } else { Write-Output ('MISS ' + $c) } }
$cx = Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -Filter 'OpenAI.Codex_*' -ErrorAction SilentlyContinue |
  ForEach-Object { $p = Join-Path $_.FullName 'app\resources\codex.exe'; if (Test-Path $p) { Get-Item $p } } |
  Sort-Object { [version]((($_.FullName -split 'OpenAI.Codex_')[1] -split '_')[0]) } -Descending | Select-Object -First 1
if ($cx) { Write-Output ('CODEX ' + $cx.FullName) } else { Write-Output 'CODEX_MISSING' }

Write-Output '=== OTHER CODEX / CHATGPT / FFPLAY (do not kill) ==='
Get-CimInstance Win32_Process -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -match 'codex|ChatGPT|ChatGPT.exe|sandbox|blender|ffplay|mcp-for-blender|Echo' } |
  Select-Object ProcessId,ParentProcessId,Name,CommandLine |
  ForEach-Object {
    $cl = [string]$_.CommandLine
    if ($cl.Length -gt 220) { $cl = $cl.Substring(0,220) }
    Write-Output ('PROC pid={0} ppid={1} name={2} cmd={3}' -f $_.ProcessId,$_.ParentProcessId,$_.Name,$cl)
  }

Write-Output 'INSPECT_DONE'
