# S5c start (ASCII): copy runner to exec dir outside SEG, launch hidden powershell, print pid.
$SEG = 'C:\Users\Administrator\echo_s5c'; $RD = "$SEG\runner"; $LD = "$RD\logs"; $X = 'C:\Users\Administrator\_runner_exec\echo_S5c'
New-Item -ItemType Directory -Force $LD, $X | Out-Null
if (Test-Path "$SEG\RUNNING_S5c.lock") { $lk = Get-Content "$SEG\RUNNING_S5c.lock" -Raw; if ($lk -match '(?m)^pid=(\d+)') { if (Get-Process -Id $matches[1] -ErrorAction SilentlyContinue) { Write-Output "ALREADY_RUNNING pid=$($matches[1])"; exit 9 } } }
$live = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -match 'run_s5c\.ps1' }
if ($live) { Write-Output 'ALREADY_RUNNING_PROC'; exit 9 }
Copy-Item -Force "$RD\run_s5c.ps1", "$RD\gate_s5c.py" $X
Write-Output ('EXEC_COPY ' + (Get-FileHash "$X\run_s5c.ps1").Hash.Substring(0,16) + ' ' + (Get-FileHash "$X\gate_s5c.py").Hash.Substring(0,16))
$p = Start-Process -FilePath powershell.exe -ArgumentList @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-WindowStyle', 'Hidden', '-File', "$X\run_s5c.ps1") -WorkingDirectory $SEG -WindowStyle Hidden -PassThru
$p.Id | Set-Content -Encoding ascii "$LD\echo_S5c.start.pid"
Write-Output ("STARTED_PID=" + $p.Id + " " + (Get-Date -Format o))
