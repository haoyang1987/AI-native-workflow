# Start 007 L4 r3 only if port 9876 is free, no Blender, and no live 007 L4 r3 lock.
# 006 r11 waiting_ask lock is left untouched and is not treated as a live resource lock.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r3'
if (Test-Path "$W\RUNNING.lock") { Write-Output "LOCK_EXISTS $W\RUNNING.lock - not launching"; exit 1 }
$lis = Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue
if ($lis) {
  $lis | ForEach-Object { Write-Output ('PORT_BUSY state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) }
  exit 3
}
$bl = Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) }; exit 3 }
# Informative only: do not block on 006 waiting_ask, and do not delete that lock.
$r11 = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11\RUNNING.lock'
if (Test-Path $r11) { Write-Output ('NOTE_006_LOCK_LEFT_UNTOUCHED ' + $r11) }
Write-Output 'PORT_FREE_NO_L4_R3_LOCK'
& powershell -NoProfile -ExecutionPolicy Bypass -File 'C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r3\_runner\launch.ps1'
exit $LASTEXITCODE
