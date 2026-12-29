$ErrorActionPreference='Stop'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
$src=Join-Path $R10 'RUNNING.lock'
$dest=Join-Path $R10 'RUNNING.lock.g1_flail_r10_collected.bak'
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
if ($session -ne '01a1e788-b72c-7c91-8e29-47e7a2971d48') { Write-Output 'REFUSING_SESSION_MISMATCH'; exit 3 }
Write-Output 'LOCK_CONFIRM_OK'
$checks=@(
  @((Join-Path $R10 'work\K2_006A01_greybox_g1_flail.blend'),'16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8','BLEND'),
  @((Join-Path $R10 'EXIT_G1_FLAIL_r10.json'),'d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a','EXIT'),
  @((Join-Path $R10 'EXIT_G1_FLAIL_r10.validation.json'),'1fa47b8390ef448a4cbb9be3557d38c010ce65c126b60998f228f8c9efd86304','VAL'),
  @((Join-Path $R10 'ASK_G1_FLAIL_r10.json'),'39c15693d193fe27896bb6ed1e6d2ab6c29782c8bd6189b45894872d4f28a1ea','ASK')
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
# rename-only; never overwrite existing bak
if (Test-Path -LiteralPath $dest) {
  Write-Output 'DEST_EXISTS_INSPECT'
  Write-Output (Get-Sha256 $dest)
  Get-Content -LiteralPath $dest -Raw
  $dest = Join-Path $R10 ('RUNNING.lock.g1_flail_r10_collected.bak_' + (Get-Date -Format 'yyyyMMdd_HHmmss'))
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
