$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11'
$dst=Join-Path $W 'logs\abort_20261117_2126_prescript'
New-Item -ItemType Directory -Force $dst | Out-Null
foreach($n in @('EXIT_G1_FLAIL_r11.json','EXIT_G1_FLAIL_r11.validation.json')){
  $s=Join-Path $W $n
  if(-not (Test-Path $s)){ throw ("MISSING " + $n) }
  Move-Item -LiteralPath $s -Destination (Join-Path $dst $n)
  Write-Output ("MOVED " + $n)
}
$src='C:\Users\Administrator\k2_replica\_g1_flail_r11_stage\pre.ps1'
$dest=Join-Path $W '_mcp\pre.ps1'
$exp='0bc79927f72a395698aef55e45b8d49b53d0606c0a1b9a5e98bc1f13199052bf'
$hs=(Get-FileHash $src -Algorithm SHA256).Hash.ToLower()
if($hs -ne $exp){ throw ("STAGE_PRE_SHA $hs") }
Copy-Item -LiteralPath $src -Destination $dest -Force
$hd=(Get-FileHash $dest -Algorithm SHA256).Hash.ToLower()
if($hd -ne $exp){ throw ("W_PRE_SHA $hd") }
Write-Output ("PRE_INSTALLED " + $hd)
if(Test-Path "$W\RUNNING.lock"){ throw 'LIVE_LOCK' }
if(Test-Path "$W\EXIT_G1_FLAIL_r11.json"){ throw 'EXIT_STILL_PRESENT' }
if(Test-Path "$W\work\K2_006A01_greybox_g1_flail.blend"){ throw 'W_BLEND_PRESENT' }
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
$r10b=(Get-FileHash "$R10\work\K2_006A01_greybox_g1_flail.blend" -Algorithm SHA256).Hash.ToLower()
if($r10b -ne '16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8'){ throw ("R10 $r10b") }
Write-Output 'CLEAN_FOR_RELAUNCH'
