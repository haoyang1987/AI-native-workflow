# verify stage SHA256SUMS (ASCII-safe)
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_g1_flail_r11_stage'
$sums=Join-Path $Stage 'SHA256SUMS.txt'
$bad=0
$ok=0
Get-Content -LiteralPath $sums | ForEach-Object {
  if (-not $_) { return }
  $h, $n = $_.Substring(0,64), $_.Substring(66)
  $f=Join-Path $Stage $n
  if (-not (Test-Path -LiteralPath $f)) { Write-Output ("MISSING " + $n); $script:bad++ ; return }
  $g=(Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower()
  if ($g -ne $h.ToLower()) { Write-Output ("MISMATCH " + $n + " " + $g); $script:bad++ } else { Write-Output ("OK " + $n); $script:ok++ }
}
Write-Output ("VERIFY_OK=" + $ok + " BAD=" + $bad)
if ($bad -gt 0) { exit 2 }
