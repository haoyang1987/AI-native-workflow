$ErrorActionPreference = 'Continue'
Write-Output 'HOST=' + $env:COMPUTERNAME
Write-Output ('TIME=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output '===== WindowsApps OpenAI.Codex dirs ====='
Get-ChildItem -LiteralPath 'C:\Program Files\WindowsApps' -Directory -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -like 'OpenAI.Codex*' } |
  ForEach-Object { Write-Output $_.FullName }
Write-Output '===== Appx OpenAI.Codex ====='
Get-AppxPackage -AllUsers | Where-Object { $_.Name -like 'OpenAI.Codex*' } |
  ForEach-Object {
    Write-Output ('Name=' + $_.Name)
    Write-Output ('Version=' + $_.Version)
    Write-Output ('Status=' + $_.Status)
    Write-Output ('InstallLocation=' + $_.InstallLocation)
    Write-Output ('PackageFullName=' + $_.PackageFullName)
    Write-Output '---'
  }
Write-Output '===== exe candidates ====='
$exes = Get-ChildItem -LiteralPath 'C:\Program Files\WindowsApps' -Recurse -Filter 'codex.exe' -ErrorAction SilentlyContinue
foreach ($exe in $exes) {
  $p = $exe.FullName
  $svc = Join-Path $exe.DirectoryName 'codex-windows-sandbox-service.exe'
  $ver = ''
  try { $ver = & $p --version 2>&1 | Out-String } catch { $ver = $_.Exception.Message }
  Write-Output ('EXE=' + $p)
  Write-Output ('SVC_EXISTS=' + (Test-Path -LiteralPath $svc))
  Write-Output ('SVC=' + $svc)
  Write-Output ('VER=' + $ver.Trim())
  Write-Output '---'
}
Write-Output '===== python ====='
$py = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
Write-Output ('PY_EXISTS=' + (Test-Path -LiteralPath $py))
if (Test-Path -LiteralPath $py) { Write-Output (& $py --version 2>&1 | Out-String) }
Write-Output '===== workdirs ====='
Write-Output ('V04_EXISTS=' + (Test-Path -LiteralPath 'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale'))
Write-Output ('V03_EXISTS=' + (Test-Path -LiteralPath 'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2'))
if (Test-Path -LiteralPath 'C:\Users\Administrator\codex-runs') {
  Get-ChildItem -LiteralPath 'C:\Users\Administrator\codex-runs' | ForEach-Object { Write-Output $_.FullName }
}
Write-Output '===== v04 lock on PC if any ====='
$v04lock = 'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale\RUNNING.lock'
$v04lock2 = 'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale\RUNNING_V04.lock'
Write-Output ('V04_RUNNING.lock=' + (Test-Path -LiteralPath $v04lock))
Write-Output ('V04_RUNNING_V04.lock=' + (Test-Path -LiteralPath $v04lock2))
Write-Output 'DONE'
