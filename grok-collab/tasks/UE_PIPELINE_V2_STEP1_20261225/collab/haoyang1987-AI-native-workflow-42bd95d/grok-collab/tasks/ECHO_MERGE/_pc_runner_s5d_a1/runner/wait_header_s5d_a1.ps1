$SEG = 'C:\Users\Administrator\echo_s5d_a1'; $LD = "$SEG\runner\logs"; $R = "$LD\echo_S5d_A1.runner.log"
$wp = (Get-Content "$LD\echo_S5d_A1.start.pid" -ErrorAction SilentlyContinue); Write-Output "WRAPPER_PID=$wp"
for ($i = 0; $i -lt 24; $i++) {
  if (Test-Path $R) { $t = Get-Content $R -Raw; if ($t -match 'HEADER r') { Write-Output 'HEADER_SEEN'; break }; if ($t -match 'EXIT FAIL|RETRYABLE capacity|REJECT|HEADER_MISMATCH|MODEL_UNAVAILABLE') { Write-Output 'EARLY_EVENT'; break } }
  if ($wp -and -not (Get-Process -Id $wp -ErrorAction SilentlyContinue)) { Write-Output 'WRAPPER_DEAD'; break }
  Start-Sleep -Seconds 15
}
Write-Output '=== runner.log'; Get-Content $R -ErrorAction SilentlyContinue
Write-Output '=== lock'; Get-Content "$SEG\RUNNING_S5d.lock" -ErrorAction SilentlyContinue
Write-Output '=== err head'; Get-Content "$LD\codex_echo_S5d_A1.err.log" -TotalCount 40 -ErrorAction SilentlyContinue
Write-Output ('WAIT_DONE ' + (Get-Date -Format o))
