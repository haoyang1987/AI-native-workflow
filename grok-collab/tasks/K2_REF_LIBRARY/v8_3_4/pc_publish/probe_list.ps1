$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$OutputEncoding = [Console]::OutputEncoding
chcp 65001 | Out-Null

Write-Output ("HOST=" + $env:COMPUTERNAME)
Write-Output ("USER=" + $env:USERNAME)
Write-Output ("WHEN=" + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))

$cli = Get-Command adclaw-cli -ErrorAction SilentlyContinue
if ($cli) {
  Write-Output ("CLI_PATH=" + $cli.Source)
  Write-Output "CLI_VERSION"
  & adclaw-cli --version
} else {
  Write-Output "CLI_MISSING"
  exit 2
}

$dir = 'C:\Users\Administrator\k2_ref_library\v8_3_4_20261125'
Write-Output ("DIR_EXISTS=" + (Test-Path $dir))
if (Test-Path $dir) {
  Get-ChildItem $dir | ForEach-Object { Write-Output ("FILE=" + $_.Name + " BYTES=" + $_.Length + " MTIME=" + $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss')) }
  $file = Join-Path $dir 'k2_ref_library_v8_3_4.html'
  if (Test-Path $file) {
    $sha = (Get-FileHash -Algorithm SHA256 -Path $file).Hash.ToLower()
    $len = (Get-Item $file).Length
    Write-Output ("PC_SHA=" + $sha)
    Write-Output ("PC_BYTES=" + $len)
  } else {
    Write-Output "PC_HTML_MISSING"
  }
}

Write-Output "==== LIST_KEYWORD_v834 ===="
$list834 = & adclaw-cli report list --keyword "v8.3.4" --json
if ($list834 -is [System.Array]) { $list834Text = ($list834 -join [Environment]::NewLine) } else { $list834Text = [string]$list834 }
Write-Output $list834Text
Set-Content -Path (Join-Path $dir 'report_list_v834.json') -Value $list834Text -Encoding utf8 -ErrorAction SilentlyContinue

Write-Output "==== LIST_KEYWORD_CURRENT ===="
$listCur = & adclaw-cli report list --keyword "当前入口" --json
if ($listCur -is [System.Array]) { $listCurText = ($listCur -join [Environment]::NewLine) } else { $listCurText = [string]$listCur }
Write-Output $listCurText
if (Test-Path $dir) {
  Set-Content -Path (Join-Path $dir 'report_list_current.json') -Value $listCurText -Encoding utf8
}

Write-Output "==== CLI_WHERE ===="
Get-Command adclaw-cli | Format-List | Out-String | Write-Output
Write-Output "PROBE_OK"
