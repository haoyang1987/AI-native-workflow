# Runner PreScript: verify mother, make COPY in W\work, start loopback MCP host (reuses mcp_pilot_r1 venv read-only).
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_layout_r1'; $M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'; $expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
New-Item -ItemType Directory -Force "$W\work","$W\qa","$W\logs","$W\out\K2_006A01","$W\out\K2_007A01" | Out-Null
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
$ca="$W\work\K2_SCN01_assembled_layout_copy.blend"; $cm="$W\work\K2_SCN01_modules_v3e_r9.blend"
if (-not (Test-Path $ca)) { Copy-Item "$M\K2_SCN01_assembled_v3e_r9.blend" $ca }
if (-not (Test-Path $cm)) { Copy-Item "$M\K2_SCN01_modules_v3e_r9.blend" $cm }
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); mother_assembled=$ma; mother_modules=$mm; copy_assembled_path=$ca; copy_assembled_sha_at_start=(Get-Sha256 $ca); copy_modules_path=$cm; copy_modules_sha_at_start=(Get-Sha256 $cm) }
[IO.File]::WriteAllText("$W\qa\runner_input_sha.json", ($o|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK copy=$($o.copy_assembled_sha_at_start)"
$venv='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv'
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) { Write-Output 'VENV_MISSING'; exit 3 }
& powershell -NoProfile -ExecutionPolicy Bypass -File "$W\_mcp\start_host.ps1"
exit $LASTEXITCODE
