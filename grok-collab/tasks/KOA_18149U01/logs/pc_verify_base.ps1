$ErrorActionPreference='Continue'
$files=@(
  @{Path='C:\Users\Administrator\koa_18149u01\base\K2_SCN01_assembled_v3e_r9.blend'; Expect='DD325ECD673F4404AC8D58695F8DEBDCDC03703E4FC4253FE68CECA817DFD13B'},
  @{Path='C:\Users\Administrator\koa_18149u01\base\K2_SCN01_modules_v3e_r9.blend'; Expect='17E241179EF0CD9B2159E9E69E403F71504FA2DCD8AA0C8245082CE009A5D399'}
)
foreach($f in $files){
  if(-not (Test-Path $f.Path)){ Write-Host ('MISSING '+$f.Path); continue }
  $h=(Get-FileHash $f.Path -Algorithm SHA256).Hash
  $ok = ($h -eq $f.Expect)
  Write-Host (('OK='+$ok)+' sha='+$h+' file='+$f.Path+' bytes='+(Get-Item $f.Path).Length)
}
# ensure track2 dirs
foreach($d in @('track2\greybox_A','track2\greybox_B','track2\qa','track2\scene','logs')){
  New-Item -ItemType Directory -Force -Path ('C:\Users\Administrator\koa_18149u01\'+$d) | Out-Null
}
Write-Host 'DIRS_OK'
