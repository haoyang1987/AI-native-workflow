$ErrorActionPreference = 'Stop'
$root = 'C:\Users\Administrator\slg_intel'
$rd = Join-Path $root 'run_20261120'
$tgz = Join-Path $root 'runner_20261120.tgz'
if (-not (Test-Path -LiteralPath $tgz)) { throw "missing tgz: $tgz" }
if (Test-Path -LiteralPath $rd) {
  $pidFile = Join-Path $rd 'wrapper.pid'
  if (Test-Path -LiteralPath $pidFile) {
    $o = Get-Content -LiteralPath $pidFile
    if (Get-Process -Id $o -ErrorAction SilentlyContinue) { "ALREADY_RUNNING $o"; exit 0 }
  }
  Remove-Item -LiteralPath $rd -Recurse -Force
}
New-Item -ItemType Directory -Path $rd | Out-Null
tar -xf $tgz -C $rd
if (-not (Test-Path -LiteralPath (Join-Path $rd '_start.ps1'))) { throw 'extract failed: _start.ps1 missing' }
function ShaOf([string]$p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() }
$checks = @{
  (Join-Path $rd 'inputs\filter_rules.yaml') = '9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da'
  (Join-Path $rd 'inputs\sources.yaml') = 'a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09'
  (Join-Path $rd 'inputs\video_sources_v1.md') = '90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0'
  (Join-Path $rd 'inputs\video_sources_scan_rules_v1.md') = 'd27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c'
  (Join-Path $rd 'inputs\FORMAT_v3.md') = '65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731'
}
$bad = @()
foreach ($k in $checks.Keys) {
  if (-not (Test-Path -LiteralPath $k)) { $bad += ($k + '=MISSING'); continue }
  $h = ShaOf $k
  if ($h -ne $checks[$k]) { $bad += ($k + '=' + $h) }
}
if ($bad.Count -gt 0) { throw ('SHA_FAIL ' + ($bad -join ' ')) }
Write-Output 'EXTRACT_SHA_OK'
Get-ChildItem -LiteralPath $rd | ForEach-Object { $_.Name + ' ' + $_.Length }
& (Join-Path $rd '_start.ps1')
