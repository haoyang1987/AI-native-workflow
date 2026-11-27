$ErrorActionPreference='Continue'
$Wg1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
$Wg2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
$Wg3='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3'
$Wl2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expG1='c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3'
$expG2='cc1dc6758047debbaf0f1a4b5b0bf5784d3a7cadb140ea357e223518eb8e0991'
$expG2exit='169591213c57f3169b11e9df77e3efd7a5ef3eeab4b265c0034cf3abf552c767'
$expG2mp4='1b8ad5b70aad47d21e104c292d07461db89392d15869214ab0391c46a27323cb'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
Write-Output ('COMPUTER=' + $env:COMPUTERNAME)
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
foreach ($pair in @(@('G1',$Wg1),@('G2',$Wg2),@('G3',$Wg3),@('L2',$Wl2))) {
  $tag=$pair[0]; $root=$pair[1]
  Write-Output ($tag + '_DIR=' + (Test-Path $root))
  $lock=Join-Path $root 'RUNNING.lock'
  $lock2=Join-Path $root '_runner\RUNNING.lock'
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
$bl = Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER pid={0} start={1} path={2}' -f $_.Id, $_.StartTime.ToString('s'), $_.Path) } } else { Write-Output 'NO_BLENDER_PROCESS' }
Write-Output '=== codex processes (list only, not killed) ==='
Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match 'codex|Codex' } | ForEach-Object { Write-Output ('CODEX pid={0} name={1} start={2}' -f $_.Id, $_.ProcessName, $_.StartTime.ToString('s')) }
Write-Output '=== cmd/powershell (list only) ==='
Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match '^(cmd|powershell|pwsh)$' } | ForEach-Object { Write-Output ('PROC pid={0} name={1} start={2}' -f $_.Id, $_.ProcessName, $_.StartTime.ToString('s')) }
$g1b=Join-Path $Wg1 'work\K2_006A01_greybox_g1.blend'
if (Test-Path $g1b) { $s=Get-Sha256 $g1b; Write-Output ('G1_COPY_SHA=' + $s + ' match=' + ($s -eq $expG1)) } else { Write-Output 'G1_COPY_MISSING' }
$g2b=Join-Path $Wg2 'work\K2_006A01_greybox_g2.blend'
if (Test-Path $g2b) { $s=Get-Sha256 $g2b; Write-Output ('G2_COPY_SHA=' + $s + ' match=' + ($s -eq $expG2) + ' mtime=' + (Get-Item $g2b).LastWriteTime.ToString('s')) } else { Write-Output 'G2_COPY_MISSING' }
$g2e=Join-Path $Wg2 'EXIT_G2.json'
if (Test-Path $g2e) { $s=Get-Sha256 $g2e; Write-Output ('G2_EXIT_SHA=' + $s + ' match=' + ($s -eq $expG2exit)) } else { Write-Output 'G2_EXIT_MISSING' }
$g2m=Join-Path $Wg2 'out\K2_006A01_g2_L10.mp4'
if (Test-Path $g2m) { $s=Get-Sha256 $g2m; Write-Output ('G2_MP4_SHA=' + $s + ' match=' + ($s -eq $expG2mp4)) } else { Write-Output 'G2_MP4_MISSING' }
$assets=Join-Path $Wg2 'work\assets\C18'
Write-Output ('G2_C18_EXISTS=' + (Test-Path $assets))
if (Test-Path $assets) { Get-ChildItem $assets -Recurse -File -ErrorAction SilentlyContinue | Select-Object -First 40 | ForEach-Object { Write-Output ('C18 ' + $_.FullName.Substring($assets.Length) + ' ' + $_.Length) } }
Write-Output '=== G2 ref hashes ==='
$refs = @{
  'ref\1614_3588154883786494088.mp4'='42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671'
  'ref\CREATIVE_breakdown_v0.md'='34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b'
  'ref\K2_006A01_shotlist.json'='a977e47f3eae1e3e5f85d1a76e0820432732c4d971246e6e2592a842e6b56975'
  'ref\layouts\K2_006A01_layout_overview.png'='32ceadd04113ed6f347bde303940ece65ee107712e496f5d4f111b12686d42cf'
  'ref\layouts\K2_006A01_layout_S06_L10.png'='3a8738eb74b2bdeb10432c704f29c085d35c274409d84669c14913bc24544922'
  'ref\layouts\K2_006A01_layout_S07_L11.png'='4d8f66966be418a14083cf573a095bd0541d16bcd760fa2a8770a008e1e43b88'
  'ref\layouts\K2_006A01_layout_S08_L11.png'='5f64b426500b1e2671ae041f91624af911a1b033a735631e32e7105410534333'
  'ref\layouts\K2_006A01_layout_S09_L11.png'='9fe35173732abf064993f376ae6c660a8e2e358fc161caef5666c80c5b89651e'
  'ref\layouts\K2_006A01_route_crossing.json'='3962882588b68ae74947074fa386039c7af6953b9dc69034ad55100ee17abc96'
  'ref\K2_006A01_route_crossing.json'='3962882588b68ae74947074fa386039c7af6953b9dc69034ad55100ee17abc96'
}
foreach ($rel in $refs.Keys) {
  $p = Join-Path $Wg2 $rel
  if (Test-Path $p) { $s=Get-Sha256 $p; Write-Output ('G2REF ' + $rel + ' ' + $s + ' match=' + ($s -eq $refs[$rel])) } else { Write-Output ('G2REF_MISSING ' + $rel) }
}
$ma=Get-Sha256 (Join-Path $M 'K2_SCN01_assembled_v3e_r9.blend')
$mm=Get-Sha256 (Join-Path $M 'K2_SCN01_modules_v3e_r9.blend')
Write-Output ('MOTHER_ASSEMBLED=' + $ma + ' match=' + ($ma -eq $expA))
Write-Output ('MOTHER_MODULES=' + $mm + ' match=' + ($mm -eq $expM))
Write-Output ('BLENDER_EXE=' + (Test-Path 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'))
$cx = Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -Filter 'OpenAI.Codex_*' -ErrorAction SilentlyContinue | Sort-Object Name -Descending | Select-Object -First 1
Write-Output ('CODEX_DIR=' + $cx.FullName)
Write-Output ('VENV=' + (Test-Path 'C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv\Scripts\mcp-for-blender.exe'))
Write-Output ('PYTHON=' + (Test-Path 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'))
Write-Output 'PREFLIGHT_DONE'
