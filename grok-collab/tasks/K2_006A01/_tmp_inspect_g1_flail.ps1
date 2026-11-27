$ErrorActionPreference = 'Continue'
$W = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail'
Write-Output '=== NOW ==='
Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'
Write-Output '=== W EXISTS ==='
Test-Path -LiteralPath $W
Write-Output '=== ROOT FILES ==='
if (Test-Path -LiteralPath $W) {
  Get-ChildItem -LiteralPath $W -Force | Select-Object Name, Length, LastWriteTime | Format-Table -AutoSize | Out-String -Width 220
}
Write-Output '=== KEY FILES ==='
$names = @(
  'EXIT_G1_FLAIL.json',
  'EXIT_G1_FLAIL.validation.json',
  'ASK_G1_FLAIL.json',
  'STATUS.md',
  'STATUS_G1_FLAIL.md'
)
foreach ($n in $names) {
  $p = Join-Path $W $n
  if (Test-Path -LiteralPath $p) {
    $h = (Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash.ToLower()
    $i = Get-Item -LiteralPath $p
    Write-Output ("FOUND {0} size={1} mtime={2} sha256={3}" -f $n, $i.Length, $i.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $h)
  } else {
    Write-Output ("MISSING {0}" -f $n)
  }
}
Write-Output '=== LOGS ==='
$logs = Join-Path $W 'logs'
if (Test-Path -LiteralPath $logs) {
  Get-ChildItem -LiteralPath $logs -Force | Select-Object Name, Length, LastWriteTime | Format-Table -AutoSize | Out-String -Width 220
} else {
  Write-Output 'no logs dir'
}
Write-Output '=== DONE / ASK / CAPACITY FLAGS RECURSIVE (depth 2) ==='
Get-ChildItem -LiteralPath $W -Recurse -Force -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -match 'DONE|ASK_|CAPACITY|EXIT_G1_FLAIL|RUNNING.lock' } |
  Select-Object FullName, Length, LastWriteTime |
  Format-Table -AutoSize | Out-String -Width 260
Write-Output '=== PC LOCKS UNDER k2_replica ==='
Get-ChildItem -LiteralPath 'C:\Users\Administrator\k2_replica' -Filter 'RUNNING.lock*' -Recurse -ErrorAction SilentlyContinue |
  Select-Object FullName, Length, LastWriteTime |
  Format-Table -AutoSize | Out-String -Width 260
Write-Output '=== PROCESS CHECK (do not kill) ==='
foreach ($pid in @(368, 34092, 41964, 38808)) {
  $pr = Get-Process -Id $pid -ErrorAction SilentlyContinue
  if ($pr) {
    Write-Output ("ALIVE pid={0} name={1} start={2}" -f $pid, $pr.ProcessName, $pr.StartTime)
  } else {
    Write-Output ("DEAD pid={0}" -f $pid)
  }
}
Write-Output '=== RELATED PROCESSES (info only, do not kill) ==='
Get-Process -ErrorAction SilentlyContinue |
  Where-Object { $_.ProcessName -match 'codex|blender|ffplay|ChatGPT|Echo|python|powershell' } |
  Select-Object Id, ProcessName, StartTime |
  Format-Table -AutoSize | Out-String -Width 200
Write-Output '=== END ==='
