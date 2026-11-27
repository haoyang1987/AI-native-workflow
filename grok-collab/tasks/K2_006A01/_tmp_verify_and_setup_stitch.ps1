$ErrorActionPreference='Stop'
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
$Stage='C:\Users\Administrator\k2_replica\_stitch_phys_stage'
Write-Output '=== VERIFY STAGE PACK ==='
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $Stage 'verify_stage.ps1')
if ($LASTEXITCODE -ne 0) { Write-Output 'VERIFY_STAGE_FAIL'; exit 2 }
Write-Output '=== VERIFY SRC FILMS ==='
$exp = @{
  'K2_006A01_g1_phys_L7.mp4'='80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'
  'K2_006A01_g2_phys_L10.mp4'='0c5b845c4734b3124ff7f6a1093a751d18b191153ad7127feb23922ebd682237'
  'K2_006A01_g3_phys_L11.mp4'='043a94f720d0a47fc7e5aa2752b910b60495c38da5d1c213a18822aa4579b39a'
}
$orig = @{
  'K2_006A01_g1_phys_L7.mp4'='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\out\K2_006A01_g1_phys_L7.mp4'
  'K2_006A01_g2_phys_L10.mp4'='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys\out\K2_006A01_g2_phys_L10.mp4'
  'K2_006A01_g3_phys_L11.mp4'='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\out\K2_006A01_g3_phys_L11.mp4'
}
$bad=0
foreach ($name in @('K2_006A01_g1_phys_L7.mp4','K2_006A01_g2_phys_L10.mp4','K2_006A01_g3_phys_L11.mp4')) {
  $sp = Join-Path $Stage ("src\" + $name)
  if (-not (Test-Path -LiteralPath $sp)) { Write-Output ("STAGE_SRC_MISSING " + $name); $bad++; continue }
  $ss = Get-Sha256 $sp
  $os = Get-Sha256 $orig[$name]
  Write-Output ("STAGE " + $name + " " + $ss)
  Write-Output ("ORIG  " + $name + " " + $os)
  if ($ss -ne $exp[$name]) { Write-Output ("STAGE_MISMATCH " + $name); $bad++ }
  if ($os -ne $exp[$name]) { Write-Output ("ORIG_MISMATCH " + $name); $bad++ }
  if ($ss -eq $exp[$name] -and $os -eq $exp[$name]) { Write-Output ("FILM_OK " + $name) }
}
if ($bad -gt 0) { Write-Output ('FILM_VERIFY_FAIL count=' + $bad); exit 2 }
Write-Output 'FILM_VERIFY_OK'
Write-Output '=== RECHECK LOCKS BEFORE SETUP ==='
$locks = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_stitch_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\RUNNING.lock'
)
foreach ($p in $locks) {
  if (Test-Path $p) { Write-Output ("LOCK_STILL_PRESENT " + $p); exit 1 } else { Write-Output ("NO_LOCK " + $p) }
}
if (Test-Path 'C:\Users\Administrator\k2_replica\K2_006A01_stitch_phys') {
  $existing = @(Get-ChildItem -LiteralPath 'C:\Users\Administrator\k2_replica\K2_006A01_stitch_phys' -Force)
  Write-Output ('W_EXISTS count=' + $existing.Count)
  if ($existing.Count -gt 0) { Write-Output 'W_NONEMPTY_ABORT'; exit 1 }
}
Write-Output '=== RUN SETUP ==='
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File (Join-Path $Stage 'setup_stitch.ps1')
if ($LASTEXITCODE -ne 0) { Write-Output ('SETUP_FAIL rc=' + $LASTEXITCODE); exit $LASTEXITCODE }
Write-Output '=== SETUP SCRIPT RETURNED ==='
