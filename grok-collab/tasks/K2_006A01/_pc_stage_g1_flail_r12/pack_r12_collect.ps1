$ErrorActionPreference='Stop'
$w='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r12'
$zip='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r12_collect.zip'
$stage=Join-Path $env:TEMP 'k2_006_r12_collect_stage'
if (Test-Path -LiteralPath $stage) { Remove-Item -LiteralPath $stage -Recurse -Force }
New-Item -ItemType Directory -Path $stage | Out-Null
$exit=Get-Content -LiteralPath (Join-Path $w 'EXIT_G1_FLAIL_r12.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$copied=0
foreach($e in $exit.evidence){
  $src=$e.path
  if (-not (Test-Path -LiteralPath $src)) { throw "MISSING $src" }
  $rel=$src.Substring($w.Length).TrimStart('\')
  $dest=Join-Path $stage $rel
  $destDir=Split-Path -Parent $dest
  if (-not (Test-Path -LiteralPath $destDir)) { New-Item -ItemType Directory -Path $destDir -Force | Out-Null }
  Copy-Item -LiteralPath $src -Destination $dest -Force
  $copied++
}
$extras=@(
  'EXIT_G1_FLAIL_r12.json',
  'EXIT_G1_FLAIL_r12.validation.json',
  'EXIT_G1_FLAIL_r12.runner_gate.json',
  'ASK_G1_FLAIL_r12.json',
  'RUNNING.lock',
  'logs\VALIDATE.out.log',
  'logs\VALIDATE.err.log',
  'logs\RUNNER_G1_FLAIL_r12_DONE.flag',
  'logs\runner_stdout.log',
  'logs\host_cleanup_r12.json',
  'logs\HEADER_G1_FLAIL_r12.txt'
)
foreach($n in $extras){
  $src=Join-Path $w $n
  if (-not (Test-Path -LiteralPath $src)) { throw "MISSING $src" }
  $dest=Join-Path $stage $n
  $destDir=Split-Path -Parent $dest
  if (-not (Test-Path -LiteralPath $destDir)) { New-Item -ItemType Directory -Path $destDir -Force | Out-Null }
  Copy-Item -LiteralPath $src -Destination $dest -Force
  $copied++
}
if (Test-Path -LiteralPath $zip) { Remove-Item -LiteralPath $zip -Force }
Push-Location $stage
try {
  & tar.exe -a -c -f $zip *
  if ($LASTEXITCODE -ne 0) { throw "tar failed $LASTEXITCODE" }
} finally { Pop-Location }
$z=Get-Item -LiteralPath $zip
Write-Output ('COPIED=' + $copied)
Write-Output ('ZIP_BYTES=' + $z.Length)
Write-Output ('ZIP_PATH=' + $z.FullName)
Write-Output '======= process check ======='
foreach($procId in 52884,32472,52272){
  $pr=Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($pr) { Write-Output ('ALIVE id=' + $procId + ' name=' + $pr.ProcessName) } else { Write-Output ('EXITED id=' + $procId) }
}
$bl=@(Get-Process blender -ErrorAction SilentlyContinue)
if ($bl.Count -eq 0) { Write-Output 'NO_BLENDER' } else { $bl | ForEach-Object { Write-Output ('BLENDER id=' + $_.Id + ' start=' + $_.StartTime) } }
$n=netstat -ano | Select-String '9876'
if ($n) { $n | ForEach-Object { Write-Output $_.Line } } else { Write-Output 'PORT_9876_FREE' }
