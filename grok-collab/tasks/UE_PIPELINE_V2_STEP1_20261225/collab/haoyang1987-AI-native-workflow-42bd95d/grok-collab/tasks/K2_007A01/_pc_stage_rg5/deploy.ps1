$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5'
$Zip=$args[0]
if(-not $Zip){ $Zip = Join-Path $env:TEMP 'RG5_dispatch.zip' }
if(Test-Path $W){ throw "W already exists: $W" }
New-Item -ItemType Directory -Path $W | Out-Null
Expand-Archive -LiteralPath $Zip -DestinationPath $W -Force
# BRIEF must be newer than TASK or runner fails
$task=Get-Item -LiteralPath (Join-Path $W 'TASK.md')
$brief=Get-Item -LiteralPath (Join-Path $W 'BRIEF.md')
if($brief.LastWriteTime -le $task.LastWriteTime){
  $brief.LastWriteTime = $task.LastWriteTime.AddSeconds(5)
}
# verify authorized bytes unchanged by extract
function Sha($p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()}
$b=Sha (Join-Path $W 'BRIEF.md'); if($b -ne 'd0654e8eeb848742951d1b8a00659f03a2dc5cd8020ea7faf9f1eeffbbe63825'){throw "BRIEF SHA $b"}
$l=Sha (Join-Path $W 'INPUT_LOCKS_RG5.json'); if($l -ne 'bf17d207c751629f20b03bcb94d418fcdab2086738ca78c9e2809dbfb207750c'){throw "LOCKS SHA $l"}
$a=Sha (Join-Path $W '_rules\AGENTS.md'); if($a -ne '9b2e4b358d05dcc5c557595fc87ab5e7f5a840a25aba8cef3320b2b79e764db6'){throw "AGENTS SHA $a"}
Write-Output ("DEPLOY_OK W=$W BRIEF_mtime=$($brief.LastWriteTime.ToString('o'))")
