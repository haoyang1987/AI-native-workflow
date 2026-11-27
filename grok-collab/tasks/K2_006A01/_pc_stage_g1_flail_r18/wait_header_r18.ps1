$W = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r18'
$hdr = Join-Path $W 'logs\HEADER_G1_FLAIL_r18.txt'
$deadline = (Get-Date).AddMinutes(70)
while (-not (Test-Path -LiteralPath $hdr) -and ((Get-Date) -lt $deadline)) {
  Start-Sleep -Seconds 5
  $cap = Join-Path $W 'logs\CAPACITY_EXHAUSTED.flag'
  if (Test-Path -LiteralPath $cap) { break }
}
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-dd HH:mm:ss zzz'))
if (Test-Path -LiteralPath $hdr) {
  Write-Output '===== HEADER ====='
  Write-Output ([IO.File]::ReadAllText($hdr))
} else {
  Write-Output 'HEADER_NOT_YET'
}
$lock = Join-Path $W 'RUNNING.lock'
if (Test-Path -LiteralPath $lock) {
  Write-Output '===== LOCK ====='
  Write-Output ([IO.File]::ReadAllText($lock))
}
$launch = Join-Path $W 'logs\runner_launch.txt'
if (Test-Path -LiteralPath $launch) {
  Write-Output '===== LAUNCH ====='
  Write-Output ([IO.File]::ReadAllText($launch))
}
$arch = Join-Path $W 'logs\r17_lock_archive.txt'
if (Test-Path -LiteralPath $arch) {
  Write-Output '===== R17 ARCHIVE ====='
  Write-Output ([IO.File]::ReadAllText($arch))
}
$pre = Join-Path $W 'logs\PREFLIGHT_r18.json'
if (Test-Path -LiteralPath $pre) {
  Write-Output '===== PREFLIGHT ====='
  Write-Output ([IO.File]::ReadAllText($pre))
}
$try = Join-Path $W 'logs\codex_G1_FLAIL_r18_try.log'
if (Test-Path -LiteralPath $try) {
  Write-Output '===== TRY LOG HEAD ====='
  Get-Content -LiteralPath $try -TotalCount 40
}
$capf = Join-Path $W 'logs\CAPACITY_EXHAUSTED.flag'
if (Test-Path -LiteralPath $capf) {
  Write-Output '===== CAPACITY ====='
  Write-Output ([IO.File]::ReadAllText($capf))
}
