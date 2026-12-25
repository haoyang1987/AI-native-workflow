$ErrorActionPreference = 'Continue'
$root = 'C:\Users\Administrator\k2_008p01\dispatch_presets'
Write-Output '====EXIT===='
Get-Content (Join-Path $root 'EXIT_PRESETS.json') -Raw -Encoding UTF8
Write-Output '====STATUS===='
Get-Content (Join-Path $root 'STATUS.md') -Raw -Encoding UTF8
Write-Output '====STAGING===='
Get-ChildItem (Join-Path $root 'Staging') | ForEach-Object { '{0}|{1}|{2}' -f $_.Name,$_.Length,$_.LastWriteTime.ToString('s') }
Write-Output '====VALIDATE===='
$v = Join-Path $root 'logs\VALIDATE_PRESETS.json'
if (Test-Path $v) { Get-Content $v -Raw -Encoding UTF8 }
Write-Output '====DONE===='
$d = Join-Path $root 'logs\RUNNER_PRESETS_DONE.flag'
if (Test-Path $d) { Get-Content $d -Raw }
Write-Output '====NOTIFY===='
$n = Join-Path $root 'logs\notify_exit.out.log'
if (Test-Path $n) { Get-Content $n -Raw }
Write-Output '====GIT===='
git -C 'C:\Users\Administrator\k2_008p01\AI-native-workflow' rev-parse HEAD
git -C 'C:\Users\Administrator\k2_008p01\AI-native-workflow' log -3 --oneline
git -C 'C:\Users\Administrator\k2_008p01\AI-native-workflow' status -sb
Write-Output '====LOCK===='
if (Test-Path (Join-Path $root 'RUNNING.lock')) { 'LOCK_PRESENT' } else { 'LOCK_CLEARED' }
Write-Output '====EVIDENCE===='
Get-ChildItem (Join-Path $root 'evidence') | ForEach-Object { '{0}|{1}|{2}' -f $_.Name,$_.Length,(Get-FileHash $_.FullName -Algorithm SHA256).Hash }
$pkg = Join-Path $root 'Staging\K2_008P01_v1.1.0.html'
if (Test-Path $pkg) {
  Write-Output ('PACKAGE_SHA=' + (Get-FileHash $pkg -Algorithm SHA256).Hash)
  Write-Output ('PACKAGE_SIZE=' + (Get-Item $pkg).Length)
} else { Write-Output 'PACKAGE_MISSING' }
$old = Join-Path $root 'Staging\K2_008P01_v1.0.0.html'
if (Test-Path $old) { Write-Output ('V100_SHA=' + (Get-FileHash $old -Algorithm SHA256).Hash) }
