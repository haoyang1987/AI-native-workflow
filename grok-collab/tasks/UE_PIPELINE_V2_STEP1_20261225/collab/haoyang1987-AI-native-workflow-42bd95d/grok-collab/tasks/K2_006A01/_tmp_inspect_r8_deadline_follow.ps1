# r8 deadline follow — dump key texts; read only except copying evidence to a dump dir
$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
$Out='C:\Users\Administrator\k2_replica\_r8_deadline_dump'
New-Item -ItemType Directory -Force -Path $Out | Out-Null

Write-Output '=== VALIDATE.out ==='
Get-Content (Join-Path $W 'logs\VALIDATE.out.log') -Raw -ErrorAction SilentlyContinue
Write-Output '=== runner_stdout ==='
Get-Content (Join-Path $W 'logs\runner_stdout.log') -Raw -ErrorAction SilentlyContinue
Write-Output '=== POST.out ==='
Get-Content (Join-Path $W 'logs\POST.out.log') -Raw -ErrorAction SilentlyContinue
Write-Output '=== HEADER ==='
Get-Content (Join-Path $W 'logs\HEADER_G1_FLAIL_r8.txt') -Raw -ErrorAction SilentlyContinue
Write-Output '=== SESSION START ==='
Get-Content (Join-Path $W 'logs\SESSION_G1_FLAIL_r8_START.txt') -Raw -ErrorAction SilentlyContinue
Write-Output '=== DONE FLAG ==='
Get-Content (Join-Path $W 'logs\RUNNER_G1_FLAIL_r8_DONE.flag') -Raw -ErrorAction SilentlyContinue

Write-Output '=== lock pids recheck ==='
foreach ($procId in @(50664, 52900, 41840, 37416, 51304)) {
  $p = Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($p) { Write-Output ("ALIVE name={0} id={1}" -f $p.Name,$p.Id) } else { Write-Output ("DEAD id={0}" -f $procId) }
}

Write-Output '=== G5 script search ==='
Get-ChildItem -LiteralPath $W -Recurse -File -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -match 'run_live_playback|g5_playback' } |
  ForEach-Object { Write-Output ("FOUND {0} {1} sha={2}" -f $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $_.FullName.Substring($W.Length+1), (Get-Sha256 $_.FullName)) }

$files = @(
  'EXIT_G1_FLAIL_r8.json',
  'EXIT_G1_FLAIL_r8.validation.json',
  'ASK_G1_FLAIL_r8.json',
  'STATUS.md',
  'RUNNING.lock',
  'logs\VALIDATE.out.log',
  'logs\runner_stdout.log',
  'logs\POST.out.log',
  'logs\HEADER_G1_FLAIL_r8.txt',
  'logs\SESSION_G1_FLAIL_r8_START.txt',
  'logs\RUNNER_G1_FLAIL_r8_DONE.flag',
  'qa\wall_impact.json',
  'qa\furniture_break.json',
  'qa\K2_006A01_g1_flail_collision_summary.json',
  'qa\K2_006A01_g1_flail_collision_frames.csv',
  'qa\flail_bake.json',
  'qa\flail_setup.json',
  'qa\g5_playback.json',
  'qa\greybox_review.json',
  'qa\camera_vs_ref.json',
  'qa\base_sha_before.json',
  'qa\base_sha_after.json',
  'qa\blender_version.json',
  'qa\hero_wall_mesh_overlap.json',
  'qa\capsule_definition_provenance.json',
  'qa\layout_unfreeze_proposal.json',
  'qa\wall_assembly_identity.json',
  'qa\reference_sha_check.json'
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
