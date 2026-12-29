# r11 pid recheck only
$ErrorActionPreference='Continue'
$bad=0
foreach($id in 48844,46936,51128){
  $p=Get-Process -Id $id -ErrorAction SilentlyContinue
  if($p){ Write-Output ("PID_ALIVE " + $id + " " + $p.ProcessName); $bad=1 } else { Write-Output ("PID_DEAD " + $id) }
}
foreach($id in 36204,50288,20640,36816){
  $p=Get-Process -Id $id -ErrorAction SilentlyContinue
  if($p){ Write-Output ("LEFTOVER_ALIVE_UNTOUCHED " + $id + " " + $p.ProcessName) } else { Write-Output ("LEFTOVER_DEAD " + $id) }
}
if($bad){ Write-Output 'PID_RECHECK_BLOCK'; exit 2 }
Write-Output 'PID_RECHECK_OK'
exit 0
