$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

$dir = 'C:\Users\Administrator\k2_ref_library\v8_3_4_20261125'
Write-Output "==== LIST_BEFORE_FILE ===="
$before = Join-Path $dir 'report_list_before.json'
if (Test-Path $before) { Get-Content -Raw -Encoding UTF8 $before | Write-Output } else { Write-Output 'MISSING' }
Write-Output "==== UPDATE_LIBRARY_JSON ===="
$upd = Join-Path $dir 'update_library.json'
if (Test-Path $upd) { Get-Content -Raw -Encoding UTF8 $upd | Write-Output } else { Write-Output 'MISSING' }

Write-Output "==== LIST_KEYWORD_c7ff5ea9 ===="
$a = & adclaw-cli report list --keyword c7ff5ea9 --json
if ($a -is [System.Array]) { $aText = ($a -join [Environment]::NewLine) } else { $aText = [string]$a }
Write-Output $aText

Write-Output "==== LIST_KEYWORD_v831 ===="
$b = & adclaw-cli report list --keyword "v8.3.1" --json
if ($b -is [System.Array]) { $bText = ($b -join [Environment]::NewLine) } else { $bText = [string]$b }
Write-Output $bText

Write-Output "==== LIST_HELP ===="
& adclaw-cli report list --help
Write-Output "==== UPLOAD_HELP ===="
& adclaw-cli report upload --help

$npm = 'C:\Users\Administrator\AppData\Roaming\npm\node_modules\@funplus\adclaw-cli'
Write-Output ("CLI_PKG_EXISTS=" + (Test-Path $npm))
if (Test-Path $npm) {
  Get-ChildItem $npm -Recurse -File -Filter *.js | Where-Object { $_.Name -match 'report|request' } | ForEach-Object { Write-Output ("JS=" + $_.FullName) }
  $pkg = Join-Path $npm 'package.json'
  if (Test-Path $pkg) { Write-Output "PACKAGE_JSON"; Get-Content -Raw $pkg | Write-Output }
}

Write-Output "==== SEARCH_LONGWAIT_SCRIPTS ===="
$roots = @(
  'C:\Users\Administrator\k2_ref_library',
  'C:\Users\Administrator'
)
Get-ChildItem -Path 'C:\Users\Administrator\k2_ref_library' -Recurse -File -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -match 'upload|longwait|reportRequest|v8_2_1' } |
  ForEach-Object { Write-Output ("FOUND=" + $_.FullName + " BYTES=" + $_.Length + " MTIME=" + $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss')) }

Write-Output "PROBE2_OK"
