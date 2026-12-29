$ErrorActionPreference = 'Continue'
Write-Host '=== PC source files ==='
$paths = @(
  'C:\Users\Administrator\koa_18149u01\source\KOA_18149U01.mp4',
  'C:\Users\Public\K2_ref_videos\KOA_18149U01.mp4'
)
foreach ($p in $paths) {
  if (Test-Path $p) {
    $item = Get-Item $p
    $h = Get-FileHash $p -Algorithm SHA256
    Write-Host ("FOUND {0} bytes={1} sha={2}" -f $p, $item.Length, $h.Hash)
  } else {
    Write-Host ("MISSING {0}" -f $p)
  }
}
Write-Host '=== workdir ==='
if (Test-Path 'C:\Users\Administrator\koa_18149u01') {
  Get-ChildItem 'C:\Users\Administrator\koa_18149u01' -Force | ForEach-Object { Write-Host $_.Name }
} else {
  Write-Host 'workdir missing'
}
Write-Host '=== frames ==='
$fd = 'C:\Users\Public\K2_ref_videos\frames_18149_10s'
if (Test-Path $fd) {
  $c = (Get-ChildItem $fd).Count
  Write-Host ("count={0}" -f $c)
  Get-ChildItem $fd | Select-Object -First 10 | ForEach-Object { Write-Host $_.Name }
} else {
  Write-Host 'no frames_18149_10s'
}
Write-Host '=== r9/r8 ==='
foreach ($d in @('C:\Users\Administrator\k2_scn01\v3e_r9_build','C:\Users\Administrator\k2_scn01\v3e_build')) {
  if (Test-Path $d) {
    Write-Host ("EXISTS {0}" -f $d)
    Get-ChildItem $d -Force | Select-Object -First 20 | ForEach-Object { Write-Host $_.Name }
  } else {
    Write-Host ("MISSING {0}" -f $d)
  }
}
Write-Host '=== assembled hash ==='
$ass = 'C:\Users\Administrator\k2_scn01\v3e_build\assembled.blend'
if (Test-Path $ass) {
  $h = Get-FileHash $ass -Algorithm SHA256
  Write-Host ("assembled sha={0} bytes={1}" -f $h.Hash, (Get-Item $ass).Length)
} else {
  Write-Host 'assembled.blend missing; searching'
  Get-ChildItem 'C:\Users\Administrator\k2_scn01\v3e_build' -Recurse -Filter '*.blend' -ErrorAction SilentlyContinue | Select-Object -First 10 FullName,Length | ForEach-Object { Write-Host ("{0} {1}" -f $_.FullName, $_.Length) }
}
Write-Host '=== tools ==='
Get-Command blender -ErrorAction SilentlyContinue | ForEach-Object { Write-Host $_.Source }
where.exe blender 2>$null
where.exe ffmpeg 2>$null
$codex = @(
  'C:\Program Files\WindowsApps\OpenAI.Codex_26.1023.6621.0_x64__2p2nqsd0c76g0\app\resources\codex.exe',
  'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin\08d187884f2330d1\codex.exe'
)
foreach ($c in $codex) {
  if (Test-Path $c) { Write-Host ("CODEX OK {0}" -f $c) } else { Write-Host ("CODEX MISS {0}" -f $c) }
}
Get-ChildItem 'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin' -ErrorAction SilentlyContinue | ForEach-Object { Write-Host $_.FullName }
Write-Host '=== procs ==='
Get-Process | Where-Object { $_.ProcessName -match 'blender|codex|Codex|python' } | ForEach-Object {
  Write-Host ("{0} pid={1} start={2}" -f $_.ProcessName, $_.Id, $_.StartTime)
}
