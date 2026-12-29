# Setup k2_phaser_v3_7 from v3_6_9_2. ASCII.
$ErrorActionPreference = 'Stop'
$src = 'C:\Users\Administrator\playable_k2\k2_phaser_v3_6_9_2'
$dst = 'C:\Users\Administrator\playable_k2\k2_phaser_v3_7'
$log = 'C:\Users\Administrator\k2_002_v3_7\robocopy_v37.log'
$env:PATH = 'C:\Users\Administrator\tools\node-v24.22.0-win-x64;' + $env:PATH
if (Test-Path $dst) { Write-Output 'ABORT_EXISTS'; exit 2 }
New-Item -ItemType Directory -Force -Path $dst | Out-Null
$rcArgs = @(
  $src, $dst, '/E',
  '/XD', 'dist', 'shots_v3_6_9_2', '_tmp_v3692', 'logs_v3692',
  '/NFL','/NDL','/NJH','/NJS','/nc','/ns','/np','/R:1','/W:1'
)
$p = Start-Process -FilePath robocopy.exe -ArgumentList $rcArgs -Wait -PassThru -NoNewWindow -RedirectStandardOutput $log
Write-Output ('ROBOCOPY_EXIT=' + $p.ExitCode)
# Drop backups copied into NEW project only (source untouched)
Get-ChildItem -LiteralPath $dst -Directory -Force | Where-Object { $_.Name -like '_backup*' -or $_.Name -like '_tmp*' } | ForEach-Object {
  Remove-Item -LiteralPath $_.FullName -Recurse -Force
  Write-Output ('REMOVED_NEW ' + $_.Name)
}
# Restore node_modules/**/dist that /XD dist removed
$nmSrc = Join-Path $src 'node_modules'
if (Test-Path $nmSrc) {
  Get-ChildItem -Path $nmSrc -Directory -Recurse -Filter dist -ErrorAction SilentlyContinue | ForEach-Object {
    $rel = $_.FullName.Substring($src.Length).TrimStart('\')
    $td = Join-Path $dst $rel
    if (-not (Test-Path $td)) {
      New-Item -ItemType Directory -Force -Path $td | Out-Null
      $null = Start-Process -FilePath robocopy.exe -ArgumentList @($_.FullName, $td, '/E', '/NFL','/NDL','/NJH','/NJS','/nc','/ns','/np','/R:1','/W:1') -Wait -PassThru -NoNewWindow
    }
  }
  Write-Output 'RESTORED_NODE_MODULE_DISTS'
}
$cfgPath = Join-Path $dst 'src\config.ts'
$cfg = (Get-FileHash -LiteralPath $cfgPath -Algorithm SHA256).Hash
Write-Output ('CFG=' + $cfg)
if ($cfg -ne '69BF31D887E9F8EE81B4D29BB4406D87F77A301ABB2537F20D6FB4BFC96EC190') {
  Write-Output 'CFG_MISMATCH'; exit 3
}
Set-Location $dst
npm test 2>&1 | Tee-Object -FilePath 'C:\Users\Administrator\k2_002_v3_7\npm_test_setup_v37.txt' | Select-Object -Last 30
Write-Output ('NPM_TEST_EXIT=' + $LASTEXITCODE)
if ($LASTEXITCODE -ne 0) { exit 4 }
Write-Output 'SETUP_OK'
