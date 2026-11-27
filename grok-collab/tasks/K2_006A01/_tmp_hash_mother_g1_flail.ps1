$ErrorActionPreference = 'Continue'
function Hash-IfExists($p) {
  if (Test-Path -LiteralPath $p) {
    $i = Get-Item -LiteralPath $p
    $h = (Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash.ToLower()
    Write-Output ("EXISTS size={0} mtime={1} sha256={2} path={3}" -f $i.Length, $i.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $h, $p)
  } else {
    Write-Output ("MISSING path={0}" -f $p)
  }
}
Write-Output '=== MOTHER ==='
Hash-IfExists 'C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend'
Hash-IfExists 'C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_modules_v3e_r9.blend'
Write-Output '=== FLAIL WORK MODULES COPY ==='
Hash-IfExists 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\work\K2_SCN01_modules_v3e_r9.blend'
Write-Output '=== G1_PHYS TREE UNTOUCHED SAMPLE ==='
Hash-IfExists 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\EXIT_G1_PHYS.json'
Hash-IfExists 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\out\K2_006A01_g1_phys_L7.mp4'
Write-Output '=== END ==='
