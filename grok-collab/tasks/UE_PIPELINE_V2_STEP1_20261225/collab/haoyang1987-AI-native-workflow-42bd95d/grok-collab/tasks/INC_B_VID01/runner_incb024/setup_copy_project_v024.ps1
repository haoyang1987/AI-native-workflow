# Setup inc_b_v0_2_4 from v0.2.3. ASCII. Web bumps tools tag to v0.2.4 (Codex must NOT edit tools).
$ErrorActionPreference = 'Stop'
$src = 'C:\Users\Administrator\playable_k2\inc_b_v0_2_3'
$dst = 'C:\Users\Administrator\playable_k2\inc_b_v0_2_4'
$rd  = 'C:\Users\Administrator\inc_b_v0_2_4'
$log = "$rd\robocopy_v024.log"
$env:PATH = 'C:\Users\Administrator\tools\node-v24.22.0-win-x64;' + $env:PATH
New-Item -ItemType Directory -Force -Path $rd | Out-Null
if (Test-Path $dst) { Write-Output 'ABORT_EXISTS'; exit 2 }
if (-not (Test-Path $src)) { Write-Output 'ABORT_SRC_MISSING'; exit 3 }
New-Item -ItemType Directory -Force -Path $dst | Out-Null
$rcArgs = @(
  $src, $dst, '/E',
  '/XD', 'dist', '_tmp', '_backup', 'shots_INC_B_v0.2.3', 'shots_v0_2_3',
  '/NFL','/NDL','/NJH','/NJS','/nc','/ns','/np','/R:1','/W:1'
)
$p = Start-Process -FilePath robocopy.exe -ArgumentList $rcArgs -Wait -PassThru -NoNewWindow -RedirectStandardOutput $log
Write-Output ('ROBOCOPY_EXIT=' + $p.ExitCode)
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
# Drop backups copied into NEW project only
Get-ChildItem -LiteralPath $dst -Directory -Force | Where-Object { $_.Name -like '_backup*' -or $_.Name -like '_tmp*' } | ForEach-Object {
  Remove-Item -LiteralPath $_.FullName -Recurse -Force
  Write-Output ('REMOVED_NEW ' + $_.Name)
}
# Remove stale STATUS/dist leftovers if any
Get-ChildItem -LiteralPath $dst -Filter 'STATUS_INC_B_P01_v0.2.3*' -File -ErrorAction SilentlyContinue | ForEach-Object {
  Remove-Item -LiteralPath $_.FullName -Force
  Write-Output ('REMOVED_STATUS ' + $_.Name)
}
# Bump tools version strings v0.2.3 -> v0.2.4 (Web side; freeze after)
$build = Join-Path $dst 'tools\build_v12.mjs'
$test  = Join-Path $dst 'tools\test_v12.mjs'
foreach ($f in @($build, $test)) {
  if (-not (Test-Path $f)) { Write-Output ('MISSING_TOOL ' + $f); exit 4 }
  $t = [IO.File]::ReadAllText($f)
  $n = $t.Replace('INC_B_P01 v0.2.3', 'INC_B_P01 v0.2.4').Replace('INC_B_P01_v0.2.3.html', 'INC_B_P01_v0.2.4.html').Replace('v0.2.3 display-only', 'v0.2.4 display-only').Replace('cfg_diff_incb023.cjs', 'cfg_diff_incb024.cjs')
  if ($n -eq $t) { Write-Output ('TOOLS_NO_CHANGE ' + $f); exit 5 }
  [IO.File]::WriteAllText($f, $n)
  Write-Output ('TOOLS_BUMPED ' + $f)
}
# Verify bump
$bt = [IO.File]::ReadAllText($build)
$tt = [IO.File]::ReadAllText($test)
if ($bt -notmatch 'INC_B_P01 v0\.2\.4' -or $bt -match 'INC_B_P01 v0\.2\.3') { Write-Output 'BUILD_BUMP_FAIL'; exit 6 }
if ($tt -notmatch 'INC_B_P01_v0\.2\.4\.html' -or $tt -match 'INC_B_P01_v0\.2\.3\.html') { Write-Output 'TEST_BUMP_FAIL'; exit 6 }
# Place TASK book into project
Copy-Item -LiteralPath "$rd\TASK_CODEX_v0_2_4.md" -Destination (Join-Path $dst 'TASK_CODEX_v0_2_4.md') -Force
# Remove old task book if copied
$oldTask = Join-Path $dst 'TASK_CODEX_v0_2_3.md'
if (Test-Path $oldTask) { Remove-Item $oldTask -Force; Write-Output 'REMOVED_OLD_TASK_BOOK' }
# CFG lock
$cfgPath = Join-Path $dst 'src\config.ts'
$cfg = (Get-FileHash -LiteralPath $cfgPath -Algorithm SHA256).Hash
Write-Output ('CFG=' + $cfg)
if ($cfg -ne 'C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E') {
  Write-Output 'CFG_MISMATCH'; exit 7
}
Copy-Item -LiteralPath $cfgPath -Destination "$rd\cfg_lock_C8ACDEC0.ts" -Force
Write-Output ('CFG_LOCK_COPY=' + (Get-FileHash -LiteralPath "$rd\cfg_lock_C8ACDEC0.ts" -Algorithm SHA256).Hash)
# Ensure no dist in new project
if (Test-Path (Join-Path $dst 'dist')) {
  Remove-Item -LiteralPath (Join-Path $dst 'dist') -Recurse -Force
  Write-Output 'REMOVED_DIST_DIR'
}
Write-Output 'SETUP_OK'
