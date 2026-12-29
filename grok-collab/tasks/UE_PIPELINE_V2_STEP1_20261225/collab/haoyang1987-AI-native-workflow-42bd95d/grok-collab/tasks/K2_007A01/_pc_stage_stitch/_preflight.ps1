# Read-only preflight for K2_007A01 STITCH. Do not write, start, or kill anything.
$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
Write-Output ('COMPUTER=' + $env:COMPUTERNAME)
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
$locks = @(
  'C:\Users\Administrator\k2_replica\K2_007A01_stitch\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2\RUNNING.lock'
)
foreach ($p in $locks) {
  if (Test-Path $p) { Write-Output ('LOCK_EXISTS ' + $p); Get-Content $p -Raw } else { Write-Output ('NO_LOCK ' + $p) }
}
$W='C:\Users\Administrator\k2_replica\K2_007A01_stitch'
if (Test-Path $W) {
  $items=@(Get-ChildItem -LiteralPath $W -Force -ErrorAction SilentlyContinue)
  Write-Output ('STITCH_DIR_EXISTS count=' + $items.Count)
} else { Write-Output 'STITCH_DIR_ABSENT' }
$stage='C:\Users\Administrator\k2_replica\_stitch_stage'
if (Test-Path $stage) {
  $items=@(Get-ChildItem -LiteralPath $stage -Force -ErrorAction SilentlyContinue)
  Write-Output ('STAGE_DIR_EXISTS count=' + $items.Count)
} else { Write-Output 'STAGE_DIR_ABSENT' }
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
Write-Output ('mother_assembled=' + (Get-Sha256 ($M + '\K2_SCN01_assembled_v3e_r9.blend')))
Write-Output ('mother_modules=' + (Get-Sha256 ($M + '\K2_SCN01_modules_v3e_r9.blend')))
Write-Output ('rg1_film=' + (Get-Sha256 'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\out\K2_007A01_rg1_S01-S04.mp4'))
Write-Output ('rg2_film=' + (Get-Sha256 'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2\out\K2_007A01_rg2_S05-S06.mp4'))
Write-Output ('rg1_exit=' + (Get-Sha256 'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\EXIT_RG1.json'))
Write-Output ('rg2_exit=' + (Get-Sha256 'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2\EXIT_RG2.json'))
Write-Output ('rg1_work=' + (Get-Sha256 'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\work\K2_007A01_rerender_rg1.blend'))
Write-Output ('rg2_work=' + (Get-Sha256 'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2\work\K2_007A01_rerender_rg2.blend'))
Write-Output ('ref=' + (Get-Sha256 'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\ref\1614_20260917-150825.mp4'))
$cx = Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -Filter 'OpenAI.Codex_*' -ErrorAction SilentlyContinue |
  ForEach-Object { $p = Join-Path $_.FullName 'app\resources\codex.exe'; if (Test-Path $p) { Get-Item $p } } |
  Sort-Object { [version]((($_.FullName -split 'OpenAI.Codex_')[1] -split '_')[0]) } -Descending | Select-Object -First 1
if ($cx) { Write-Output ('CODEX=' + $cx.FullName) } else { Write-Output 'CODEX_MISSING' }
foreach ($t in @(
  'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe',
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe',
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe',
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffplay.exe'
)) { if (Test-Path $t) { Write-Output ('TOOL_OK ' + $t) } else { Write-Output ('TOOL_MISSING ' + $t) } }
Write-Output '=== processes (info only; do not kill) ==='
Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.Name -match '^(blender|ChatGPT|codex|ffmpeg|ffplay)$' } | ForEach-Object {
  Write-Output ('PROC name=' + $_.Name + ' pid=' + $_.Id + ' start=' + $_.StartTime)
}
Write-Output 'PREFLIGHT_DONE'
