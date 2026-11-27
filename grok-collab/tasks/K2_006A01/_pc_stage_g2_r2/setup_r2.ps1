$ErrorActionPreference = 'Stop'
function Get-Sha256([string]$Path) {
  if (-not (Test-Path -LiteralPath $Path)) { return 'MISSING' }
  return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLower()
}
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
$Stage=Join-Path $W '_r2_stage'
$ts=Get-Date -Format 'yyyyMMdd_HHmmss'
$Bak=Join-Path $W ("bak_g2_r1_fail_{0}" -f $ts)
if (Test-Path (Join-Path $W 'RUNNING.lock')) { Write-Output 'LOCK_EXISTS'; exit 2 }
New-Item -ItemType Directory -Force $Bak | Out-Null

$toBak = @(
  (Join-Path $W 'EXIT_G2.json'),
  (Join-Path $W 'EXIT_G2.validation.json'),
  (Join-Path $W 'STATUS.md'),
  (Join-Path $W 'BRIEF.md'),
  (Join-Path $W 'TASK.md'),
  (Join-Path $W '_runner\validate_exit.ps1'),
  (Join-Path $W 'logs\RUNNER_G2_DONE.flag')
)
foreach ($f in $toBak) {
  if (Test-Path -LiteralPath $f) {
    Copy-Item -LiteralPath $f -Destination (Join-Path $Bak (Split-Path $f -Leaf)) -Force
    Write-Output ('BACKED ' + $f)
  } else {
    Write-Output ('SKIP_MISSING ' + $f)
  }
}

# install new files
Copy-Item -LiteralPath (Join-Path $Stage 'BRIEF.md') -Destination (Join-Path $W 'BRIEF.md') -Force
Copy-Item -LiteralPath (Join-Path $Stage 'TASK.md') -Destination (Join-Path $W 'TASK.md') -Force
Copy-Item -LiteralPath (Join-Path $Stage 'validate_exit.ps1') -Destination (Join-Path $W '_runner\validate_exit.ps1') -Force
Copy-Item -LiteralPath (Join-Path $Stage 'run_codex_g2_r2.ps1') -Destination (Join-Path $W '_runner\run_codex_g2_r2.ps1') -Force
New-Item -ItemType Directory -Force (Join-Path $W 'logs') | Out-Null
Copy-Item -LiteralPath (Join-Path $Stage 'prompt_G2_r2.txt') -Destination (Join-Path $W 'logs\prompt_G2_r2.txt') -Force
Copy-Item -LiteralPath (Join-Path $Stage 'post.ps1') -Destination (Join-Path $W '_mcp\post_r2.ps1') -Force

# BRIEF mtime must be >= TASK mtime; do not change bytes
$brief=Join-Path $W 'BRIEF.md'
$task=Join-Path $W 'TASK.md'
$bi=Get-Item $brief; $ti=Get-Item $task
if ($ti.LastWriteTime -ge $bi.LastWriteTime) {
  $bi.LastWriteTime = $ti.LastWriteTime.AddSeconds(30)
}
$briefSha=Get-Sha256 $brief
$taskSha=Get-Sha256 $task
$valSha=Get-Sha256 (Join-Path $W '_runner\validate_exit.ps1')
$promptSha=Get-Sha256 (Join-Path $W 'logs\prompt_G2_r2.txt')
$runSha=Get-Sha256 (Join-Path $W '_runner\run_codex_g2_r2.ps1')
if ($briefSha -ne '660277cde16d1157179a2167f9fd5c9ee7c810cc47b2d859b5551eb886dfa85a') { Write-Output ("BRIEF_SHA_MISMATCH " + $briefSha); exit 3 }
if ($taskSha -ne '86ead3ee22f015ef8026f60fddd188858e10541a11f400530e33c7858e088651') { Write-Output ("TASK_SHA_MISMATCH " + $taskSha); exit 3 }
if ($valSha -ne '4aaf0d6c7afe31de3be1fb115dd19f35b1464b110f7ba5c8017a11dd42e48b88') { Write-Output ("VALIDATOR_SHA_MISMATCH " + $valSha); exit 3 }
$bi2=Get-Item $brief; $ti2=Get-Item $task
if ($ti2.LastWriteTime -gt $bi2.LastWriteTime) { Write-Output 'BRIEF_MTIME_STILL_OLD'; exit 3 }

# confirm backup line present and thresholds untouched
$valTxt=Get-Content (Join-Path $W '_runner\validate_exit.ps1') -Raw -Encoding UTF8
if ($valTxt -notmatch 'BACKED_UP_EXIT') { Write-Output 'VALIDATOR_BACKUP_LINE_MISSING'; exit 3 }
if ($valTxt -notmatch '800x1000' -or $valTxt -notmatch '\$nf -ne 450' -or $valTxt -notmatch 'hits=\$hits') { Write-Output 'VALIDATOR_THRESHOLD_MISSING'; exit 3 }

Write-Output ('BAK=' + $Bak)
Write-Output ('BRIEF_SHA=' + $briefSha)
Write-Output ('BRIEF_MTIME=' + $bi2.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'))
Write-Output ('TASK_SHA=' + $taskSha)
Write-Output ('TASK_MTIME=' + $ti2.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'))
Write-Output ('VALIDATOR_SHA=' + $valSha)
Write-Output ('PROMPT_SHA=' + $promptSha)
Write-Output ('RUNNER_SHA=' + $runSha)
Write-Output 'SETUP_OK'
