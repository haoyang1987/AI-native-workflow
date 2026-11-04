$ErrorActionPreference = 'Stop'
$rd = 'C:\Users\Administrator\k2b_v0_2_8'
$cd = 'C:\Users\Administrator\playable_k2\k2b_v0_2_8'
$tmp = 'C:\Users\Administrator\_k2b028_tmp'
New-Item -ItemType Directory -Force -Path $rd | Out-Null
New-Item -ItemType Directory -Force -Path $tmp | Out-Null
foreach ($lk in @("$rd\RUNNING.lock", "$cd\RUNNING.lock", 'C:\Users\Administrator\k2b_v0_2_7\RUNNING.lock', 'C:\Users\Administrator\playable_k2\k2b_v0_2_7\RUNNING.lock')) {
  if (Test-Path $lk) {
    $raw = (Get-Content -Raw $lk).Trim()
    $m = [regex]::Match($raw, 'wrapper_pid=(\d+)')
    if ($m.Success -and (Get-Process -Id ([int]$m.Groups[1].Value) -ErrorAction SilentlyContinue)) {
      Write-Output ('BLOCKER live_lock ' + $lk + ' :: ' + $raw); exit 9
    }
    if ($raw -match 'FINISHED_|status=FINISHED') { Write-Output ('NOTE finished_lock_ok ' + $lk); continue }
    Write-Output ('BLOCKER stale_lock ' + $lk + ' :: ' + $raw); exit 9
  }
}
if (Test-Path $cd) { Write-Output ('BLOCKER project_exists ' + $cd); exit 3 }
$need = @(
  'BRIEF_v028.md','RULES_AGENTS_s6.md','RULES_K2.md','TASK_CODEX_v0_2_8.md',
  'prep_k2b028.mjs','prompt_k2b028.txt','run_k2b_v0_2_8.tpl.ps1'
)
foreach ($f in $need) {
  $src = Join-Path $tmp $f
  if (-not (Test-Path $src)) { Write-Output ('BLOCKER missing_upload ' + $src); exit 3 }
  Copy-Item -LiteralPath $src -Destination (Join-Path $rd $f) -Force
}
Write-Output ('MATERIALS_OK rd=' + $rd)
$env:PATH = 'C:\Users\Administrator\tools\node-v24.22.0-win-x64;' + $env:PATH
Set-Location $rd
Write-Output ('PREP_START ' + (Get-Date -Format o))
& node .\prep_k2b028.mjs *>&1 | Tee-Object -FilePath "$tmp\prep_k2b028.out.txt"
$code = $LASTEXITCODE
Write-Output ('PREP_EXIT=' + $code)
if ($code -ne 0) { exit $code }
foreach ($f in @("$rd\start_k2b_v0_2_8.ps1","$rd\run_k2b_v0_2_8.ps1","$cd\tools_k2b_v028\shots_v028.mjs","$cd\tools_k2b_v028\acc_v028.mjs","$cd\src\config.ts")) {
  if (Test-Path $f) { Write-Output ('OK ' + $f) } else { Write-Output ('MISS ' + $f); exit 4 }
}
$cfg = (Get-FileHash -LiteralPath "$cd\src\config.ts" -Algorithm SHA256).Hash
Write-Output ('CFG=' + $cfg)
if ($cfg -ne '1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA') { Write-Output 'BLOCKER CONFIG_SHA_MISMATCH'; exit 5 }
Write-Output 'PREP_DONE'
