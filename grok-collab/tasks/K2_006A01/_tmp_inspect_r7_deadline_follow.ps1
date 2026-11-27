# r7 deadline follow — dump key texts, find playback script and top views; read only
$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7'
$Out='C:\Users\Administrator\k2_replica\_r7_deadline_dump'
New-Item -ItemType Directory -Force -Path $Out | Out-Null

Write-Output '=== FIND playback / top / collision csv ==='
Get-ChildItem -LiteralPath $W -Recurse -File -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -match 'run_live_playback|top_|overview|collision|sidebyside|greybox_review|ffprobe|ffplay' } |
  ForEach-Object { Write-Output ("FOUND {0} {1} sha={2}" -f $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $_.FullName.Substring($W.Length+1), (Get-Sha256 $_.FullName)) }

Write-Output '=== VALIDATE.out ==='
Get-Content (Join-Path $W 'logs\VALIDATE.out.log') -Raw -ErrorAction SilentlyContinue
Write-Output '=== runner_stdout ==='
Get-Content (Join-Path $W 'logs\runner_stdout.log') -Raw -ErrorAction SilentlyContinue
Write-Output '=== POST.out ==='
Get-Content (Join-Path $W 'logs\POST.out.log') -Raw -ErrorAction SilentlyContinue
Write-Output '=== HEADER ==='
Get-Content (Join-Path $W 'logs\HEADER_G1_FLAIL_r7.txt') -Raw -ErrorAction SilentlyContinue
Write-Output '=== SESSION START ==='
Get-Content (Join-Path $W 'logs\SESSION_G1_FLAIL_r7_START.txt') -Raw -ErrorAction SilentlyContinue
Write-Output '=== DONE FLAG ==='
Get-Content (Join-Path $W 'logs\RUNNER_G1_FLAIL_r7_DONE.flag') -Raw -ErrorAction SilentlyContinue

# copy key files to dump dir
$files = @(
  'EXIT_G1_FLAIL_r7.json',
  'EXIT_G1_FLAIL_r7.validation.json',
  'EXIT_G1_FLAIL_r7.json.bak_20261116_174852',
  'STATUS.md',
  'logs\VALIDATE.out.log',
  'logs\runner_stdout.log',
  'qa\wall_impact.json',
  'qa\furniture_break.json',
  'qa\K2_006A01_g1_flail_collision_summary.json',
  'qa\flail_bake.json',
  'qa\flail_setup.json',
  'qa\g5_playback.json',
  'qa\g5_playback\result.json',
  'qa\greybox_review.json',
  'qa\camera_vs_ref.json',
  'qa\ffprobe.json',
  'qa\base_sha_before.json',
  'qa\base_sha_after.json',
  'qa\blender_version.json',
  'qa\g5_first_attempt_failure.json',
  'qa\hero_wall_mesh_overlap.json'
)
foreach ($f in $files) {
  $src = Join-Path $W $f
  if (Test-Path -LiteralPath $src) {
    $dest = Join-Path $Out ($f -replace '[\\/]', '_')
    Copy-Item -LiteralPath $src -Destination $dest -Force
    Write-Output ("COPIED {0} -> {1} sha={2}" -f $f, $dest, (Get-Sha256 $src))
  } else {
    Write-Output ("MISSING {0}" -f $f)
  }
}

Write-Output '=== DONE ==='
