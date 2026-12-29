$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726'
$bak=Join-Path $W 'logs\abort_20261117_1734_prescript'
New-Item -ItemType Directory -Force $bak | Out-Null
if (Test-Path "$W\RUNNING.lock") { Write-Output 'LIVE_LOCK_STILL_PRESENT'; exit 2 }
# preserve abort evidence; do not leave DONE/validation in the live root for the new try
$moves=@(
  "$W\logs\RUNNER_CACHE_DYNAMIC_r1_DONE.flag",
  "$W\EXIT_CACHE_DYNAMIC_r1.validation.json",
  "$W\logs\PRE.out.log",
  "$W\logs\PRE.err.log",
  "$W\logs\VALIDATE.out.log",
  "$W\logs\VALIDATE.err.log",
  "$W\logs\POST.out.log",
  "$W\logs\POST.err.log",
  "$W\logs\runner_stdout.log",
  "$W\logs\runner_stderr.log",
  "$W\logs\runner_launch.txt",
  "$W\logs\codex_CACHE_DYNAMIC_r1_exec.log",
  "$W\logs\SESSION_CACHE_DYNAMIC_r1_START.txt"
)
foreach ($f in $moves) {
  if (Test-Path -LiteralPath $f) {
    $dest=Join-Path $bak (Split-Path $f -Leaf)
    if (Test-Path $dest) { $dest = $dest + '.dup' }
    Move-Item -LiteralPath $f -Destination $dest
    Write-Output ("MOVED " + $f + " -> " + $dest)
  } else { Write-Output ("ABSENT " + $f) }
}
# also copy prompt_final if present (keep a copy, may be overwritten)
$pf="$W\logs\codex_CACHE_DYNAMIC_r1_prompt_final.txt"
if (Test-Path $pf) { Copy-Item $pf (Join-Path $bak 'codex_CACHE_DYNAMIC_r1_prompt_final.txt') -Force; Write-Output 'COPIED prompt_final' }
Write-Output 'ABORT_BACKED_OK'
exit 0
