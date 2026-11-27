$ErrorActionPreference = 'Continue'
function Get-Sha256([string]$Path) {
  if (-not (Test-Path -LiteralPath $Path)) { return 'MISSING' }
  return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLower()
}
$Mo='C:\Users\Administrator\k2_scn01\v3e_r9_build'
Write-Output ('assembled=' + (Get-Sha256 "$Mo\K2_SCN01_assembled_v3e_r9.blend"))
Write-Output ('modules=' + (Get-Sha256 "$Mo\K2_SCN01_modules_v3e_r9.blend"))
$mcp='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\qa\mcp_calls.jsonl'
Write-Output ('mcp_calls exists=' + (Test-Path -LiteralPath $mcp) + ' sha=' + (Get-Sha256 $mcp) + ' bytes=' + $(if(Test-Path $mcp){(Get-Item $mcp).Length}else{0}))
$csv='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\qa\K2_006A01_g2_collision_per_frame.csv'
Write-Output ('csv exists=' + (Test-Path -LiteralPath $csv) + ' sha=' + (Get-Sha256 $csv))
$ffprobe='C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe'
$mp4='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\out\K2_006A01_g2_L10.mp4'
if (Test-Path $ffprobe) {
  & $ffprobe -v error -select_streams v:0 -show_entries stream=width,height,nb_frames,r_frame_rate,avg_frame_rate,codec_name -show_entries format=duration -of json $mp4
} else {
  Write-Output 'ffprobe MISSING'
}
