$ErrorActionPreference='Continue'
$bad=0
Write-Output ("NOW=" + (Get-Date).ToString('yyyy-MM-dd HH:mm:ss.fff') + " Asia/Shanghai")
foreach($id in 48844,46936,51128,50960){
  $p=Get-Process -Id $id -ErrorAction SilentlyContinue
  if($p){ Write-Output ("PID_ALIVE " + $id + " " + $p.ProcessName); $bad=1 } else { Write-Output ("PID_DEAD " + $id) }
}
$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if($busy){ $busy | ForEach-Object { Write-Output ("PORT9876 state=" + $_.State + " pid=" + $_.OwningProcess) }; $bad=1 } else { Write-Output 'PORT9876_FREE' }
$bl=Get-Process -Name blender -ErrorAction SilentlyContinue
if($bl){ $bl | ForEach-Object { Write-Output ("BLENDER pid=" + $_.Id) }; $bad=1 } else { Write-Output 'NO_BLENDER' }
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11'
$Dyn='C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
if(Test-Path "$W\RUNNING.lock"){ Write-Output 'R11_LOCK'; $bad=1 } else { Write-Output 'R11_LOCK_ABSENT' }
if(Test-Path "$Dyn\RUNNING.lock"){ Write-Output 'DYN_LIVE_LOCK'; $bad=1 } else { Write-Output 'DYN_LIVE_LOCK_ABSENT' }
if(Test-Path "$R10\RUNNING.lock"){ Write-Output 'R10_LIVE_LOCK'; $bad=1 } else { Write-Output 'R10_LIVE_LOCK_ABSENT' }
$pre=(Get-FileHash "$W\_mcp\pre.ps1" -Algorithm SHA256).Hash.ToLower()
Write-Output ("PRE_SHA=" + $pre)
if($pre -ne '0bc79927f72a395698aef55e45b8d49b53d0606c0a1b9a5e98bc1f13199052bf'){ $bad=1 }
$r10b=(Get-FileHash "$R10\work\K2_006A01_greybox_g1_flail.blend" -Algorithm SHA256).Hash.ToLower()
Write-Output ("R10_BLEND=" + $r10b)
if($r10b -ne '16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8'){ $bad=1 }
foreach($id in 36204,50288){
  $p=Get-Process -Id $id -ErrorAction SilentlyContinue
  if($p){ Write-Output ("LEFTOVER_ALIVE_UNTOUCHED " + $id + " " + $p.ProcessName) } else { Write-Output ("LEFTOVER_DEAD " + $id) }
}
$hits=0
Get-CimInstance Win32_Process | Where-Object {
  $_.CommandLine -and ($_.CommandLine -match 'run_codex_g1_flail_r11|G1_FLAIL_r11') -and ($_.CommandLine -notmatch '_tmp_')
} | ForEach-Object { Write-Output ("SAME_TASK pid=" + $_.ProcessId + " name=" + $_.Name); $hits=1; $bad=1 }
if(-not $hits){ Write-Output 'NO_SAME_TASK_LIVE' }
if($bad){ Write-Output 'PRELAUNCH2_BLOCK'; exit 2 }
Write-Output 'PRELAUNCH2_OK'
exit 0
