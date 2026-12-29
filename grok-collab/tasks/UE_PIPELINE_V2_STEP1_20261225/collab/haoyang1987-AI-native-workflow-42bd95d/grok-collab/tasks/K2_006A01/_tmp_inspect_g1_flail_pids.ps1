$ErrorActionPreference = 'Continue'
Write-Output '=== PROCESS CHECK ==='
foreach ($procId in @(368, 34092, 41964, 38808)) {
  $pr = Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($pr) {
    Write-Output ("ALIVE pid={0} name={1} start={2}" -f $procId, $pr.ProcessName, $pr.StartTime)
  } else {
    Write-Output ("DEAD pid={0}" -f $procId)
  }
}
Write-Output '=== POST.out ==='
Get-Content -LiteralPath 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\logs\POST.out.log' -ErrorAction SilentlyContinue
Write-Output '=== POST.err ==='
Get-Content -LiteralPath 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\logs\POST.err.log' -ErrorAction SilentlyContinue
Write-Output '=== VALIDATE.err ==='
Get-Content -LiteralPath 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\logs\VALIDATE.err.log' -ErrorAction SilentlyContinue
Write-Output '=== VALIDATE.out ==='
Get-Content -LiteralPath 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\logs\VALIDATE.out.log' -ErrorAction SilentlyContinue
Write-Output '=== DONE FLAG ==='
Get-Content -LiteralPath 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\logs\RUNNER_G1_FLAIL_DONE.flag' -ErrorAction SilentlyContinue
Write-Output '=== runner_stdout ==='
Get-Content -LiteralPath 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\logs\runner_stdout.log' -ErrorAction SilentlyContinue
Write-Output '=== validation bak / prev files ==='
Get-ChildItem -LiteralPath 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail' -Force |
  Where-Object { $_.Name -match 'validation|prev_|bak' } |
  Select-Object Name, Length, LastWriteTime |
  Format-Table -AutoSize | Out-String -Width 200
Write-Output '=== qa tree ==='
Get-ChildItem -LiteralPath 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\qa' -Recurse -Force |
  Select-Object FullName, Length, LastWriteTime |
  Format-Table -AutoSize | Out-String -Width 260
Write-Output '=== out tree ==='
Get-ChildItem -LiteralPath 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\out' -Recurse -Force |
  Select-Object FullName, Length, LastWriteTime |
  Format-Table -AutoSize | Out-String -Width 260
Write-Output '=== END ==='
