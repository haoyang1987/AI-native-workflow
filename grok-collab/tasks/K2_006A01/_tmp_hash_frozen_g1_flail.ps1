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
Write-Output '=== FLAIL WORK BLEND ==='
Hash-IfExists 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\work\K2_006A01_greybox_g1_flail.blend'
Write-Output '=== WORK DIR ==='
Get-ChildItem -LiteralPath 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\work' -Force | Select-Object Name, Length, LastWriteTime | Format-Table -AutoSize | Out-String -Width 220
Write-Output '=== G1_PHYS ORIGINAL BLEND ==='
Hash-IfExists 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\work\K2_006A01_greybox_g1_phys.blend'
Write-Output '=== G5 SCRIPT IN W ==='
$g5cands = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\qa\g5_playback\run_live_playback.py',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\_runner\run_live_playback.py',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\work\run_live_playback.py'
)
Get-ChildItem -LiteralPath 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail' -Recurse -Filter 'run_live_playback.py' -ErrorAction SilentlyContinue | ForEach-Object {
  Hash-IfExists $_.FullName
  $hits = Select-String -LiteralPath $_.FullName -Pattern 'autoexit' -SimpleMatch
  if ($hits) {
    $hits | ForEach-Object { Write-Output ("AUTOEXIT_HIT {0}:{1}:{2}" -f $_.Path, $_.LineNumber, $_.Line.Trim()) }
  } else {
    Write-Output ("AUTOEXIT_NONE {0}" -f $_.FullName)
  }
}
Write-Output '=== G5 PLAYBACK DIR ==='
$g5dir = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\qa\g5_playback'
Write-Output ("dir_exists={0}" -f (Test-Path -LiteralPath $g5dir))
if (Test-Path -LiteralPath $g5dir) {
  Get-ChildItem -LiteralPath $g5dir -Force | Select-Object Name, Length, LastWriteTime | Format-Table -AutoSize | Out-String -Width 200
}
Write-Output '=== start/end png ==='
Hash-IfExists 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\qa\g5_playback\start.png'
Hash-IfExists 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\qa\g5_playback\end.png'
Write-Output '=== MOTHER CANDIDATES ==='
$roots = @(
  'C:\Users\Administrator\k2_scn01\v3e_r9_build',
  'C:\Users\Administrator\k2_scn01'
)
foreach ($r in $roots) {
  if (Test-Path -LiteralPath $r) {
    Write-Output ("ROOT {0}" -f $r)
    Get-ChildItem -LiteralPath $r -Force | Select-Object Name, Length, LastWriteTime | Format-Table -AutoSize | Out-String -Width 220
  }
}
Write-Output '=== END ==='
