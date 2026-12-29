$SEG = 'C:\Users\Administrator\echo_s5c'; $LD = "$SEG\runner\logs"; $R = "$LD\echo_S5c.runner.log"
$wp = (Get-Content "$LD\echo_S5c.start.pid" -ErrorAction SilentlyContinue); Write-Output "WRAPPER_PID=$wp"
for ($i = 0; $i -lt 20; $i++) {
  if (Test-Path $R) { $t = Get-Content $R -Raw; if ($t -match 'HEADER r') { Write-Output 'HEADER_SEEN'; break }; if ($t -match 'EXIT FAIL|RETRYABLE capacity|REJECT|HEADER_MISMATCH|MODEL_UNAVAILABLE') { Write-Output 'EARLY_EVENT'; break } }
  if ($wp -and -not (Get-Process -Id $wp -ErrorAction SilentlyContinue)) { Write-Output 'WRAPPER_DEAD'; break }
  Start-Sleep -Seconds 15
}
Write-Output '=== runner.log'; Get-Content $R -ErrorAction SilentlyContinue
Write-Output '=== lock'; Get-Content "$SEG\RUNNING_S5c.lock" -ErrorAction SilentlyContinue
Write-Output '=== err head'; Get-Content "$LD\codex_echo_S5c.err.log" -TotalCount 40 -ErrorAction SilentlyContinue
Write-Output ('WAIT_DONE ' + (Get-Date -Format o))
