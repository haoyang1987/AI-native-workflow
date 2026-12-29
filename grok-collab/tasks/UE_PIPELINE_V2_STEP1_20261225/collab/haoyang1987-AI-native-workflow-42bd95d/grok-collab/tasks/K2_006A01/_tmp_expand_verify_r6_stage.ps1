$ErrorActionPreference='Stop'
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
$zip='C:\Users\Administrator\k2_replica\_tmp_g1_flail_r6_stage.zip'
$Stage='C:\Users\Administrator\k2_replica\_g1_flail_r6_stage'
$r5stage='C:\Users\Administrator\k2_replica\_g1_flail_r5_stage'
$r5w='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5'
if (-not (Test-Path -LiteralPath $zip)) { Write-Output "ZIP_MISSING $zip"; exit 2 }
if ($Stage -eq $r5stage -or $Stage -eq $r5w) { Write-Output 'REFUSING_R5_PATH'; exit 2 }
if (Test-Path -LiteralPath "$r5w\RUNNING.lock") { Write-Output 'R5_LOCK_EXISTS'; exit 2 }
Write-Output ('ZIP_SHA=' + (Get-Sha256 $zip))
Write-Output ('ZIP_BYTES=' + (Get-Item -LiteralPath $zip).Length)
if (Test-Path -LiteralPath $Stage) {
  $existing = @(Get-ChildItem -LiteralPath $Stage -File -ErrorAction SilentlyContinue)
  if ($existing.Count -gt 0) { Write-Output ("STAGE_ALREADY_HAS_FILES count=" + $existing.Count); exit 2 }
} else {
  New-Item -ItemType Directory -Force $Stage | Out-Null
}
Add-Type -AssemblyName System.IO.Compression.FileSystem
[System.IO.Compression.ZipFile]::ExtractToDirectory($zip, $Stage)
$sums = Get-Content -LiteralPath (Join-Path $Stage 'SHA256SUMS.txt')
$fail=0
foreach ($line in $sums) {
  if (-not $line.Trim()) { continue }
  $parts = $line -split '\s+',2
  $exp=$parts[0].ToLower(); $name=$parts[1].Trim()
  $p=Join-Path $Stage $name
  if (-not (Test-Path -LiteralPath $p)) { Write-Output ("MISSING " + $name); $fail++; continue }
  $g=Get-Sha256 $p
  if ($g -ne $exp) { Write-Output ("MISMATCH " + $name + " " + $g); $fail++ } else { Write-Output ("OK " + $name + " " + $g) }
}
# extra hard checks
$hard = @{
  'run_live_playback.py'='a4e8169d0bf89d9f1c459af693d6fb0ece24d4bc067b1cad43d226115fb63d63'
  'AGENTS.md'='d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96'
  'BRIEF.md'='3996816ee6368b70cc36a03c472c886a1af4a076a1c808fca113442338ce5602'
  'K2.md'='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
  'TASK.md'='86d328291aeff4ce00505c27be13f6612fba023b1897391fa15ce812f0e7bb29'
}
foreach ($k in $hard.Keys) {
  $g=Get-Sha256 (Join-Path $Stage $k)
  if ($g -ne $hard[$k]) { Write-Output ("HARD_MISMATCH " + $k + " " + $g); $fail++ }
}
# confirm r5 stage playback untouched
$r5pb=Join-Path $r5stage 'run_live_playback.py'
if (Test-Path $r5pb) {
  $g=Get-Sha256 $r5pb
  if ($g -ne '8132bc64c30e6684f1d965edc301a7f9efe76d4b7398b03ce0ff8680c51c2ee3') { Write-Output ("R5_STAGE_PLAYBACK_MUTATED " + $g); $fail++ } else { Write-Output 'R5_STAGE_PLAYBACK_UNTOUCHED' }
}
if ($fail -ne 0) { Write-Output ("VERIFY_FAIL count=" + $fail); exit 2 }
Write-Output 'VERIFY_OK'
# pre-setup lock/port check
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876_BUSY state={0} pid={1}' -f $_.State,$_.OwningProcess) }; exit 3 }
$bl = Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) }; exit 3 }
Write-Output 'PORT_FREE_NO_BLENDER'
Write-Output '=== RUN SETUP ==='
& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $Stage 'setup_g1_flail_r6.ps1')
$rc=$LASTEXITCODE
Write-Output ("SETUP_RC=" + $rc)
exit $rc
