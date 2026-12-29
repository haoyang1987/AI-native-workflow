$SEG = 'C:\Users\Administrator\echo_s6a_r3b'; $LD = "$SEG\runner\logs"; $R = "$LD\echo_S6a_r3b.runner.log"
$wp = (Get-Content "$LD\echo_S6a_r3b.start.pid" -ErrorAction SilentlyContinue); Write-Output "WRAPPER_PID=$wp"
for ($i = 0; $i -lt 16; $i++) {
  if (Test-Path $R) { $t = Get-Content $R -Raw; if ($t -match 'HEADER r') { Write-Output 'HEADER_SEEN'; break }; if ($t -match 'EXIT FAIL|RETRYABLE capacity|REJECT') { Write-Output 'EARLY_EVENT'; break } }
  if (-not (Get-Process -Id $wp -ErrorAction SilentlyContinue)) { Write-Output 'WRAPPER_DEAD'; break }
  Start-Sleep -Seconds 15
}
Write-Output '=== runner.log'; Get-Content $R -ErrorAction SilentlyContinue
Write-Output '=== lock'; Get-Content "$SEG\RUNNING_S6a_r3b.lock" -ErrorAction SilentlyContinue
Write-Output '=== err head'; Get-Content "$LD\codex_echo_S6a_r3b.err.log" -TotalCount 25 -ErrorAction SilentlyContinue
Write-Output ('WAIT_DONE ' + (Get-Date -Format o))
