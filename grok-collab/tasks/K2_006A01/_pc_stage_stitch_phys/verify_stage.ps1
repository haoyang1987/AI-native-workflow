# Verify _stitch_phys_stage SHAs against SHA256SUMS.txt. Read-only.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_stitch_phys_stage'
$sums = Get-Content (Join-Path $Stage 'SHA256SUMS.txt')
$fail=0; $ok=0
foreach ($line in $sums) {
  if (-not $line.Trim()) { continue }
  $hash = $line.Substring(0,64).ToLower()
  $name = $line.Substring(66).Trim()
  if ($name -eq 'SHA256SUMS.txt') { continue }
  $p = Join-Path $Stage $name
  if (-not (Test-Path -LiteralPath $p)) { Write-Output "MISSING $name"; $fail++; continue }
  $got = (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
  if ($got -ne $hash) { Write-Output "MISMATCH $name expected=$hash actual=$got"; $fail++ }
  else { Write-Output "OK $name $got"; $ok++ }
}
Write-Output ("VERIFY ok=$ok fail=$fail")
if ($fail -gt 0) { exit 2 } else { exit 0 }
