$p='C:\Users\Administrator\koa_18149u01\source\KOA_12933A05.mp4'
if (Test-Path $p) {
  $h=Get-FileHash $p -Algorithm SHA256
  Write-Host ('FOUND bytes=' + (Get-Item $p).Length + ' sha=' + $h.Hash)
} else {
  Write-Host 'MISSING 12933 on PC'
  # try copy from Public or staging
  $cands=@(
    'C:\Users\Public\K2_ref_videos\KOA_12933A05.mp4',
    'C:\Users\Administrator\K2_ref_videos_staging\KOA_12933A05.mp4'
  )
  foreach ($c in $cands) {
    if (Test-Path $c) { Write-Host ('ALT ' + $c + ' bytes=' + (Get-Item $c).Length) }
  }
}
