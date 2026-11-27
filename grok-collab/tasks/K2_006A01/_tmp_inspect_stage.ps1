$ErrorActionPreference='Continue'
$dirs = @(
  'C:\Users\Administrator\k2_replica\_stitch_stage',
  'C:\Users\Administrator\k2_replica\_stitch_phys_stage',
  'C:\Users\Administrator\k2_replica\_g3_phys_g5_stage',
  'C:\Users\Administrator\k2_replica\K2_006A01_stitch'
)
foreach ($d in $dirs) {
  Write-Output ("=== " + $d + " ===")
  if (Test-Path $d) {
    Get-ChildItem -LiteralPath $d -Force | ForEach-Object {
      Write-Output ("  " + $_.Name + " size=" + $_.Length + " mtime=" + $_.LastWriteTime.ToString('s'))
    }
  } else { Write-Output 'ABSENT' }
}
# ffmpeg tools
foreach ($t in @(
  'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe',
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe',
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe',
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffplay.exe'
)) { if (Test-Path $t) { Write-Output ('TOOL_OK ' + $t) } else { Write-Output ('TOOL_MISSING ' + $t) } }
# blend paths
$blends = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\work\K2_006A01_greybox_g1_phys.blend',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys\work\K2_006A01_greybox_g2_phys.blend',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\work\K2_006A01_greybox_g3_phys.blend'
)
# try find blends
Write-Output '=== blends ==='
Get-ChildItem 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys' -Recurse -Filter '*.blend' -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ($_.FullName + ' size=' + $_.Length) }
Get-ChildItem 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys' -Recurse -Filter '*.blend' -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ($_.FullName + ' size=' + $_.Length) }
Get-ChildItem 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys' -Recurse -Filter '*.blend' -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ($_.FullName + ' size=' + $_.Length) }
Write-Output '=== EXIT files ==='
Get-ChildItem 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys' -Filter 'EXIT*.json' -ErrorAction SilentlyContinue | ForEach-Object { Write-Output $_.FullName }
Get-ChildItem 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys' -Filter 'EXIT*.json' -ErrorAction SilentlyContinue | ForEach-Object { Write-Output $_.FullName }
Get-ChildItem 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys' -Filter 'EXIT*.json' -ErrorAction SilentlyContinue | ForEach-Object { Write-Output $_.FullName }
Write-Output 'DONE'
