$ErrorActionPreference='Continue'
$Wg1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
$Wg2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
$Wl2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expG1='c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3'
Write-Output ('COMPUTER=' + $env:COMPUTERNAME)
Write-Output ('G2_DIR_EXISTS=' + (Test-Path $Wg2))
foreach ($pair in @(@('G1',$Wg1),@('G2',$Wg2),@('L2',$Wl2))) {
  $tag=$pair[0]; $root=$pair[1]
  $lock=Join-Path $root 'RUNNING.lock'
  $lock2=Join-Path $root '_runner\RUNNING.lock'
  Write-Output ($tag + '_DIR=' + (Test-Path $root))
  if (Test-Path $lock) { Write-Output ($tag + '_LOCK_PRESENT'); Get-Content $lock -Raw } else { Write-Output ($tag + '_NO_LOCK') }
  if (Test-Path $lock2) { Write-Output ($tag + '_RUNNER_LOCK_PRESENT'); Get-Content $lock2 -Raw } else { Write-Output ($tag + '_NO_RUNNER_LOCK') }
  $ready=Join-Path $root '_mcp\state\host_ready.json'
  $exitf=Join-Path $root '_mcp\state\host_exit.json'
  if (Test-Path $ready) { Write-Output ($tag + '_HOST_READY'); Get-Content $ready -Raw }
  if (Test-Path $exitf) { Write-Output ($tag + '_HOST_EXIT'); Get-Content $exitf -Raw }
}
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }
Write-Output '=== blender processes (list only, not killed) ==='
Get-Process -Name blender -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ('BLENDER pid={0} start={1} path={2}' -f $_.Id, $_.StartTime.ToString('s'), $_.Path) }
if (-not (Get-Process -Name blender -ErrorAction SilentlyContinue)) { Write-Output 'NO_BLENDER_PROCESS' }
Write-Output '=== codex processes (list only, not killed) ==='
Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match 'codex|Codex' } | ForEach-Object { Write-Output ('CODEX pid={0} name={1} start={2}' -f $_.Id, $_.ProcessName, $_.StartTime.ToString('s')) }
Write-Output '=== echo-ish / other notable (list only) ==='
Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match 'echo|node|python|pwsh|powershell' } | Select-Object -First 40 | ForEach-Object { Write-Output ('PROC pid={0} name={1} start={2}' -f $_.Id, $_.ProcessName, $_.StartTime.ToString('s')) }
$g1b=Join-Path $Wg1 'work\K2_006A01_greybox_g1.blend'
if (Test-Path $g1b) {
  $g1sha=(Get-FileHash $g1b -Algorithm SHA256).Hash.ToLower()
  Write-Output ('G1_COPY_SHA=' + $g1sha + ' match=' + ($g1sha -eq $expG1))
} else { Write-Output 'G1_COPY_MISSING' }
$assets=Join-Path $Wg1 'work\assets\C18'
Write-Output ('G1_C18_EXISTS=' + (Test-Path $assets))
if (Test-Path $assets) { Get-ChildItem $assets -Recurse -File -ErrorAction SilentlyContinue | Select-Object -First 30 | ForEach-Object { Write-Output ('C18 ' + $_.FullName.Substring($assets.Length) + ' ' + $_.Length) } }
$ma=(Get-FileHash (Join-Path $M 'K2_SCN01_assembled_v3e_r9.blend') -Algorithm SHA256).Hash.ToLower()
$mm=(Get-FileHash (Join-Path $M 'K2_SCN01_modules_v3e_r9.blend') -Algorithm SHA256).Hash.ToLower()
Write-Output ('MOTHER_ASSEMBLED=' + $ma + ' match=' + ($ma -eq $expA))
Write-Output ('MOTHER_MODULES=' + $mm + ' match=' + ($mm -eq $expM))
Write-Output ('BLENDER_EXE=' + (Test-Path 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'))
$cx = Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -Filter 'OpenAI.Codex_*' -ErrorAction SilentlyContinue | Sort-Object Name -Descending | Select-Object -First 1
Write-Output ('CODEX_DIR=' + $cx.FullName)
Write-Output ('VENV=' + (Test-Path 'C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv\Scripts\mcp-for-blender.exe'))
Write-Output ('PYTHON=' + (Test-Path 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'))
Write-Output 'PREFLIGHT_DONE'
