$ErrorActionPreference='Stop'
function Get-Sha256([string]$p) {
  if (-not (Test-Path -LiteralPath $p)) { return 'MISSING' }
  $sha = [System.Security.Cryptography.SHA256]::Create()
  $fs = [System.IO.File]::OpenRead($p)
  try { -join ($sha.ComputeHash($fs) | ForEach-Object { $_.ToString('x2') }) }
  finally { $fs.Dispose(); $sha.Dispose() }
}
$R8='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
$lock=Join-Path $R8 'RUNNING.lock'
$dest=Join-Path $R8 'RUNNING.lock.g1_flail_r8_collected.bak'
$now=(Get-Date).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz')
Write-Output ('HOST={0} NOW={1}' -f $env:COMPUTERNAME, $now)

if (-not (Test-Path -LiteralPath $lock)) { Write-Output 'LOCK_ALREADY_ABSENT'; exit 2 }
$raw=[System.IO.File]::ReadAllText($lock)
Write-Output '=== LOCK_BEFORE ==='
Write-Output $raw

$j=$null
try { $j=$raw | ConvertFrom-Json } catch {
  $m=[regex]::Match($raw, '(?s)\{.*\}')
  if ($m.Success) { $j=$m.Value | ConvertFrom-Json } else { Write-Output 'LOCK_NOT_JSON'; exit 2 }
}
$state=[string]$j.state
$sess=[string]$j.session
Write-Output ('PARSED state={0} session={1}' -f $state, $sess)
if ($state -ne 'waiting_ask') { Write-Output ('LOCK_STATE_UNEXPECTED '+$state); exit 2 }
if ($sess -ne '01a1e415-9c29-73c0-868e-607b72f2ad3e') { Write-Output ('LOCK_SESSION_UNEXPECTED '+$sess); exit 2 }
Write-Output 'LOCK_CONFIRM_OK'

$frozen=@(
  @{n='BLEND'; p=(Join-Path $R8 'work\K2_006A01_greybox_g1_flail.blend'); e='e9e717bd8b35231f536c25387e13265c94fa780d7432833a923801a47432be68'},
  @{n='EXIT'; p=(Join-Path $R8 'EXIT_G1_FLAIL_r8.json'); e='ae6f6fee89386e4397287704ca294024efc3d262401f33a7478ecea815396b94'},
  @{n='VAL'; p=(Join-Path $R8 'EXIT_G1_FLAIL_r8.validation.json'); e='946cacbc3e7152ca11bf80e02db108efede797d4cbdd79cad1e384b332889314'},
  @{n='ASK'; p=(Join-Path $R8 'ASK_G1_FLAIL_r8.json'); e='09949375e7176f492c21ae2532fd232e4772dcb7899e9d3fb5321cb1f96f5399'}
)
$before=@{}
foreach ($f in $frozen) {
  $it=Get-Item -LiteralPath $f.p
  $h=Get-Sha256 $f.p
  $before[$f.n]=@{ sha=$h; mtime=$it.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'); size=$it.Length }
  $ok=($(if($h -eq $f.e){'OK'}else{'MISMATCH'}))
  Write-Output ('BEFORE_{0} {1} sha={2} mtime={3} size={4}' -f $f.n,$ok,$h,$before[$f.n].mtime,$it.Length)
  if ($h -ne $f.e) { Write-Output ('FROZEN_SHA_MISMATCH_BEFORE '+$f.n); exit 2 }
}

$pids=@([int]$j.runner_pid, [int]$j.codex_pid)
foreach ($id in ($pids + @(52900,37416,51304,20640,36816) | Select-Object -Unique)) {
  $p=Get-Process -Id $id -ErrorAction SilentlyContinue
  if ($p) { Write-Output ('PID_ALIVE pid={0} name={1} (will not touch)' -f $id,$p.Name) }
  else { Write-Output ('PID_DEAD pid={0}' -f $id) }
}

# One ASCII+Unicode note line; built from code points so PS 5.1 parse is ASCII-safe.
# 本锁已按 r9 派活收口（waiting_ask已解除，不续会话 ...）
$zh = -join ([char[]]@(0x672C,0x9501,0x5DF2,0x6309,0x0020,0x0072,0x0039,0x0020,0x6D3E,0x6D3B,0x6536,0x53E3,0xFF08,0x0077,0x0061,0x0069,0x0074,0x0069,0x006E,0x0067,0x005F,0x0061,0x0073,0x006B,0x5DF2,0x89E3,0x9664,0xFF0C,0x4E0D,0x7EED,0x4F1A,0x8BDD,0x0020,0x0030,0x0031,0x0061,0x0031,0x0065,0x0034,0x0031,0x0035,0x002D,0x0039,0x0063,0x0032,0x0039,0x002D,0x0037,0x0033,0x0063,0x0030,0x002D,0x0038,0x0036,0x0038,0x0065,0x002D,0x0036,0x0030,0x0037,0x0062,0x0037,0x0032,0x0066,0x0032,0x0061,0x0064,0x0033,0x0065,0xFF09))
$note = ('collected_note={0} Asia/Shanghai {1}' -f (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'), $zh)
$text=[System.IO.File]::ReadAllText($lock)
if (-not $text.EndsWith("`n")) { $text = $text + "`r`n" }
$utf8=New-Object System.Text.UTF8Encoding $false
[System.IO.File]::WriteAllText($lock, ($text.TrimEnd() + "`r`n" + $note + "`r`n"), $utf8)
Write-Output ('NOTE_APPENDED ' + $note)
Write-Output '=== LOCK_AFTER_NOTE ==='
Write-Output ([System.IO.File]::ReadAllText($lock))

$finalDest=$dest
if (Test-Path -LiteralPath $dest) {
  $existSha=Get-Sha256 $dest
  Write-Output ('DEST_EXISTS sha={0} size={1}' -f $existSha, (Get-Item -LiteralPath $dest).Length)
  Write-Output '=== EXISTING_BAK ==='
  Write-Output ([System.IO.File]::ReadAllText($dest))
  $finalDest=Join-Path $R8 ('RUNNING.lock.g1_flail_r8_collected.bak_' + (Get-Date -Format 'yyyyMMdd_HHmmss'))
  if (Test-Path -LiteralPath $finalDest) { Write-Output ('SUFFIX_ALSO_EXISTS '+$finalDest); exit 2 }
  Write-Output ('WILL_RENAME_TO_SUFFIX ' + $finalDest)
}
Move-Item -LiteralPath $lock -Destination $finalDest
if (Test-Path -LiteralPath $lock) { Write-Output 'LOCK_STILL_PRESENT_AFTER_MOVE'; exit 2 }
if (-not (Test-Path -LiteralPath $finalDest)) { Write-Output 'DEST_MISSING_AFTER_MOVE'; exit 2 }
Write-Output ('RENAMED_OK ' + $finalDest)
Write-Output ('COLLECTED_SHA ' + (Get-Sha256 $finalDest))

foreach ($f in $frozen) {
  $it=Get-Item -LiteralPath $f.p
  $h=Get-Sha256 $f.p
  $mt=$it.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss.fffzzz')
  $sameSha=($h -eq $before[$f.n].sha)
  $sameMt=($mt -eq $before[$f.n].mtime)
  $sameSz=($it.Length -eq $before[$f.n].size)
  Write-Output ('AFTER_{0} sha={1} same_sha={2} same_mtime={3} same_size={4}' -f $f.n,$h,$sameSha,$sameMt,$sameSz)
  if (-not ($sameSha -and $sameMt -and $sameSz)) { Write-Output ('FROZEN_CHANGED '+$f.n); exit 2 }
}

$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT_BUSY state={0} pid={1}' -f $_.State,$_.OwningProcess) } } else { Write-Output 'PORT_9876_FREE' }
$bl=Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) } } else { Write-Output 'NO_BLENDER' }
Write-Output 'COLLECT_OK'
exit 0
