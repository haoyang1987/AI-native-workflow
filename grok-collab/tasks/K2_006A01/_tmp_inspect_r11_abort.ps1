# inspect r11 abort
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
Write-Output ("NOW=" + (Get-Date).ToString('yyyy-MM-dd HH:mm:ss.fff'))
$p=Get-Process -Id 50960 -ErrorAction SilentlyContinue
if($p){ Write-Output ("RUNNER_ALIVE 50960 " + $p.ProcessName) } else { Write-Output 'RUNNER_50960_DEAD' }
$bl=Get-Process -Name blender -ErrorAction SilentlyContinue
if($bl){ $bl | ForEach-Object { Write-Output ("BLENDER pid=" + $_.Id) } } else { Write-Output 'NO_BLENDER' }
$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if($busy){ $busy | ForEach-Object { Write-Output ("PORT9876 state=" + $_.State + " pid=" + $_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }
if(Test-Path "$W\RUNNING.lock"){ Write-Output '=== LOCK ==='; Get-Content "$W\RUNNING.lock" -Raw } else { Write-Output 'NO_W_LOCK' }
Get-ChildItem "$W" -Filter 'RUNNING.lock*' | ForEach-Object { Write-Output ("LOCKFILE " + $_.FullName + " " + $_.Length) }
Write-Output '=== PRE.out ==='
if(Test-Path "$W\logs\PRE.out.log"){ Get-Content "$W\logs\PRE.out.log" -Raw }
Write-Output '=== PRE.err ==='
if(Test-Path "$W\logs\PRE.err.log"){ Get-Content "$W\logs\PRE.err.log" -Raw }
Write-Output '=== runner_stdout ==='
if(Test-Path "$W\logs\runner_stdout.log"){ Get-Content "$W\logs\runner_stdout.log" -Raw }
Write-Output '=== logs dir ==='
Get-ChildItem "$W\logs" | ForEach-Object { Write-Output ($_.Name + " " + $_.Length + " " + $_.LastWriteTime.ToString('s')) }
$r10b=(Get-FileHash "$R10\work\K2_006A01_greybox_g1_flail.blend" -Algorithm SHA256).Hash.ToLower()
Write-Output ("R10_BLEND=" + $r10b)
if(Test-Path "$W\work\K2_006A01_greybox_g1_flail.blend"){ Write-Output 'W_BLEND_PRESENT' } else { Write-Output 'W_BLEND_ABSENT' }
# leftovers
foreach($id in 36204,50288){
  $q=Get-Process -Id $id -ErrorAction SilentlyContinue
  if($q){ Write-Output ("LEFTOVER_ALIVE_UNTOUCHED " + $id) } else { Write-Output ("LEFTOVER_DEAD " + $id) }
}
