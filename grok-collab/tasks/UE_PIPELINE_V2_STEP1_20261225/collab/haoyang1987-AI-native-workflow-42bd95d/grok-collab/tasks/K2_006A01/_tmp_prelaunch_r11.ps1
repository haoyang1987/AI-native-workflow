# r11 pre-launch recheck, ASCII-safe
$ErrorActionPreference='Continue'
$now=(Get-Date).ToString('yyyy-MM-dd HH:mm:ss.fff')
Write-Output ("NOW=" + $now + " Asia/Shanghai")
foreach($pid in 48844,46936,51128){
  $p=Get-Process -Id $pid -ErrorAction SilentlyContinue
  if($p){ Write-Output ("PID_ALIVE " + $pid + " " + $p.ProcessName); $script:bad=1 } else { Write-Output ("PID_DEAD " + $pid) }
}
$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if($busy){ $busy | ForEach-Object { Write-Output ("PORT9876 state=" + $_.State + " pid=" + $_.OwningProcess) }; $script:bad=1 } else { Write-Output 'PORT9876_FREE' }
$bl=Get-Process -Name blender -ErrorAction SilentlyContinue
if($bl){ $bl | ForEach-Object { Write-Output ("BLENDER_RUNNING pid=" + $_.Id) }; $script:bad=1 } else { Write-Output 'NO_BLENDER' }
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
$Dyn='C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726'
if(Test-Path "$W\RUNNING.lock"){ Write-Output 'R11_LOCK_EXISTS'; $script:bad=1 } else { Write-Output 'R11_LOCK_ABSENT' }
if(Test-Path "$Dyn\RUNNING.lock"){ Write-Output 'DYN_LIVE_LOCK'; $script:bad=1 } else { Write-Output 'DYN_LIVE_LOCK_ABSENT' }
if(Test-Path "$R10\RUNNING.lock"){ Write-Output 'R10_LIVE_LOCK'; $script:bad=1 } else { Write-Output 'R10_LIVE_LOCK_ABSENT' }
$r10b=(Get-FileHash "$R10\work\K2_006A01_greybox_g1_flail.blend" -Algorithm SHA256).Hash.ToLower()
Write-Output ("R10_BLEND=" + $r10b)
if($r10b -ne '16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8'){ Write-Output 'R10_BLEND_MISMATCH'; $script:bad=1 }
# leftover desktop codex: report only, do not kill
foreach($pid in 36204,50288,20640,36816){
  $p=Get-Process -Id $pid -ErrorAction SilentlyContinue
  if($p){ Write-Output ("LEFTOVER_ALIVE_UNTOUCHED " + $pid + " " + $p.ProcessName) } else { Write-Output ("LEFTOVER_DEAD " + $pid) }
}
# same-task live: runner/codex with r11 or cache_dynamic in command line, excluding this inspect
$hits=@()
Get-CimInstance Win32_Process | Where-Object {
  $_.CommandLine -and ($_.CommandLine -match 'G1_FLAIL_r11|greybox_g1_flail_r11|cache_dynamic_r1|run_codex_g1_flail_r11') -and ($_.CommandLine -notmatch '_tmp_prelaunch|_tmp_inspect|_tmp_collect|_tmp_verify')
} | ForEach-Object { $hits += ("SAME_TASK pid=" + $_.ProcessId + " name=" + $_.Name); $script:bad=1 }
if($hits){ $hits | ForEach-Object { Write-Output $_ } } else { Write-Output 'NO_SAME_TASK_LIVE' }
if($script:bad){ Write-Output 'PRELAUNCH_BLOCK'; exit 2 }
Write-Output 'PRELAUNCH_OK'
exit 0
