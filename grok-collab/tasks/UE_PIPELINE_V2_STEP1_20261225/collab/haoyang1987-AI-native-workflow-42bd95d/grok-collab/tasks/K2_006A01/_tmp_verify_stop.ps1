$ErrorActionPreference = 'Continue'
$W = 'C:\Users\Administrator\k2_replica\K2_006A01_stitch'
Write-Host '=== stitch lock ==='
if (Test-Path (Join-Path $W 'RUNNING.lock')) { Write-Host 'STITCH_LOCK_PRESENT'; Get-Content (Join-Path $W 'RUNNING.lock') -Raw } else { Write-Host 'STITCH_LOCK_ABSENT' }
Write-Host '=== flags/root ==='
foreach ($p in @(
  (Join-Path $W 'logs\RUNNER_STITCH_DONE.flag'),
  (Join-Path $W 'logs\CAPACITY_EXHAUSTED.flag'),
  (Join-Path $W 'ASK_STITCH.json'),
  (Join-Path $W 'EXIT_STITCH.json'),
  (Join-Path $W 'STATUS.md'),
  (Join-Path $W 'STITCH_VOID.txt'),
  (Join-Path $W 'out\K2_006A01_full_0-40.mp4')
)) {
  if (Test-Path $p) {
    $i = Get-Item $p
    Write-Host ('EXISTS {0} size={1} mtime={2}' -f $p,$i.Length,$i.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'))
  } else { Write-Host ('MISSING {0}' -f $p) }
}
Write-Host '=== void dir ==='
Get-ChildItem (Join-Path $W 'voided_*') -Directory | ForEach-Object {
  Write-Host ('DIR ' + $_.FullName)
  Get-ChildItem $_.FullName | ForEach-Object { Write-Host ('  {0} size={1}' -f $_.Name,$_.Length) }
}
Write-Host '=== stdout tail ==='
$log = Join-Path $W 'logs\runner_stdout.log'
if (Test-Path $log) { Get-Content $log -Tail 50 } else { Write-Host 'NO_STDOUT' }
Write-Host '=== leftover stitch / old pids ==='
Get-CimInstance Win32_Process | Where-Object {
  $cl = [string]$_.CommandLine
  ($cl -and $cl -match 'K2_006A01_stitch') -or (@(40000,31464,20668,4448) -contains $_.ProcessId)
} | ForEach-Object { Write-Host ('LEFT PID={0} NAME={1}' -f $_.ProcessId,$_.Name) }
Write-Host '=== 007 lock/heartbeat ==='
$lock7 = 'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\RUNNING.lock'
if (Test-Path $lock7) { Get-Content $lock7 -Raw } else { Write-Host '007_LOCK_GONE' }
Write-Host '=== 007 pids ==='
foreach ($id in @(29956,37280,36840,37316,9440)) {
  $q = Get-Process -Id $id -ErrorAction SilentlyContinue
  if ($q) { Write-Host ('007_ALIVE {0} {1}' -f $id,$q.ProcessName) } else { Write-Host ('007_MISSING {0}' -f $id) }
}
Write-Host '=== leftover nov9 ==='
foreach ($id in @(30652,35456,15548,12056)) {
  $q = Get-Process -Id $id -ErrorAction SilentlyContinue
  if ($q) { Write-Host ('NOV9_ALIVE {0} {1}' -f $id,$q.ProcessName) } else { Write-Host ('NOV9_GONE {0}' -f $id) }
}
Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue | ForEach-Object {
  Write-Host ('PORT9876 state={0} pid={1}' -f $_.State,$_.OwningProcess)
}
Write-Host 'VERIFY_DONE'
