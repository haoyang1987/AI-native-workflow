# S5d A1 read-only liveness check (ASCII)
$SEG = 'C:\Users\Administrator\echo_s5d_a1'; $LD = "$SEG\runner\logs"
Write-Output ('NOW ' + (Get-Date -Format o) + ' epoch=' + [DateTimeOffset]::Now.ToUnixTimeSeconds())
Get-Content "$LD\echo_S5d_A1.runner.log" -ErrorAction SilentlyContinue | Select-String -Pattern 'HEADER|RETRYABLE|ATTEMPT|TIMEOUT|EXIT|GATE|CODEX_DONE|ZIPCHECK|ASK|HEARTBEAT|PACK' | Select-Object -Last 15 | ForEach-Object { $_.Line }
Write-Output '=== lock'; Get-Content "$SEG\RUNNING_S5d.lock" -ErrorAction SilentlyContinue | Select-String '^(state|phase|pid|codex_pid|heartbeat|capacity|session)' | ForEach-Object { $_.Line }
Write-Output '=== procs'; foreach ($f in @("$LD\echo_S5d_A1.wrapper.pid", "$LD\codex_echo_S5d_A1.pid", "$LD\echo_S5d_A1.start.pid")) { if (Test-Path $f) { $i = (Get-Content $f -Raw).Trim(); Write-Output ("$f pid=$i alive=" + [bool](Get-Process -Id $i -ErrorAction SilentlyContinue)) } }
Write-Output '=== out'; Get-ChildItem "$SEG\out_S5d" -Recurse -File -ErrorAction SilentlyContinue | ForEach-Object { $_.FullName.Substring($SEG.Length + 1) + ' ' + $_.Length + ' ' + $_.LastWriteTime.ToString('HH:mm:ss') }
if (Test-Path "$SEG\ASK_S5d_A1.json") { Write-Output 'ASK_PENDING' }
Write-Output '=== runner EXIT'; Get-Content "$SEG\runner\EXIT_runner_echo_S5d_A1.flag" -ErrorAction SilentlyContinue
