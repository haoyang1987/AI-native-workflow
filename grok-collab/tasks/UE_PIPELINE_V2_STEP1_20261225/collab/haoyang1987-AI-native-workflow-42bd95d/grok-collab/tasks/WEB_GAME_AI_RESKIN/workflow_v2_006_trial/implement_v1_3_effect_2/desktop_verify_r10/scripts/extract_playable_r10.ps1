# Extract official EFFECT_2 zip to a new work copy. Does not write back into the zip. Does not delete files.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-29\006_v1.3_effect_2_desktop_verify_r10'
$cap = Join-Path $base 'capture_r10'
New-Item -ItemType Directory -Force -Path $cap | Out-Null
$runLog = Join-Path $cap 'extract.log'
function L([string]$msg) {
  $line = '[{0}] {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff'), $msg
  Add-Content -LiteralPath $runLog -Value $line -Encoding UTF8
  Write-Host $line
}
$expected = 'de60ea68c820eba1404a0dad21148c20979ac4838a5e70259f85f277d1a6cc7f'
$expectedLen = 6338062
$zip = Join-Path $base '006_v1.3_effect_2_playable.zip'
$work = Join-Path $base 'work'
$play = Join-Path $work '006_v1.3_playable'
L '==== extract_playable_r10 ===='
L ('zip=' + $zip)
if (-not (Test-Path -LiteralPath $zip)) { L 'STOP: zip missing'; 'ZIP_MISSING' | Set-Content (Join-Path $cap 'EXTRACT_RESULT.txt') -Encoding UTF8; exit 11 }
$zh = (Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash.ToLowerInvariant()
$zlen = (Get-Item -LiteralPath $zip).Length
L ('zip_sha256=' + $zh)
L ('zip_length=' + $zlen)
if ($zh -ne $expected -or $zlen -ne $expectedLen) {
  L 'STOP: zip hash or size mismatch; will not extract'
  'ZIP_MISMATCH' | Set-Content (Join-Path $cap 'EXTRACT_RESULT.txt') -Encoding UTF8
  exit 11
}
New-Item -ItemType Directory -Force -Path $work | Out-Null
if (Test-Path -LiteralPath $play) {
  L ('work_copy_already_exists=' + $play)
} else {
  Add-Type -AssemblyName System.IO.Compression.FileSystem
  [System.IO.Compression.ZipFile]::ExtractToDirectory($zip, $work)
  L 'extracted to work'
}
$idx = Join-Path $play 'index.html'
$serve = Join-Path $play 'serve.py'
$startcmd = Join-Path $play 'start.cmd'
L ('work_copy_exists=' + (Test-Path -LiteralPath $play))
L ('index_exists=' + (Test-Path -LiteralPath $idx))
L ('serve_py_exists=' + (Test-Path -LiteralPath $serve))
L ('start_cmd_exists=' + (Test-Path -LiteralPath $startcmd))
# confirm zip unchanged after extract
$zh2 = (Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash.ToLowerInvariant()
$zlen2 = (Get-Item -LiteralPath $zip).Length
L ('zip_sha256_after=' + $zh2)
L ('zip_length_after=' + $zlen2)
if ($zh2 -ne $expected -or $zlen2 -ne $expectedLen) {
  L 'STOP: zip changed after extract'
  'ZIP_CHANGED' | Set-Content (Join-Path $cap 'EXTRACT_RESULT.txt') -Encoding UTF8
  exit 11
}
if (-not (Test-Path -LiteralPath $idx)) {
  L 'STOP: index.html missing after extract'
  'NO_INDEX' | Set-Content (Join-Path $cap 'EXTRACT_RESULT.txt') -Encoding UTF8
  exit 12
}
'EXTRACT_OK' | Set-Content (Join-Path $cap 'EXTRACT_RESULT.txt') -Encoding UTF8
L 'EXTRACT_RESULT=EXTRACT_OK'
L '==== extract end ===='
