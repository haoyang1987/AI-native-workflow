$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_cache_dynamic_r1_stage'
$sums=Join-Path $Stage 'SHA256SUMS.txt'
if (-not (Test-Path -LiteralPath $sums)) { Write-Output 'SHA256SUMS_MISSING'; exit 2 }
$fail=0
Get-Content -LiteralPath $sums | ForEach-Object {
  if (-not $_) { return }
  $hash, $name = $_ -split '  ',2
  $p=Join-Path $Stage $name
  if (-not (Test-Path -LiteralPath $p)) { Write-Output ("MISSING $name"); $script:fail++ ; return }
  $got=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
  if ($got -ne $hash.ToLower()) { Write-Output ("MISMATCH $name $got != $hash"); $script:fail++ } else { Write-Output ("OK $name $got") }
}
if ($fail -gt 0) { Write-Output "VERIFY_FAIL $fail"; exit 2 }
Write-Output 'STAGE_SHA_OK'
exit 0
