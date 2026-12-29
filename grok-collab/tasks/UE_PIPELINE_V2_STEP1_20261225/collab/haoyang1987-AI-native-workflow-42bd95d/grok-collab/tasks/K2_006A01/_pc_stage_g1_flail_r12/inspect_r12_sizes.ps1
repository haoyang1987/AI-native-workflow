$ErrorActionPreference='Stop'
$w='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r12'
$exit=Get-Content -LiteralPath (Join-Path $w 'EXIT_G1_FLAIL_r12.json') -Raw -Encoding UTF8 | ConvertFrom-Json
Write-Output ('NOW=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
Write-Output '======= evidence sizes ======='
foreach($e in $exit.evidence){
  $p=$e.path
  if (Test-Path -LiteralPath $p) {
    $i=Get-Item -LiteralPath $p
    '{0,12}  {1}  {2}' -f $i.Length, $i.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $p
  } else {
    'MISSING  ' + $p
  }
}
Write-Output '======= extra official ======='
$extras=@('EXIT_G1_FLAIL_r12.json','EXIT_G1_FLAIL_r12.validation.json','EXIT_G1_FLAIL_r12.runner_gate.json','ASK_G1_FLAIL_r12.json','RUNNING.lock','logs\VALIDATE.out.log','logs\RUNNER_G1_FLAIL_r12_DONE.flag','logs\runner_stdout.log','logs\host_cleanup_r12.json')
foreach($n in $extras){
  $p=Join-Path $w $n
  if (Test-Path -LiteralPath $p) {
    $i=Get-Item -LiteralPath $p
    '{0,12}  {1}  {2}' -f $i.Length, $i.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $p
  } else { 'MISSING  ' + $p }
}
Write-Output '======= process check ======='
$pids=@(52884,32472,52272)
foreach($pid in $pids){
  $pr=Get-Process -Id $pid -ErrorAction SilentlyContinue
  if ($pr) { 'ALIVE pid=' + $pid + ' name=' + $pr.ProcessName } else { 'EXITED pid=' + $pid }
}
Write-Output '======= blender / 9876 ======='
Get-Process blender -ErrorAction SilentlyContinue | Select-Object Id,ProcessName,StartTime | Format-Table -AutoSize | Out-String
netstat -ano | Select-String '9876'
