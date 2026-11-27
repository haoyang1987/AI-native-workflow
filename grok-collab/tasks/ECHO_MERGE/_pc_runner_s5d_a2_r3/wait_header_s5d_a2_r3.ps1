# S5d A2 r3 wait_header (ASCII). Print HEADER, cmd line, UTF-8 strict err.log, prompt delivery.
$SEG = 'C:\Users\Administrator\echo_s5d_a2_r2'; $LD = "$SEG\runner\logs"; $R = "$LD\echo_S5d_A2_r3.runner.log"
$ERR = "$LD\codex_echo_S5d_A2_r3.err.log"; $PROMPT = "$SEG\runner\prompt_S5d_A2_r3.md"
$wp = (Get-Content "$LD\echo_S5d_A2_r3.start.pid" -ErrorAction SilentlyContinue); Write-Output "WRAPPER_PID=$wp"
for ($i = 0; $i -lt 24; $i++) {
  if (Test-Path $R) { $t = Get-Content $R -Raw; if ($t -match 'HEADER r') { Write-Output 'HEADER_SEEN'; break }; if ($t -match 'EXIT FAIL|RETRYABLE capacity|REJECT|HEADER_MISMATCH|MODEL_UNAVAILABLE|LOCKED') { Write-Output 'EARLY_EVENT'; break } }
  if ($wp -and -not (Get-Process -Id $wp -ErrorAction SilentlyContinue)) { Write-Output 'WRAPPER_DEAD'; break }
  Start-Sleep -Seconds 15
}
Write-Output '=== runner.log'; Get-Content $R -ErrorAction SilentlyContinue
Write-Output '=== lock'; Get-Content "$SEG\RUNNING_S5d.lock" -ErrorAction SilentlyContinue
Write-Output '=== cmd file'; Get-Content "$LD\_codex_attempt_echo_S5d_A2_r3.cmd" -ErrorAction SilentlyContinue
Write-Output '=== err head'; if (Test-Path $ERR) {
  $bytes = [IO.File]::ReadAllBytes($ERR)
  Write-Output ("ERR_BYTES=" + $bytes.Length)
  $utf8strict = New-Object Text.UTF8Encoding $false, $true
  $fffd = $false; $dec_ok = 'OK'
  try { $null = $utf8strict.GetString($bytes) } catch { $dec_ok = 'FAIL_STRICT'; $fffd = $true }
  $txt = [Text.Encoding]::UTF8.GetString($bytes)
  if ($txt.ToCharArray() -contains [char]0xFFFD) { $fffd = $true; $dec_ok = 'HAS_U+FFFD' }
  Write-Output ("ERR_UTF8_STRICT=" + $dec_ok + " has_fffd=" + $fffd)
  ($txt -split "`r?`n") | Select-Object -First 80
}
Write-Output '=== prompt delivery'
if (Test-Path $PROMPT) {
  $ph = (Get-FileHash -LiteralPath $PROMPT -Algorithm SHA256).Hash.ToLower()
  $ps = (Get-Item $PROMPT).Length
  Write-Output ("PROMPT_SHA=" + $ph + " bytes=" + $ps)
}
if (Test-Path $R) {
  $rl = Get-Content $R -Raw
  if ($rl -match 'prompt=([0-9a-f]{64})') { Write-Output ("RUNNER_LOG_PROMPT_SHA=" + $matches[1]) }
}
Write-Output '=== pids'
foreach ($f in @("$LD\echo_S5d_A2_r3.wrapper.pid", "$LD\codex_echo_S5d_A2_r3.cmd.pid", "$LD\codex_echo_S5d_A2_r3.pid", "$LD\echo_S5d_A2_r3.start.pid")) {
  if (Test-Path $f) { $i = (Get-Content $f -Raw).Trim(); Write-Output ("$f pid=$i alive=" + [bool](Get-Process -Id $i -ErrorAction SilentlyContinue)) }
}
Write-Output ('WAIT_DONE ' + (Get-Date -Format o))
