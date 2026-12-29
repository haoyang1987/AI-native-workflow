$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
foreach ($d in @('_runner','_mcp','logs','ref','_rules','work','qa','out')) {
  New-Item -ItemType Directory -Force (Join-Path $W $d) | Out-Null
}
Write-Output 'MKDIR_OK'
Get-ChildItem $W -Directory | ForEach-Object { $_.Name }
