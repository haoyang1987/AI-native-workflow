$ErrorActionPreference='Continue'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
$Cause='C:\Users\Administrator\k2_replica\K2_006A01_g1_flail_cache_cause_r1'
$W='C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726'
function Get-Sha256([string]$p) {
  if (-not (Test-Path -LiteralPath $p)) { return 'MISSING' }
  (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
}
Write-Output ('HOST={0} NOW={1}' -f $env:COMPUTERNAME, (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'))

function Show-Lock([string]$label,[string]$dir) {
  $lp=Join-Path $dir 'RUNNING.lock'
  Write-Output ('=== LOCK ' + $label + ' ===')
  if (Test-Path -LiteralPath $lp) {
    Write-Output ('LIVE_LOCK_PRESENT ' + $lp)
    Get-Content -LiteralPath $lp -Raw
  } else { Write-Output ('NO_LIVE_LOCK ' + $label) }
  $baks=Get-ChildItem -LiteralPath $dir -Filter 'RUNNING.lock*' -ErrorAction SilentlyContinue
  foreach ($b in $baks) { Write-Output ('LOCKFILE ' + $b.Name + ' size=' + $b.Length) }
}

Show-Lock 'R10' $R10
Show-Lock 'CACHE_CAUSE' $Cause
Show-Lock 'NEW_W' $W

# PIDs: old diagnostic, r10, leftovers. Do not kill.
$ids=@(49804,51668,48168,47836,46436,52268,41732,36552,20640,36816)
Write-Output '=== PID CHECK (do not kill) ==='
$aliveTask=$false
foreach ($id in $ids) {
  $p=Get-Process -Id $id -ErrorAction SilentlyContinue
  $tag='OTHER'
  if ($id -in 49804,51668,48168) { $tag='CACHE_CAUSE' }
  if ($id -in 47836,46436,52268,41732,36552) { $tag='R10' }
  if ($id -in 20640,36816) { $tag='LEFTOVER_DO_NOT_TOUCH' }
  if ($p) {
    Write-Output ('PID_ALIVE tag={0} pid={1} name={2}' -f $tag,$id,$p.Name)
    if ($tag -ne 'LEFTOVER_DO_NOT_TOUCH') { $script:aliveTask=$true }
  } else { Write-Output ('PID_DEAD tag={0} pid={1}' -f $tag,$id) }
}

Write-Output '=== PORT 9876 / BLENDER ==='
$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT_BUSY state={0} pid={1}' -f $_.State,$_.OwningProcess) } } else { Write-Output 'PORT_9876_FREE' }
$bl=Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) } } else { Write-Output 'NO_BLENDER' }

Write-Output '=== SAME-TASK LIVE INSTANCES (no kill; ignore this inspect) ==='
$all=Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name,CommandLine
$hit=$false
foreach ($p in $all) {
  $cl=[string]$p.CommandLine
  $nm=[string]$p.Name
  if ($cl -match '_tmp_inspect_cache_dynamic') { continue }
  if ($cl -match 'greybox_g1_flail_r10' -or $cl -match 'G1_FLAIL_r10' -or $cl -match 'g1_flail_cache_cause' -or $cl -match 'CACHE_CAUSE' -or $cl -match 'cache_dynamic_r1' -or $cl -match 'CACHE_DYNAMIC') {
    Write-Output ('TASK_PROC pid={0} ppid={1} name={2} cmd={3}' -f $p.ProcessId,$p.ParentProcessId,$nm,$cl)
    $hit=$true
  }
}
if (-not $hit) { Write-Output 'NO_SAME_TASK_LIVE_PROC' }

Write-Output '=== FROZEN / PRESENCE ==='
$checks=@(
  @((Join-Path $R10 'work\K2_006A01_greybox_g1_flail.blend'),'16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8','R10_BLEND'),
  @((Join-Path $R10 'EXIT_G1_FLAIL_r10.json'),'d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a','R10_EXIT'),
  @((Join-Path $R10 'qa\cache_reopened.json'),'6dcf2f7c5e7e64e8a710f89f53225b36175a8404904c5f07b2b38a0df1f467ab','R10_CACHE_REOPENED')
)
$shaFail=$false
foreach ($c in $checks) {
  $got=Get-Sha256 $c[0]
  $ok=($got -eq $c[1])
  if (-not $ok) { $shaFail=$true }
  $fi=Get-Item -LiteralPath $c[0] -ErrorAction SilentlyContinue
  $mt=if($fi){$fi.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss.fffzzz')}else{'NA'}
  Write-Output ('{0} sha={1} exp_ok={2} mtime={3} size={4}' -f $c[2],$got,$ok,$mt,$(if($fi){$fi.Length}else{0}))
}
if (Test-Path -LiteralPath $W) { Write-Output ('NEW_W_ALREADY_EXISTS ' + $W) } else { Write-Output 'NEW_W_ABSENT' }

$blocked=$false
if ($aliveTask) { Write-Output 'BLOCK_REASON live same-task pid'; $blocked=$true }
if ($busy) { Write-Output 'BLOCK_REASON port 9876 busy'; $blocked=$true }
if ($bl) { Write-Output 'BLOCK_REASON blender running'; $blocked=$true }
# same-task live proc excluding inspect: block
if ($hit) { Write-Output 'BLOCK_REASON same-task live process'; $blocked=$true }
if (Test-Path -LiteralPath $W) { Write-Output 'BLOCK_REASON new W already exists'; $blocked=$true }
# live lock on NEW W would block; old W locks reported but not auto-collected
if (Test-Path -LiteralPath (Join-Path $W 'RUNNING.lock')) { Write-Output 'BLOCK_REASON new W live lock'; $blocked=$true }
if ($blocked) { Write-Output 'PREFLIGHT_BLOCKED'; exit 3 }
if ($shaFail) { Write-Output 'PREFLIGHT_BLOCKED_SHA'; exit 2 }
Write-Output 'PREFLIGHT_OK_DEAD_FREE'
exit 0
