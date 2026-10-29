$ErrorActionPreference = 'Continue'
$root = 'C:\Users\Administrator\koa_18149u01'
foreach ($d in @('analysis\raw','analysis\keyframes','analysis\keyframes_10s','script','scene','greybox','qa','logs','handoff','ref')) {
  New-Item -ItemType Directory -Force -Path (Join-Path $root $d) | Out-Null
}
Write-Host 'dirs ok'

# r8 assembled hash
$ass = 'C:\Users\Administrator\k2_scn01\v3e_build\K2_SCN01_assembled_v3e.blend'
if (Test-Path $ass) {
  $h = Get-FileHash $ass -Algorithm SHA256
  Write-Host ("r8_assembled sha={0} bytes={1}" -f $h.Hash, (Get-Item $ass).Length)
}
$r9 = 'C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend'
if (Test-Path $r9) {
  $h = Get-FileHash $r9 -Algorithm SHA256
  Write-Host ("r9_assembled sha={0} bytes={1}" -f $h.Hash, (Get-Item $r9).Length)
}

# find blender
$cands = @(
  'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe',
  'C:\Program Files\Blender Foundation\Blender 5.1\blender.exe',
  'C:\Program Files\Blender Foundation\Blender 4.5\blender.exe',
  'C:\Program Files\Blender Foundation\Blender 4.4\blender.exe',
  'C:\Program Files\Blender Foundation\Blender 4.3\blender.exe',
  'C:\Program Files\Blender Foundation\Blender 4.2\blender.exe'
)
foreach ($c in $cands) { if (Test-Path $c) { Write-Host ("BLENDER {0}" -f $c) } }
Get-ChildItem 'C:\Program Files\Blender Foundation' -ErrorAction SilentlyContinue | ForEach-Object { Write-Host ("BF {0}" -f $_.FullName) }
Get-ChildItem 'C:\Users\Administrator\AppData\Local\Programs' -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'Blender' } | ForEach-Object { Write-Host ("LOCAL {0}" -f $_.FullName) }
where.exe blender 2>$null | ForEach-Object { Write-Host ("WHERE {0}" -f $_) }

# copy public frames
$srcf = 'C:\Users\Public\K2_ref_videos\frames_18149_10s'
$dstf = Join-Path $root 'ref\frames_18149_10s'
if (Test-Path $srcf) {
  New-Item -ItemType Directory -Force -Path $dstf | Out-Null
  Copy-Item (Join-Path $srcf '*') $dstf -Force
  Write-Host ("copied frames count={0}" -f (Get-ChildItem $dstf).Count)
}

# do NOT touch r9/r8; prepare independent scene base copy of r9 assembled into task dir for reference only
$baseDir = Join-Path $root 'scene\base_r9_readonly'
New-Item -ItemType Directory -Force -Path $baseDir | Out-Null
if (Test-Path $r9) {
  $dst = Join-Path $baseDir 'K2_SCN01_assembled_v3e_r9.blend'
  if (-not (Test-Path $dst)) {
    Copy-Item $r9 $dst
    Write-Host 'copied r9 assembled into task base_r9_readonly'
  } else {
    Write-Host 'base_r9 already present'
  }
  $h = Get-FileHash $dst -Algorithm SHA256
  Write-Host ("task_r9_copy sha={0}" -f $h.Hash)
}

# blender processes only
Get-Process | Where-Object { $_.ProcessName -match 'blender' } | ForEach-Object {
  Write-Host ("BLENDER_PROC pid={0} start={1}" -f $_.Id, $_.StartTime)
}
Write-Host 'SETUP_DONE'
