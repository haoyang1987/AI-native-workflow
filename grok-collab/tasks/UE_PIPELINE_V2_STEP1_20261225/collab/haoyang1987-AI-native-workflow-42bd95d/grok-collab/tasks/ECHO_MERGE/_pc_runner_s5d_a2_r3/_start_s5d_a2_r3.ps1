# S5d A2 r3 start (ASCII): copy runner to exec dir outside SEG, launch hidden powershell, print pid.
$SEG = 'C:\Users\Administrator\echo_s5d_a2_r2'; $RD = "$SEG\runner"; $LD = "$RD\logs"; $X = 'C:\Users\Administrator\_runner_exec\echo_S5d_A2_r3'
New-Item -ItemType Directory -Force $LD, $X | Out-Null
if (Test-Path "$SEG\RUNNING_S5d.lock") { $lk = Get-Content "$SEG\RUNNING_S5d.lock" -Raw; if ($lk -match '(?m)^pid=(\d+)') { if (Get-Process -Id $matches[1] -ErrorAction SilentlyContinue) { Write-Output "ALREADY_RUNNING pid=$($matches[1])"; exit 9 } } }
$live = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -match 'run_s5d_a2(_r2|_r3)?\.ps1' }
if ($live) { Write-Output 'ALREADY_RUNNING_PROC'; exit 9 }
$codexLive = Get-CimInstance Win32_Process -Filter "Name='codex.exe'" | Where-Object { $_.CommandLine -match 'echo_s5d_a2|prompt_S5d_A2|run_s5d_a2' }
if ($codexLive) { Write-Output 'ALREADY_RUNNING_S5D_CODEX'; exit 9 }
Copy-Item -Force "$RD\run_s5d_a2_r3.ps1", "$RD\gate_s5d_a2_r3.py" $X
Write-Output ('EXEC_COPY ' + (Get-FileHash "$X\run_s5d_a2_r3.ps1").Hash.Substring(0,16) + ' ' + (Get-FileHash "$X\gate_s5d_a2_r3.py").Hash.Substring(0,16))
$p = Start-Process -FilePath powershell.exe -ArgumentList @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-WindowStyle', 'Hidden', '-File', "$X\run_s5d_a2_r3.ps1") -WorkingDirectory $SEG -WindowStyle Hidden -PassThru
$p.Id | Set-Content -Encoding ascii "$LD\echo_S5d_A2_r3.start.pid"
Write-Output ("STARTED_PID=" + $p.Id + " " + (Get-Date -Format o))
