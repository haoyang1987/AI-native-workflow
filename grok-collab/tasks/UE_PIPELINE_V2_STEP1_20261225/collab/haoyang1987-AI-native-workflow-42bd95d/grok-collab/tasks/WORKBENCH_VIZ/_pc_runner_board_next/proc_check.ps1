$ErrorActionPreference = 'Continue'
function ShowPid([int]$procId) {
  $p = Get-CimInstance Win32_Process -Filter ("ProcessId={0}" -f $procId) -ErrorAction SilentlyContinue
  if ($p) {
    Write-Output ("PID={0} PPID={1} NAME={2} CMD={3}" -f $p.ProcessId, $p.ParentProcessId, $p.Name, $p.CommandLine)
  } else {
    Write-Output ("PID={0} MISSING" -f $procId)
  }
}
ShowPid 61332
ShowPid 18840
Write-Output '---children of 61332---'
Get-CimInstance Win32_Process -Filter 'ParentProcessId=61332' -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ("PID={0} NAME={1} CMD={2}" -f $_.ProcessId, $_.Name, $_.CommandLine) }
Write-Output '---children of 18840---'
Get-CimInstance Win32_Process -Filter 'ParentProcessId=18840' -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ("PID={0} NAME={1} CMD={2}" -f $_.ProcessId, $_.Name, $_.CommandLine) }
Write-Output '---codex processes (name match, not 006 path)---'
Get-CimInstance Win32_Process -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'codex' -or ($_.CommandLine -and $_.CommandLine -like '*codex-runs\\board_next*') } | ForEach-Object {
  Write-Output ("PID={0} PPID={1} NAME={2} CMD={3}" -f $_.ProcessId, $_.ParentProcessId, $_.Name, $_.CommandLine)
}
