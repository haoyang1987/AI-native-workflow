$ErrorActionPreference='Stop'
$Dyn='C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726'
$src=Join-Path $Dyn 'RUNNING.lock'
$dest=Join-Path $Dyn 'RUNNING.lock.g1_flail_cache_dynamic_r1_collected.bak'
function Get-Sha256([string]$p) {
  if (-not (Test-Path -LiteralPath $p)) { return 'MISSING' }
  (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
}
Write-Output ('HOST={0} NOW={1}' -f $env:COMPUTERNAME, (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'))
if (-not (Test-Path -LiteralPath $src)) { Write-Output 'NO_LIVE_LOCK'; exit 2 }
$raw=Get-Content -LiteralPath $src -Raw
Write-Output '=== LOCK_BEFORE ==='
Write-Output $raw
$state=$null; $session=$null
try {
  $j=$raw | ConvertFrom-Json
  $state=[string]$j.state
  $session=[string]$j.session
} catch {
  if ($raw -match 'state=([^\r\n]+)') { $state=$Matches[1].Trim() }
  if ($raw -match 'session=([^\r\n]+)') { $session=$Matches[1].Trim() }
}
Write-Output ('PARSED state={0} session={1}' -f $state,$session)
if ($state -ne 'waiting_ask') { Write-Output 'REFUSING_NOT_WAITING_ASK'; exit 3 }
if ($session -ne '01a1e8e5-aa44-7650-b61f-6355d81e7619') { Write-Output 'REFUSING_SESSION_MISMATCH'; exit 3 }
# freeze r10 source unchanged by this rename
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
$blend=Get-Sha256 "$R10\work\K2_006A01_greybox_g1_flail.blend"
$exit=Get-Sha256 "$R10\EXIT_G1_FLAIL_r10.json"
if ($blend -ne '16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8') { Write-Output "R10_BLEND_MISMATCH $blend"; exit 2 }
if ($exit -ne 'd075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a') { Write-Output "R10_EXIT_MISMATCH $exit"; exit 2 }
if (Test-Path -LiteralPath $dest) {
  Write-Output 'DEST_EXISTS_INSPECT'
  Write-Output (Get-Sha256 $dest)
  $dest = Join-Path $Dyn ('RUNNING.lock.g1_flail_cache_dynamic_r1_collected.bak_' + (Get-Date -Format 'yyyyMMdd_HHmmss'))
  if (Test-Path -LiteralPath $dest) { Write-Output ('UNIQUE_DEST_ALSO_EXISTS ' + $dest); exit 3 }
  Write-Output ('USING_UNIQUE_DEST ' + $dest)
}
Move-Item -LiteralPath $src -Destination $dest
if (Test-Path -LiteralPath $src) { Write-Output 'MOVE_FAILED_SRC_STILL_PRESENT'; exit 2 }
if (-not (Test-Path -LiteralPath $dest)) { Write-Output 'MOVE_FAILED_DEST_MISSING'; exit 2 }
Write-Output ('RENAMED_OK ' + $dest)
Write-Output ('COLLECTED_SHA ' + (Get-Sha256 $dest))
$blend2=Get-Sha256 "$R10\work\K2_006A01_greybox_g1_flail.blend"
$exit2=Get-Sha256 "$R10\EXIT_G1_FLAIL_r10.json"
if ($blend2 -ne $blend -or $exit2 -ne $exit) { Write-Output 'R10_CHANGED_DURING_COLLECT'; exit 2 }
Write-Output 'COLLECT_OK'
exit 0
