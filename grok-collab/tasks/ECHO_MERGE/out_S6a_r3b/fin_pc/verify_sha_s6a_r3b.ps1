$ErrorActionPreference = 'Stop'
$seg = 'C:\Users\Administrator\echo_s6a_r3b'
$expectedZip = '21b93b5b7b4e6cc6d88507326b8789a0817291a06e01ce7128b23c4a81a20945'
$expectedGate = '3a43a65305f79100ab48856d06ff3fcc30bd11906ecb18e3233e15dc635a90fd'
$expected = @{
  'out_S6a_r3b\shots\s6a_r3b_spell_portrait.png' = '6b58c8882755a2801db5844f46355f3851131c57ae5de790fe1b0a3d6eaaea93'
  'out_S6a_r3b\shots\s6a_r3b_spell_landscape.png' = 'dbea5adf1e2f5f2fead3542028a19c122b0f64e1b26a4b0d38f5199bc414dc4b'
  'out_S6a_r3b\shots\s6a_r3b_dictation_portrait.png' = '1e9c19c699a33e4969b75e6340217c7c120dc44aa6f45374944c906e8b421028'
  'out_S6a_r3b\shots\s6a_r3b_dictation_landscape.png' = '3657ae3e0878b4539ce5a5d3a9fff0ea407558a6d3604d0154a77c8ea9d15735'
  'out_S6a_r3b\src\s6a_r3b_spell_portrait.html' = '76bb78571e8deb2ef577031627d0ace3ef20e983ac0ce386a25af18c8db40dc7'
  'out_S6a_r3b\src\s6a_r3b_spell_landscape.html' = '479811867c309f8e13a146d9ce81994e5e9ec66d345128687d5a32295b325797'
  'out_S6a_r3b\src\s6a_r3b_dictation_portrait.html' = 'c5cb8ba570b0604ec8eec2c7aea42dce574e10d6f85a83d7232b9ef3af6db21a'
  'out_S6a_r3b\src\s6a_r3b_dictation_landscape.html' = '306879d5fd797bb91f5358bf659e79a52cd711a843903a17cad00780e15c9e73'
  'out_S6a_r3b\LAYOUT_S6a_r3b.html' = '191288ae687864551e42e2f314f4edae2b6128a3d85b9b57fdbb5cc6d9756ee3'
  'out_S6a_r3b\layout_spec_S6a_r3b.json' = '984b5511bf96eae47b123d070d9cb222164f4281b8c4033912814d092b518b22'
  'out_S6a_r3b\STATUS_ECHO_MERGE_S6a_r3b.md' = 'e5ab00e24180f37d811aa92e0b5da9cd83825005b4c7c05b1519b6530085d653'
}
Write-Output ('NOW=' + (Get-Date -Format o))
Write-Output ('HOST=' + $env:COMPUTERNAME)
Write-Output ('SEG_EXISTS=' + (Test-Path $seg))
Write-Output '===TOP==='
Get-ChildItem -Force $seg | ForEach-Object { '{0} {1} {2}' -f $_.Mode, $_.Length, $_.Name }
$zip = Join-Path $seg 'box_sync_echo_S6a_r3b.zip'
if (Test-Path $zip) {
  $zsha = (Get-FileHash -Algorithm SHA256 $zip).Hash.ToLower()
  Write-Output ('ZIP_SHA=' + $zsha)
  Write-Output ('ZIP_LEN=' + (Get-Item $zip).Length)
  Write-Output ('ZIP_MATCH=' + ($zsha -eq $expectedZip))
} else {
  Write-Output 'ZIP_SHA=MISSING'
  Write-Output 'ZIP_MATCH=False'
}
$gate = Join-Path $seg 'runner\gate_s6a_r3b.py'
if (Test-Path $gate) {
  $gsha = (Get-FileHash -Algorithm SHA256 $gate).Hash.ToLower()
  Write-Output ('GATE_SHA=' + $gsha)
  Write-Output ('GATE_MATCH=' + ($gsha -eq $expectedGate))
} else {
  Write-Output 'GATE_SHA=MISSING'
  Write-Output 'GATE_MATCH=False'
}
$bad = 0
foreach ($rel in ($expected.Keys | Sort-Object)) {
  $fp = Join-Path $seg $rel
  if (-not (Test-Path $fp)) {
    Write-Output ('MISSING ' + $rel)
    $bad++
    continue
  }
  $sha = (Get-FileHash -Algorithm SHA256 $fp).Hash.ToLower()
  $ok = ($sha -eq $expected[$rel])
  if ($ok) { Write-Output ('OK ' + $rel + ' ' + $sha) }
  else { Write-Output ('MISMATCH ' + $rel + ' got=' + $sha + ' expected=' + $expected[$rel]); $bad++ }
}
Write-Output ('FILE_MISMATCHES=' + $bad)
# list python and chrome
Write-Output ('PY=' + (Get-Command python,python3,py -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source -First 5 | Out-String).Trim())
$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
Write-Output ('CHROME_EXISTS=' + (Test-Path $chrome))
if (Test-Path $chrome) { Write-Output ('CHROME_VER=' + (Get-Item $chrome).VersionInfo.ProductVersion) }
