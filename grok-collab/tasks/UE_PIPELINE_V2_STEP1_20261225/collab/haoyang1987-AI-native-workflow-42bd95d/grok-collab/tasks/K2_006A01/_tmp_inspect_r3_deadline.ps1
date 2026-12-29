$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3'
Write-Output ('NOW=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Write-Output '=== W exists ==='
Write-Output ('W_EXISTS=' + (Test-Path -LiteralPath $W))
Write-Output '=== LOCK (PC live) ==='
$lockPath = Join-Path $W 'RUNNING.lock'
if (Test-Path -LiteralPath $lockPath) { Get-Content $lockPath -Raw } else { Write-Output 'NO_PC_LOCK' }
Write-Output '=== FLAGS / EXIT / ASK ==='
foreach ($f in @(
  'EXIT_G1_FLAIL_r3.json',
  'EXIT_G1_FLAIL_r3.validation.json',
  'STATUS.md',
  'ASK_G1_FLAIL_r3.json',
  'logs\RUNNER_G1_FLAIL_r3_DONE.flag',
  'logs\CAPACITY_EXHAUSTED.flag',
  'logs\HEADER_G1_FLAIL_r3.txt',
  'logs\SESSION_G1_FLAIL_r3_START.txt',
  'logs\VALIDATE.err.log',
  'out\K2_006A01_g1_flail_L7.mp4'
)) {
  $p = Join-Path $W $f
  if (Test-Path -LiteralPath $p) {
    $i = Get-Item -LiteralPath $p
    Write-Output ("PRESENT {0} bytes={1} mtime={2} sha={3}" -f $f, $i.Length, $i.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), (Get-Sha256 $p))
  } else {
    Write-Output ("MISSING {0}" -f $f)
  }
}
Write-Output '=== recent files under W (mtime desc, top 40) ==='
if (Test-Path -LiteralPath $W) {
  Get-ChildItem -LiteralPath $W -Recurse -File -ErrorAction SilentlyContinue |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 40 |
    ForEach-Object { Write-Output ("{0} {1} {2}" -f $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $_.Length, $_.FullName.Substring($W.Length+1)) }
}
Write-Output '=== process tree from lock pids ==='
$pids = @(9444, 1744, 14312, 28764, 6772)
foreach ($procId in $pids) {
  $p = Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($p) { Write-Output ("ALIVE name={0} id={1} start={2} cpu={3}s ws={4}MB" -f $p.Name,$p.Id,$p.StartTime,[math]::Round($p.CPU,1),[math]::Round($p.WorkingSet64/1MB,1)) } else { Write-Output ("DEAD id={0}" -f $procId) }
}
Write-Output '=== related processes ==='
try {
  Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'codex|mcp-for-blender|blender|ffplay|node' -or $_.ProcessId -in $pids -or $_.ParentProcessId -in $pids } |
    ForEach-Object { Write-Output ("CIM name={0} pid={1} parent={2} start={3} exe={4}" -f $_.Name,$_.ProcessId,$_.ParentProcessId,$_.CreationDate,$_.ExecutablePath) }
} catch { Write-Output ("CIM_FAIL " + $_) }
Write-Output '=== port 9876 ==='
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }
Write-Output '=== frozen SHA check ==='
$rows = @(
  @('R2_FILM','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\out\K2_006A01_g1_flail_L7.mp4','493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50'),
  @('R2_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\EXIT_G1_FLAIL_r2.json','e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748'),
  @('R1_EXIT','C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\EXIT_G1_FLAIL.json','24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d')
)
foreach ($r in $rows) {
  $got = Get-Sha256 $r[1]
  $ok = if ($got -eq $r[2]) { 'OK' } else { 'MISMATCH' }
  Write-Output ("{0} {1} {2}" -f $r[0], $ok, $got)
}
Write-Output 'INSPECT_R3_DEADLINE_DONE'
