$ErrorActionPreference = 'Continue'
Write-Output '===CLI==='
& 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe' --version
Write-Output '===9876==='
netstat -ano | findstr ':9876'
Write-Output '===BLENDER==='
Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match 'blender' } | ForEach-Object { '{0} {1}' -f $_.Id, $_.ProcessName }
Write-Output '===K2 RUNNER NAMES==='
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -and $_.CommandLine -match 'K2_006A01|run_k2|greybox|G2' } | ForEach-Object { 'PID={0} NAME={1} CMD={2}' -f $_.ProcessId, $_.Name, $_.CommandLine }
Write-Output 'PRECHECK2_DONE'
