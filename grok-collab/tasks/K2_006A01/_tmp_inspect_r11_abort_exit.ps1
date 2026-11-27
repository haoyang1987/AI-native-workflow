$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11'
Write-Output '=== EXIT ==='
if(Test-Path "$W\EXIT_G1_FLAIL_r11.json"){
  $i=Get-Item "$W\EXIT_G1_FLAIL_r11.json"
  $h=(Get-FileHash $i.FullName -Algorithm SHA256).Hash.ToLower()
  Write-Output ("EXIT size=" + $i.Length + " sha=" + $h + " mtime=" + $i.LastWriteTime.ToString('s'))
  Get-Content $i.FullName -Raw
}
Write-Output '=== VAL ==='
$v="$W\EXIT_G1_FLAIL_r11.validation.json"
if(Test-Path $v){
  $i=Get-Item $v
  $h=(Get-FileHash $i.FullName -Algorithm SHA256).Hash.ToLower()
  Write-Output ("VAL size=" + $i.Length + " sha=" + $h + " mtime=" + $i.LastWriteTime.ToString('s'))
  Get-Content $v -Raw
}
Write-Output '=== ASK/STATUS/lock ==='
foreach($n in @('ASK_G1_FLAIL_r11.json','STATUS.md','RUNNING.lock','work\K2_006A01_greybox_g1_flail.blend')){
  $p=Join-Path $W $n
  if(Test-Path $p){ $i=Get-Item $p; Write-Output ("PRESENT " + $n + " " + $i.Length + " " + $i.LastWriteTime.ToString('s')) } else { Write-Output ("ABSENT " + $n) }
}
Write-Output '=== W root files ==='
Get-ChildItem $W -File | ForEach-Object { Write-Output ($_.Name + " " + $_.Length + " " + $_.LastWriteTime.ToString('s')) }
