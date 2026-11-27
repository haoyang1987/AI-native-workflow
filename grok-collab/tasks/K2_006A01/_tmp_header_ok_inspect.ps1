$ErrorActionPreference='Continue'
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output '=== LOCK ==='
Get-Content 'C:\Users\Administrator\k2_replica\K2_006A01_stitch_phys\RUNNING.lock' -Raw
# process tree from runner 36076 and lock codex_pid 37656
function Show-Tree($pid0, $depth) {
  $p = Get-CimInstance Win32_Process -Filter ("ProcessId=" + $pid0) -ErrorAction SilentlyContinue
  if (-not $p) { Write-Output ('DEAD pid=' + $pid0); return }
  $cl = $p.CommandLine
  if ($cl -and $cl.Length -gt 280) { $cl = $cl.Substring(0,280) }
  Write-Output (('  '*$depth) + 'PID=' + $p.ProcessId + ' PPID=' + $p.ParentProcessId + ' NAME=' + $p.Name + ' CL=' + $cl)
  Get-CimInstance Win32_Process -Filter ("ParentProcessId=" + $pid0) -ErrorAction SilentlyContinue | ForEach-Object {
    Show-Tree $_.ProcessId ($depth+1)
  }
}
Write-Output '=== TREE runner 36076 ==='
Show-Tree 36076 0
Write-Output '=== TREE lock-codex 37656 ==='
Show-Tree 37656 0
Write-Output '=== blender / mcp / ffplay (info only) ==='
Get-CimInstance Win32_Process | Where-Object {
  $_.Name -match 'blender|ffplay' -or ($_.CommandLine -and $_.CommandLine -match '9876|blender-mcp|BlenderMCP')
} | ForEach-Object {
  Write-Output ('PID=' + $_.ProcessId + ' NAME=' + $_.Name + ' CL=' + $_.CommandLine)
}
Write-Output '=== leftover desktop (do not touch) ==='
foreach ($id in @(20640,36816)) {
  $p = Get-CimInstance Win32_Process -Filter ("ProcessId=" + $id) -ErrorAction SilentlyContinue
  if ($p) { Write-Output ('STILL_ALIVE pid=' + $id + ' NAME=' + $p.Name) } else { Write-Output ('GONE pid=' + $id) }
}
Write-Output 'DONE'
