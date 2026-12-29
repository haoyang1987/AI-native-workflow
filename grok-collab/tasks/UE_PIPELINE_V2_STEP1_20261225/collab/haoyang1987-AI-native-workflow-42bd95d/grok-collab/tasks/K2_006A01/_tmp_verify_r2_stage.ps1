$ErrorActionPreference='Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$Stage='C:\Users\Administrator\k2_replica\_g1_flail_r2_stage'
$sums=Join-Path $Stage 'SHA256SUMS.txt'
if (-not (Test-Path $sums)) { Write-Output 'MISSING_SHA256SUMS'; exit 2 }
$ok=0; $bad=0; $n=0
Get-Content -LiteralPath $sums -Encoding UTF8 | ForEach-Object {
  $line=$_.Trim()
  if (-not $line) { return }
  $parts=$line -split '\s+',2
  if ($parts.Count -lt 2) { Write-Output ("BAD_LINE " + $line); $script:bad++; return }
  $exp=$parts[0].ToLower(); $name=$parts[1].Trim()
  $fp=Join-Path $Stage $name
  $script:n++
  if (-not (Test-Path -LiteralPath $fp)) { Write-Output ("MISSING " + $name); $script:bad++; return }
  $got=(Get-FileHash -LiteralPath $fp -Algorithm SHA256).Hash.ToLower()
  if ($got -eq $exp) { Write-Output ("OK " + $name + " " + $got); $script:ok++ }
  else { Write-Output ("MISMATCH " + $name + " got=" + $got + " exp=" + $exp); $script:bad++ }
}
Write-Output ("VERIFY " + $ok + "/" + $n + " ok bad=" + $bad)
if ($bad -gt 0) { exit 2 } else { exit 0 }
