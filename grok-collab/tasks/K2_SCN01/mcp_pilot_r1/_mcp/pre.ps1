# Runner PreScript (runs after RUNNING.lock is written): verify mother, make COPY, venv, start loopback host.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_scn01\mcp_pilot_r1'; $M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'; $expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
New-Item -ItemType Directory -Force "$W\work","$W\qa","$W\logs" | Out-Null
function H($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma=H "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=H "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
$ca="$W\work\K2_SCN01_assembled_v3e_r9_mcp_copy.blend"; $cm="$W\work\K2_SCN01_modules_v3e_r9.blend"
if (-not (Test-Path $ca)) { Copy-Item "$M\K2_SCN01_assembled_v3e_r9.blend" $ca }
if (-not (Test-Path $cm)) { Copy-Item "$M\K2_SCN01_modules_v3e_r9.blend" $cm }
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); mother_assembled=$ma; mother_modules=$mm; copy_assembled_path=$ca; copy_assembled_sha_at_start=(H $ca); copy_modules_path=$cm; copy_modules_sha_at_start=(H $cm) }
[IO.File]::WriteAllText("$W\qa\pilot_input_sha.json", ($o|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
$snap = foreach($d in @($M,'C:\Users\Administrator\k2_scn01\v3e_r9_corridor_r1')){ Get-ChildItem $d -Recurse -File | ? { $_.FullName -notmatch '\\walk_frames\\' } | % { [ordered]@{ path=$_.FullName; bytes=$_.Length; mtime=$_.LastWriteTime.ToString('s') } } }
[IO.File]::WriteAllText("$W\qa\readonly_snapshot_before.json", (@($snap)|ConvertTo-Json -Depth 3), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK copy=$($o.copy_assembled_sha_at_start)"
$py='C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$venv="$W\_mcp\venv"
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) {
  & $py -m venv $venv *> "$W\logs\mcp_venv.log"
  & "$venv\Scripts\python.exe" -m pip install --disable-pip-version-check "mcp-for-blender==2.2.6" *>> "$W\logs\mcp_venv.log"
}
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) { Write-Output 'VENV_FAIL see logs\mcp_venv.log'; exit 3 }
& "$venv\Scripts\python.exe" -m pip freeze --disable-pip-version-check | Set-Content "$W\qa\mcp_pip_freeze.txt" -Encoding UTF8
$addon="$venv\Lib\site-packages\blender_mcp\bundled\addon.py"
if (-not (Test-Path $addon)) { Write-Output "ADDON_MISSING $addon"; exit 3 }
Write-Output ("ADDON sha=" + (H $addon))
& powershell -NoProfile -ExecutionPolicy Bypass -File "$W\_mcp\start_host.ps1"
exit $LASTEXITCODE
