$ErrorActionPreference='Stop'
$R9='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9'
$src=Join-Path $R9 'RUNNING.lock'
$dest=Join-Path $R9 'RUNNING.lock.g1_flail_r9_collected.bak'
function Get-Sha256([string]$p) {
  if (-not (Test-Path -LiteralPath $p)) { return 'MISSING' }
  $sha = [System.Security.Cryptography.SHA256]::Create()
  $fs = [System.IO.File]::OpenRead($p)
  try { -join ($sha.ComputeHash($fs) | ForEach-Object { $_.ToString('x2') }) }
  finally { $fs.Dispose(); $sha.Dispose() }
}
Write-Output ('HOST={0} NOW={1}' -f $env:COMPUTERNAME, (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'))
if (-not (Test-Path -LiteralPath $src)) { Write-Output 'NO_LIVE_LOCK'; exit 2 }
$raw=Get-Content -LiteralPath $src -Raw
Write-Output '=== LOCK_BEFORE ==='
Write-Output $raw
# parse state/session without rewriting
$state=$null; $session=$null
try {
  $j=$raw | ConvertFrom-Json
  $state=[string]$j.state
  $session=[string]$j.session
} catch {
  if ($raw -match 'state=([^\r\n]+)') { $state=$Matches[1].Trim() }
  if ($raw -match 'session=([^\r\n]+)') { $session=$Matches[1].Trim() }
}
Write-Output ('PARSED state={0} session={1}' -f $state,$session)
if ($state -ne 'waiting_ask') { Write-Output 'REFUSING_NOT_WAITING_ASK'; exit 3 }
if ($session -ne '01a1e482-a9be-7673-9cde-66997152ab18') { Write-Output 'REFUSING_SESSION_MISMATCH'; exit 3 }
Write-Output 'LOCK_CONFIRM_OK'
$checks=@(
  @((Join-Path $R9 'work\K2_006A01_greybox_g1_flail.blend'),'517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10','BLEND'),
  @((Join-Path $R9 'EXIT_G1_FLAIL_r9.json'),'baf6953d5b727ff729482ee56aadad9baa50e86a80ec04084c6de4c3553dd579','EXIT'),
  @((Join-Path $R9 'EXIT_G1_FLAIL_r9.validation.json'),'165ea9dbf986938a197e213bda43bbb3091c35d1647be9ead90fa9a09e7db935','VAL'),
  @((Join-Path $R9 'ASK_G1_FLAIL_r9.json'),'30e642dd014900385269692363200625e72fc071b11ec0b8894b0cb44613ed4a','ASK')
)
$meta=@{}
foreach ($c in $checks) {
  $p=$c[0]; $exp=$c[1]; $name=$c[2]
  $fi=Get-Item -LiteralPath $p
  $got=Get-Sha256 $p
  if ($got -ne $exp) { Write-Output ('BEFORE_{0}_SHA_MISMATCH {1}' -f $name,$got); exit 2 }
  $meta[$name]=@{ sha=$got; mtime=$fi.LastWriteTimeUtc.Ticks; size=$fi.Length; mtimeTxt=$fi.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss.fffzzz') }
  Write-Output ('BEFORE_{0} OK sha={1} mtime={2} size={3}' -f $name,$got,$meta[$name].mtimeTxt,$fi.Length)
}
# rename-only; if dest exists, unique suffix, never overwrite
if (Test-Path -LiteralPath $dest) {
  Write-Output 'DEST_EXISTS_INSPECT'
  Write-Output (Get-Sha256 $dest)
  Get-Content -LiteralPath $dest -Raw
  $dest = Join-Path $R9 ('RUNNING.lock.g1_flail_r9_collected.bak_' + (Get-Date -Format 'yyyyMMdd_HHmmss'))
  if (Test-Path -LiteralPath $dest) { Write-Output ('UNIQUE_DEST_ALSO_EXISTS ' + $dest); exit 3 }
  Write-Output ('USING_UNIQUE_DEST ' + $dest)
}
Move-Item -LiteralPath $src -Destination $dest
if (Test-Path -LiteralPath $src) { Write-Output 'MOVE_FAILED_SRC_STILL_PRESENT'; exit 2 }
if (-not (Test-Path -LiteralPath $dest)) { Write-Output 'MOVE_FAILED_DEST_MISSING'; exit 2 }
Write-Output ('RENAMED_OK ' + $dest)
Write-Output ('COLLECTED_SHA ' + (Get-Sha256 $dest))
foreach ($c in $checks) {
  $p=$c[0]; $exp=$c[1]; $name=$c[2]
  $fi=Get-Item -LiteralPath $p
  $got=Get-Sha256 $p
  $sameSha=($got -eq $meta[$name].sha)
  $sameMt=($fi.LastWriteTimeUtc.Ticks -eq $meta[$name].mtime)
  $sameSz=($fi.Length -eq $meta[$name].size)
  Write-Output ('AFTER_{0} sha={1} same_sha={2} same_mtime={3} same_size={4}' -f $name,$got,$sameSha,$sameMt,$sameSz)
  if (-not ($sameSha -and $sameMt -and $sameSz -and $got -eq $exp)) { Write-Output ('AFTER_{0}_CHANGED' -f $name); exit 2 }
}
if (Test-Path -LiteralPath $src) { Write-Output 'LIVE_LOCK_STILL_PRESENT'; exit 2 }
Write-Output 'COLLECT_OK'
exit 0
