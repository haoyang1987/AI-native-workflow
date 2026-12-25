$ErrorActionPreference = 'Continue'
$root = 'C:\Users\Administrator\k2_008p01\dispatch_presets'
$exitPath = Join-Path $root 'EXIT_PRESETS.json'
$doneFlag = Join-Path $root 'logs\RUNNER_PRESETS_DONE.flag'
$deadline = [DateTimeOffset]::Parse('2026-12-08T23:44:00+08:00')
while ($true) {
  if (Test-Path $exitPath) {
    Write-Output ('EXIT_PRESENT at ' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
    Get-Content $exitPath -Raw -Encoding UTF8
    if (Test-Path $doneFlag) { Get-Content $doneFlag -Raw }
    if (Test-Path (Join-Path $root 'STATUS.md')) { Write-Output '---STATUS---'; Get-Content (Join-Path $root 'STATUS.md') -Raw -Encoding UTF8 }
    if (Test-Path (Join-Path $root 'Staging\K2_008P01_v1.1.0.html')) {
      $h = (Get-FileHash (Join-Path $root 'Staging\K2_008P01_v1.1.0.html') -Algorithm SHA256).Hash
      Write-Output ('PACKAGE_SHA=' + $h)
      Write-Output ('PACKAGE_SIZE=' + (Get-Item (Join-Path $root 'Staging\K2_008P01_v1.1.0.html')).Length)
    } else { Write-Output 'PACKAGE_MISSING' }
    if (Test-Path (Join-Path $root 'RUNNING.lock')) { Write-Output 'LOCK_STILL_PRESENT' } else { Write-Output 'LOCK_CLEARED' }
    exit 0
  }
  if ((Get-Date) -gt $deadline.LocalDateTime) {
    Write-Output ('DEADLINE_NO_EXIT at ' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
    if (Test-Path (Join-Path $root 'RUNNING.lock')) { Get-Content (Join-Path $root 'RUNNING.lock') -Raw }
    if (Test-Path (Join-Path $root 'logs\codex_PRESETS_exec.log')) { Get-Content (Join-Path $root 'logs\codex_PRESETS_exec.log') -Tail 50 }
    exit 2
  }
  Start-Sleep -Seconds 60
}
