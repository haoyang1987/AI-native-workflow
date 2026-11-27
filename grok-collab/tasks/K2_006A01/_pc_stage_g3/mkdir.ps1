$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3'
foreach ($p in @(
  "$W\_runner","$W\_mcp\state","$W\_rules","$W\ref\layouts","$W\logs","$W\work","$W\qa","$W\out\compare"
)) { New-Item -ItemType Directory -Force -Path $p | Out-Null }
Write-Output 'MKDIR_OK'
