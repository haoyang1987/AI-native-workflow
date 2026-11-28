$ErrorActionPreference = 'Stop'
$wd = 'C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_2'
$stage = 'C:\Users\Administrator\codex-runs\hop3_closeout_01a221c5_stage'
$zip = 'C:\Users\Administrator\codex-runs\hop3_closeout_01a221c5.zip'
$manifest = 'C:\Users\Administrator\codex-runs\hop3_closeout_01a221c5_hashes.txt'

function Hash-File([string]$path) {
  if (Test-Path -LiteralPath $path) {
    $item = Get-Item -LiteralPath $path
    if (-not $item.PSIsContainer) {
      $h = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower()
      return ($h + '  bytes=' + $item.Length + '  mtime=' + $item.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss') + '  ' + $path)
    }
  }
  return ('MISSING  ' + $path)
}

Write-Output ('NOW=' + (Get-Date -Format 'yyyy-MM-ddTHH:mm:ssK'))
Write-Output '======= KEY HASHES ======='
$paths = @(
  (Join-Path $wd 'EXIT_IMPLEMENT.json'),
  (Join-Path $wd 'EXIT_IMPLEMENT.json.hop2_fail_'),
  (Join-Path $wd 'EXIT_IMPLEMENT.json.prev_'),
  (Join-Path $wd 'EXIT_IMPLEMENT.json.session_written'),
  (Join-Path $wd 'EXIT_IMPLEMENT.json.session_written_20261128_183142'),
  (Join-Path $wd 'STATUS_IMPLEMENT.md'),
  (Join-Path $wd 'NOTIFICATION_PENDING_IMPLEMENT.json'),
  (Join-Path $wd 'RUNNING.lock'),
  (Join-Path $wd 'HEADER_IMPLEMENT.json'),
  (Join-Path $wd 'BRIEF_IMPLEMENT_v1_2.md'),
  (Join-Path $wd 'BRIEF_IMPLEMENT_v1_2.md.pre_deadline_backup'),
  (Join-Path $wd 'BRIEF_IMPLEMENT_v1_2_hop3.md'),
  (Join-Path $wd 'BRIEF_IMPLEMENT_v1_2_hop3.md.pre_deadline_backup'),
  (Join-Path $wd 'TECH_PLAN.md'),
  (Join-Path $wd 'FREEZE_TECH_PLAN.md'),
  (Join-Path $wd 'CREATIVE_PLAN.md'),
  (Join-Path $wd 'SHA_MANIFEST.json'),
  (Join-Path $wd 'inputs\CONFIG_APPROVED_SNAPSHOT.json'),
  (Join-Path $wd 'inputs\APPROVED_RUNTIME_KEYS_37_SUBSET.json')
)
$lines = @()
foreach ($p in $paths) { $line = Hash-File $p; Write-Output $line; $lines += $line }

Write-Output '======= EVIDENCE / HOP3 NEW FILES ======='
$extra = @()
if (Test-Path -LiteralPath (Join-Path $wd 'evidence\hop3')) {
  Get-ChildItem -LiteralPath (Join-Path $wd 'evidence\hop3') -Recurse -Force | Where-Object { -not $_.PSIsContainer } | ForEach-Object { $extra += $_.FullName }
}
Get-ChildItem -LiteralPath (Join-Path $wd 'runner_hop3') -Recurse -Force | Where-Object { -not $_.PSIsContainer } | ForEach-Object { $extra += $_.FullName }
# any hop3-named session_written variants
Get-ChildItem -LiteralPath $wd -Force | Where-Object { $_.Name -like 'EXIT_IMPLEMENT.json*' -or $_.Name -like 'POLICY_BLOCK*' -or $_.Name -like 'NOTIFICATION*' } | ForEach-Object { $extra += $_.FullName }
$extra = $extra | Select-Object -Unique
foreach ($p in $extra) { $line = Hash-File $p; Write-Output $line; $lines += $line }

Set-Content -LiteralPath $manifest -Value $lines -Encoding UTF8

Write-Output '======= EVIDENCE SIZE ======='
if (Test-Path -LiteralPath (Join-Path $wd 'evidence\hop3')) {
  $ev = Get-ChildItem -LiteralPath (Join-Path $wd 'evidence\hop3') -Recurse -Force | Where-Object { -not $_.PSIsContainer }
  $sum = ($ev | Measure-Object -Property Length -Sum).Sum
  Write-Output ('evidence_hop3_files=' + $ev.Count + ' bytes=' + $sum)
  $ev | Sort-Object FullName | ForEach-Object { Write-Output ($_.Length.ToString() + '  ' + $_.FullName) }
}

# Stage copies (copy only, never delete/move source)
if (Test-Path -LiteralPath $stage) {
  Write-Output ('STAGE_EXISTS ' + $stage)
} else {
  New-Item -ItemType Directory -Path $stage | Out-Null
}

$copyMap = @{
  'EXIT_IMPLEMENT.json' = (Join-Path $wd 'EXIT_IMPLEMENT.json')
  'EXIT_IMPLEMENT.json.hop2_fail_' = (Join-Path $wd 'EXIT_IMPLEMENT.json.hop2_fail_')
  'EXIT_IMPLEMENT.json.prev_' = (Join-Path $wd 'EXIT_IMPLEMENT.json.prev_')
  'EXIT_IMPLEMENT.json.session_written' = (Join-Path $wd 'EXIT_IMPLEMENT.json.session_written')
  'EXIT_IMPLEMENT.json.session_written_20261128_183142' = (Join-Path $wd 'EXIT_IMPLEMENT.json.session_written_20261128_183142')
  'STATUS_IMPLEMENT.md' = (Join-Path $wd 'STATUS_IMPLEMENT.md')
  'NOTIFICATION_PENDING_IMPLEMENT.json' = (Join-Path $wd 'NOTIFICATION_PENDING_IMPLEMENT.json')
  'RUNNING.lock' = (Join-Path $wd 'RUNNING.lock')
  'HEADER_IMPLEMENT.json' = (Join-Path $wd 'HEADER_IMPLEMENT.json')
  'HEADER_ROLLOUT_SOURCE.json' = (Join-Path $wd 'HEADER_ROLLOUT_SOURCE.json')
  'BRIEF_IMPLEMENT_v1_2.md' = (Join-Path $wd 'BRIEF_IMPLEMENT_v1_2.md')
  'BRIEF_IMPLEMENT_v1_2_hop3.md' = (Join-Path $wd 'BRIEF_IMPLEMENT_v1_2_hop3.md')
  'BRIEF_IMPLEMENT_v1_2_hop3.md.pre_deadline_backup' = (Join-Path $wd 'BRIEF_IMPLEMENT_v1_2_hop3.md.pre_deadline_backup')
}

foreach ($destName in $copyMap.Keys) {
  $src = $copyMap[$destName]
  if (Test-Path -LiteralPath $src) {
    Copy-Item -LiteralPath $src -Destination (Join-Path $stage $destName) -Force
  }
}

Copy-Item -LiteralPath (Join-Path $wd 'runner_hop3') -Destination (Join-Path $stage 'runner_hop3') -Recurse -Force
if (Test-Path -LiteralPath (Join-Path $wd 'evidence\hop3')) {
  New-Item -ItemType Directory -Path (Join-Path $stage 'evidence') -Force | Out-Null
  Copy-Item -LiteralPath (Join-Path $wd 'evidence\hop3') -Destination (Join-Path $stage 'evidence\hop3') -Recurse -Force
}

# compress stage (do not delete stage or source)
if (Test-Path -LiteralPath $zip) {
  $zip = 'C:\Users\Administrator\codex-runs\hop3_closeout_01a221c5_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.zip'
  Write-Output ('ZIP_ALREADY_EXISTS using unique name ' + $zip)
}
Compress-Archive -Path (Join-Path $stage '*') -DestinationPath $zip
$zitem = Get-Item -LiteralPath $zip
$zhash = (Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash.ToLower()
Write-Output ('ZIP=' + $zip + ' bytes=' + $zitem.Length + ' sha=' + $zhash)
Write-Output 'PACK_DONE'
