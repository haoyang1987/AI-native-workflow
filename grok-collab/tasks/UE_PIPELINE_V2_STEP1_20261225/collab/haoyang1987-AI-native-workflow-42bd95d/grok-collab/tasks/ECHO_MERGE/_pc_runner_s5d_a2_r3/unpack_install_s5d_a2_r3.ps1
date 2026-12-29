$ErrorActionPreference = 'Stop'
function ShaOf([string]$p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() }
$zip = 'C:\Users\Administrator\_runner_exec\_payload_echo_S5d_A2_r3.zip'
$dest = 'C:\Users\Administrator\_runner_exec\echo_S5d_A2_r3_payload'
$expect = 'ea39ad0369e7bbd07782e5e6adb3e84e29d9bfc2f06bcb623c4d77288f860700'
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
$h = ShaOf $zip
Write-Output ("PAYLOAD_ZIP " + $h)
if ($h -ne $expect) { Write-Output 'UNPACK_FAIL zip_sha'; exit 1 }
if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
New-Item -ItemType Directory -Force $dest | Out-Null
Expand-Archive -LiteralPath $zip -DestinationPath $dest -Force
Write-Output 'UNPACK_OK'
# run install
powershell -NoProfile -ExecutionPolicy Bypass -File "$dest\install_s5d_a2_r3.ps1"
if ($LASTEXITCODE -ne 0) { Write-Output 'INSTALL_FAIL'; exit 1 }
# confirm r2 zip untouched
$r2 = ShaOf 'C:\Users\Administrator\echo_s5d_a2_r2\box_sync_echo_S5d_A2_r2.zip'
Write-Output ("R2_ZIP " + $r2)
if ($r2 -ne '6ec5fa3cac5996c88679d38c2e58ee69e17f69905edd99388802378de3099d09') { Write-Output 'UNPACK_FAIL r2_zip_changed'; exit 1 }
Write-Output 'UNPACK_INSTALL_OK'
