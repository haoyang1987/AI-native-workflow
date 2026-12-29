$ErrorActionPreference='Continue'
$w='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r12'
Write-Output ('NOW=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Write-Output '======= workdir top ======='
if (Test-Path -LiteralPath $w) {
  Get-ChildItem -LiteralPath $w -Force | Select-Object Mode,LastWriteTime,Length,Name | Format-Table -AutoSize | Out-String -Width 220
} else {
  Write-Output 'MISSING workdir'
}
Write-Output '======= recursive key files ======='
if (Test-Path -LiteralPath $w) {
  Get-ChildItem -LiteralPath $w -Recurse -Force -ErrorAction SilentlyContinue |
    Where-Object { $_.Name -match 'EXIT|ASK_G1|validation|STATUS|RUNNER_DONE|NOTIFY|HEADER|official|DONE' } |
    Select-Object LastWriteTime,Length,FullName |
    Sort-Object LastWriteTime |
    Format-Table -AutoSize | Out-String -Width 280
}
Write-Output '======= _runner ======='
$r = Join-Path $w '_runner'
if (Test-Path -LiteralPath $r) {
  Get-ChildItem -LiteralPath $r -Force | Select-Object LastWriteTime,Length,Name | Format-Table -AutoSize | Out-String -Width 220
}
Write-Output '======= logs dir ======='
$l = Join-Path $w 'logs'
if (Test-Path -LiteralPath $l) {
  Get-ChildItem -LiteralPath $l -Force | Select-Object LastWriteTime,Length,Name | Format-Table -AutoSize | Out-String -Width 220
}
Write-Output '======= lock if present ======='
$lock = Join-Path $w 'RUNNING.lock'
if (Test-Path -LiteralPath $lock) { Get-Content -LiteralPath $lock -Raw -Encoding UTF8 }
