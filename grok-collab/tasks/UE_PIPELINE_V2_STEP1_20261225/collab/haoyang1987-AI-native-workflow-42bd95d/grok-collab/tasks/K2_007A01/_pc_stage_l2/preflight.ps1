$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path $f) { (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$Wg1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
Write-Output ('COMPUTER=' + $env:COMPUTERNAME)
Write-Output ('W_EXISTS=' + (Test-Path $W))
Write-Output ('W_LOCK=' + (Test-Path "$W\RUNNING.lock"))
if (Test-Path "$W\RUNNING.lock") { Get-Content "$W\RUNNING.lock" -Raw }
Write-Output ('G1_LOCK=' + (Test-Path "$Wg1\RUNNING.lock"))
if (Test-Path "$Wg1\RUNNING.lock") { Get-Content "$Wg1\RUNNING.lock" -Raw }
$g1state = Join-Path $Wg1 '_mcp\state'
if (Test-Path "$g1state\host_ready.json") { Write-Output '=== G1 host_ready ==='; Get-Content "$g1state\host_ready.json" -Raw } else { Write-Output 'G1_NO_host_ready' }
if (Test-Path "$g1state\host_exit.json") { Write-Output '=== G1 host_exit ==='; Get-Content "$g1state\host_exit.json" -Raw } else { Write-Output 'G1_NO_host_exit' }
$tcp = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($tcp) { $tcp | ForEach-Object { 'PORT9876 state=' + $_.State + ' addr=' + $_.LocalAddress + ' pid=' + $_.OwningProcess } } else { 'PORT9876_FREE' }
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
Write-Output ("MOTHER_ASSEMBLED=" + $ma + " match=" + ($ma -eq $expA))
Write-Output ("MOTHER_MODULES=" + $mm + " match=" + ($mm -eq $expM))
$blender='C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
$venv='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv\Scripts\mcp-for-blender.exe'
$py='C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
Write-Output ("BLENDER=" + (Test-Path $blender))
Write-Output ("VENV=" + (Test-Path $venv))
Write-Output ("PYTHON=" + (Test-Path $py))
$codex = Get-ChildItem 'C:\Program Files\WindowsApps\OpenAI.Codex_*' -Directory -ErrorAction SilentlyContinue | Sort-Object Name -Descending | Select-Object -First 1
if ($codex) { Write-Output ("CODEX_DIR=" + $codex.FullName); Write-Output ("CODEX_EXE=" + (Test-Path (Join-Path $codex.FullName 'app\resources\codex.exe'))) } else { Write-Output 'CODEX_MISSING' }
# leftover processes of interest
Get-Process blender,codex -ErrorAction SilentlyContinue | ForEach-Object { $_.ProcessName + ' pid=' + $_.Id + ' start=' + $_.StartTime.ToString('s') }
Write-Output 'PREFLIGHT_DONE'
