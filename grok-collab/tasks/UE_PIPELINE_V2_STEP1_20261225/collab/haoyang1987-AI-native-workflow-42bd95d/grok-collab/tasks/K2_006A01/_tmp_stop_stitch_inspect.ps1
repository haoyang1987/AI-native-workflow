$ErrorActionPreference = 'Continue'
$W = 'C:\Users\Administrator\k2_replica\K2_006A01_stitch'
$W007 = 'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
Write-Host '=== STITCH lock ==='
$lock = Join-Path $W 'RUNNING.lock'
if (Test-Path $lock) { Get-Content $lock -Raw -Encoding UTF8 } else { Write-Host 'NO_STITCH_LOCK' }
Write-Host '=== 007 lock ==='
$lock7 = Join-Path $W007 'RUNNING.lock'
if (Test-Path $lock7) { Get-Content $lock7 -Raw -Encoding UTF8 } else { Write-Host 'NO_007_LOCK' }
Write-Host '=== STITCH flags/out ==='
foreach ($p in @(
  (Join-Path $W 'logs\RUNNER_STITCH_DONE.flag'),
  (Join-Path $W 'logs\CAPACITY_EXHAUSTED.flag'),
  (Join-Path $W 'ASK_STITCH.json'),
  (Join-Path $W 'EXIT_STITCH.json'),
  (Join-Path $W 'out\K2_006A01_full_0-40.mp4')
)) { if (Test-Path $p) { $i=Get-Item $p; Write-Host ("EXISTS {0} size={1} mtime={2}" -f $p,$i.Length,$i.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss')) } else { Write-Host ("MISSING {0}" -f $p) } }
Write-Host '=== STITCH stdout tail ==='
$log = Join-Path $W 'logs\runner_stdout.log'
if (Test-Path $log) { Get-Content $log -Tail 40 -Encoding UTF8 } else { Write-Host 'NO_STDOUT' }
Write-Host '=== process snapshot ==='
$want = @(40000,31464,29956,37280,36840)
Get-CimInstance Win32_Process | Where-Object {
  $cl = $_.CommandLine
  $name = $_.Name
  ($want -contains $_.ProcessId) -or
  ($cl -and ($cl -match 'K2_006A01_stitch|K2_007A01_greybox_g1|K2_006A01_greybox_g1_phys')) -or
  ($name -match 'blender|codex')
} | ForEach-Object {
  $cl = $_.CommandLine
  if ($cl -and $cl.Length -gt 400) { $cl = $cl.Substring(0,400) + '...' }
  Write-Host ("PID={0} PPID={1} NAME={2} CL={3}" -f $_.ProcessId,$_.ParentProcessId,$_.Name,$cl)
}
Write-Host '=== port 9876 ==='
Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue | ForEach-Object {
  Write-Host ("PORT9876 state={0} addr={1} pid={2}" -f $_.State,$_.LocalAddress,$_.OwningProcess)
}
Write-Host 'INSPECT_DONE'
