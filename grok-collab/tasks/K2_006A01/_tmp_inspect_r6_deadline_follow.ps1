# r6 deadline inspect follow-up — read only
$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6'

Write-Output '=== lock pids ==='
foreach ($procId in @(49588, 50064, 46016, 46996, 48828)) {
  $p = Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($p) { Write-Output ("ALIVE name={0} id={1} start={2}" -f $p.Name,$p.Id,$p.StartTime.ToString('yyyy-MM-dd HH:mm:ss')) } else { Write-Output ("DEAD id={0}" -f $procId) }
}

Write-Output '=== DONE flag / VALIDATE.out / runner_stdout / HEADER / POST ==='
Write-Output '--- RUNNER_G1_FLAIL_r6_DONE.flag ---'
Get-Content (Join-Path $W 'logs\RUNNER_G1_FLAIL_r6_DONE.flag') -Raw
Write-Output '--- VALIDATE.out.log ---'
Get-Content (Join-Path $W 'logs\VALIDATE.out.log') -Raw
Write-Output '--- runner_stdout.log ---'
Get-Content (Join-Path $W 'logs\runner_stdout.log') -Raw
Write-Output '--- HEADER ---'
Get-Content (Join-Path $W 'logs\HEADER_G1_FLAIL_r6.txt') -Raw
Write-Output '--- POST.out.log ---'
Get-Content (Join-Path $W 'logs\POST.out.log') -Raw
Write-Output '--- host_exit.json ---'
Get-Content (Join-Path $W '_mcp\state\host_exit.json') -Raw -ErrorAction SilentlyContinue
Write-Output '--- host_46996_graceful_exit.json ---'
Get-Content (Join-Path $W 'logs\host_46996_graceful_exit.json') -Raw -ErrorAction SilentlyContinue

Write-Output '=== G5 script search ==='
Get-ChildItem -LiteralPath $W -Recurse -File -Filter 'run_live_playback.py' -ErrorAction SilentlyContinue |
  ForEach-Object { Write-Output ("G5 {0} sha={1} mtime={2}" -f $_.FullName, (Get-Sha256 $_.FullName), $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss')) }
if (-not (Get-ChildItem -LiteralPath $W -Recurse -File -Filter 'run_live_playback.py' -ErrorAction SilentlyContinue)) { Write-Output 'NO_G5_SCRIPT_UNDER_W' }

Write-Output '=== out / qa media / G5 png / top / sidebyside ==='
foreach ($pat in @('out','qa','g5','playback')) {
  $d = Join-Path $W $pat
  if (Test-Path $d) {
    Get-ChildItem -LiteralPath $d -File -ErrorAction SilentlyContinue |
      ForEach-Object { Write-Output ("{0} {1} {2} sha={3}" -f $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $_.Length, ($pat + '\' + $_.Name), (Get-Sha256 $_.FullName)) }
  } else { Write-Output ("NO_DIR " + $pat) }
}
# also search png/mp4 under W one level
Get-ChildItem -LiteralPath $W -Recurse -File -Include *.mp4,*.png -ErrorAction SilentlyContinue |
  Sort-Object LastWriteTime |
  ForEach-Object { Write-Output ("MEDIA {0} {1} {2} sha={3}" -f $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'), $_.Length, $_.FullName.Substring($W.Length+1), (Get-Sha256 $_.FullName)) }

Write-Output '=== FOLLOW DONE ==='
