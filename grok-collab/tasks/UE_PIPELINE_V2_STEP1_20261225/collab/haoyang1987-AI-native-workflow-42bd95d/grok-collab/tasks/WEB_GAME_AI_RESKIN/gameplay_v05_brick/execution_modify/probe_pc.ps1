$ErrorActionPreference = 'Continue'
Write-Output ('NOW=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
Write-Output '======= CODEX PROCS ======='
Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'codex' } | ForEach-Object {
  Write-Output ('PID=' + $_.ProcessId + ' NAME=' + $_.Name)
  Write-Output $_.CommandLine
  Write-Output '----'
}
Write-Output '======= BOARD_NEXT LOCKS ======='
Get-ChildItem -Path 'C:\Users\Administrator\codex-runs\board_next' -Recurse -Force -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'RUNNING|lock' } | ForEach-Object { Write-Output ($_.FullName + ' ' + $_.Length + ' ' + $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss')) }
Write-Output '======= V05 LOCKS ======='
Get-ChildItem -Path 'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall' -Force -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'RUNNING|lock' } | ForEach-Object { Write-Output ($_.FullName + ' ' + $_.Length) }
Write-Output '======= OFFICIAL EXE ======='
Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -like 'OpenAI.Codex_*' } | ForEach-Object { Write-Output $_.FullName }
Get-ChildItem 'C:\Program Files\WindowsApps' -Recurse -Filter 'codex.exe' -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ($_.FullName + ' ' + $_.Length + ' ' + $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss')) }
Get-Command codex -ErrorAction SilentlyContinue | Format-List *
Write-Output '======= DONE ======='
