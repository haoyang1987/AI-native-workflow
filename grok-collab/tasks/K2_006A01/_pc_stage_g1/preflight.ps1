$ErrorActionPreference='Continue'
$Wold='C:\Users\Administrator\k2_replica\K2_006A01_layout_r1'
$Wnew='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
Write-Output ('COMPUTER=' + $env:COMPUTERNAME)
Write-Output ('NEW_DIR_EXISTS=' + (Test-Path $Wnew))
if (Test-Path $Wnew) {
  if (Test-Path (Join-Path $Wnew 'RUNNING.lock')) { Write-Output 'NEW_LOCK_PRESENT'; Get-Content (Join-Path $Wnew 'RUNNING.lock') -Raw } else { Write-Output 'NO_NEW_LOCK' }
}
Write-Output ('OLD_LOCK=' + (Test-Path (Join-Path $Wold 'RUNNING.lock')))
$ready=Join-Path $Wold '_mcp\state\host_ready.json'
$exitf=Join-Path $Wold '_mcp\state\host_exit.json'
if (Test-Path $ready) { Write-Output 'OLD_HOST_READY'; Get-Content $ready -Raw }
if (Test-Path $exitf) { Write-Output 'OLD_HOST_EXIT'; Get-Content $exitf -Raw }
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }
$ma=(Get-FileHash (Join-Path $M 'K2_SCN01_assembled_v3e_r9.blend') -Algorithm SHA256).Hash.ToLower()
$mm=(Get-FileHash (Join-Path $M 'K2_SCN01_modules_v3e_r9.blend') -Algorithm SHA256).Hash.ToLower()
Write-Output ('MOTHER_ASSEMBLED=' + $ma + ' match=' + ($ma -eq $expA))
Write-Output ('MOTHER_MODULES=' + $mm + ' match=' + ($mm -eq $expM))
Write-Output ('BLENDER=' + (Test-Path 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'))
$cx = Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -Filter 'OpenAI.Codex_*' -ErrorAction SilentlyContinue | Sort-Object Name -Descending | Select-Object -First 1
Write-Output ('CODEX_DIR=' + $cx.FullName)
Write-Output ('VENV=' + (Test-Path 'C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv\Scripts\mcp-for-blender.exe'))
Write-Output ('PYTHON=' + (Test-Path 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'))
Write-Output 'PREFLIGHT_DONE'
