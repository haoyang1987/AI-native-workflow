$deadline = (Get-Date).AddMinutes(4)
$rlog = 'C:\Users\Administrator\inc_b_v0_2_4\codex_incb024.runner.log'
$err  = 'C:\Users\Administrator\inc_b_v0_2_4\codex_incb024.log.err'
$wp   = 'C:\Users\Administrator\inc_b_v0_2_4\codex_incb024_wrapper.pid'
$cp   = 'C:\Users\Administrator\inc_b_v0_2_4\codex_incb024_cmd.pid'
$found = $false
while ((Get-Date) -lt $deadline) {
  Start-Sleep -Seconds 5
  if (-not (Test-Path $rlog)) { continue }
  $t = Get-Content $rlog -Raw -ErrorAction SilentlyContinue
  if ($null -eq $t) { continue }
  if ($t -match 'HEADER r\d+ model=\S+ reasoning_effort=\S+') { $found = $true; break }
  if ($t -match 'MODEL_DOWNGRADE|MODEL_UNAVAILABLE|EXIT FAIL|precheck_sha_mismatch|project_missing') { break }
}
Write-Output '====RUNNER===='
if (Test-Path $rlog) { Get-Content $rlog }
Write-Output '====PIDS===='
if (Test-Path $wp) { Write-Output ('wrapper=' + (Get-Content $wp -Raw).Trim()) }
if (Test-Path $cp) { Write-Output ('cmd=' + (Get-Content $cp -Raw).Trim()) }
Write-Output '====ERR_TAIL===='
if (Test-Path $err) { Get-Content $err -Tail 80 }
Write-Output ('FOUND_HEADER=' + $found)
