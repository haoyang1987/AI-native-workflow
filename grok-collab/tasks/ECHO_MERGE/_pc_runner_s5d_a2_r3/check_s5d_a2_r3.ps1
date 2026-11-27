# S5d A2 r3 read-only liveness check (ASCII)
$SEG = 'C:\Users\Administrator\echo_s5d_a2_r2'; $LD = "$SEG\runner\logs"
Write-Output ('NOW ' + (Get-Date -Format o) + ' epoch=' + [DateTimeOffset]::Now.ToUnixTimeSeconds())
Get-Content "$LD\echo_S5d_A2_r3.runner.log" -ErrorAction SilentlyContinue | Select-String -Pattern 'HEADER|RETRYABLE|ATTEMPT|TIMEOUT|EXIT|GATE|CODEX_DONE|ZIPCHECK|ASK|HEARTBEAT|PACK|SKIP_PACK' | Select-Object -Last 15 | ForEach-Object { $_.Line }
Write-Output '=== lock'; Get-Content "$SEG\RUNNING_S5d.lock" -ErrorAction SilentlyContinue | Select-String '^(state|phase|pid|codex_pid|heartbeat|capacity|session|model|hard_timeout|wrap_at|stage|hop)' | ForEach-Object { $_.Line }
Write-Output '=== procs'; foreach ($f in @("$LD\echo_S5d_A2_r3.wrapper.pid", "$LD\codex_echo_S5d_A2_r3.pid", "$LD\echo_S5d_A2_r3.start.pid", "$LD\codex_echo_S5d_A2_r3.cmd.pid")) { if (Test-Path $f) { $i = (Get-Content $f -Raw).Trim(); Write-Output ("$f pid=$i alive=" + [bool](Get-Process -Id $i -ErrorAction SilentlyContinue)) } }
Write-Output '=== r2 zip'; if (Test-Path "$SEG\box_sync_echo_S5d_A2_r2.zip") { Write-Output ((Get-FileHash "$SEG\box_sync_echo_S5d_A2_r2.zip" -Algorithm SHA256).Hash.ToLower()) }
Write-Output '=== runner EXIT r3'; Get-Content "$SEG\runner\EXIT_runner_echo_S5d_A2_r3.flag" -ErrorAction SilentlyContinue
if (Test-Path "$SEG\ASK_S5d_A2.json") { Write-Output 'ASK_PENDING' }
