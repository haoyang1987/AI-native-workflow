$ErrorActionPreference='Continue'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
$Wdiag='C:\Users\Administrator\k2_replica\K2_006A01_g1_flail_cache_cause_r1'
function Get-Sha256([string]$p) {
  if (-not (Test-Path -LiteralPath $p)) { return 'MISSING' }
  $sha = [System.Security.Cryptography.SHA256]::Create()
  $fs = [System.IO.File]::OpenRead($p)
  try { -join ($sha.ComputeHash($fs) | ForEach-Object { $_.ToString('x2') }) }
  finally { $fs.Dispose(); $sha.Dispose() }
}
Write-Output ('HOST={0} NOW={1}' -f $env:COMPUTERNAME, (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'))
Write-Output '=== R10 LOCK ==='
$lp = Join-Path $R10 'RUNNING.lock'
$bak = Join-Path $R10 'RUNNING.lock.g1_flail_r10_collected.bak'
if (Test-Path -LiteralPath $lp) { Write-Output 'R10_LIVE_LOCK_PRESENT'; Get-Content -LiteralPath $lp -Raw } else { Write-Output 'R10_NO_LIVE_LOCK' }
if (Test-Path -LiteralPath $bak) { Write-Output 'R10_BAK_ALREADY_EXISTS' } else { Write-Output 'R10_BAK_ABSENT' }
$ids = @(47836,46436,52268,41732,36552,20640,36816)
$lockPids = @()
if (Test-Path -LiteralPath $lp) {
  try {
    $raw = Get-Content -LiteralPath $lp -Raw
    $j = $raw | ConvertFrom-Json -ErrorAction SilentlyContinue
    if ($j) {
      foreach ($k in @('runner_pid','codex_pid','lock_wrapper_pid','mcp_host_pid','mcp_for_blender_pid')) {
        if ($j.PSObject.Properties.Name -contains $k -and $j.$k) { $ids += [int]$j.$k; $lockPids += [int]$j.$k }
      }
      Write-Output ('LOCK_STATE={0} LOCK_SESSION={1}' -f $j.state, $j.session)
    }
  } catch { Write-Output ('LOCK_PARSE_WARN ' + $_.Exception.Message) }
}
$ids = $ids | Select-Object -Unique
$aliveLockRelated = $false
Write-Output '=== PID CHECK (do not kill) ==='
foreach ($id in $ids) {
  $p = Get-Process -Id $id -ErrorAction SilentlyContinue
  $tag = 'OTHER'
  if ($lockPids -contains [int]$id -or $id -in 47836,46436,52268,41732,36552) { $tag = 'R10_LOCK' }
  if ($id -eq 20640 -or $id -eq 36816) { $tag = 'LEFTOVER_DO_NOT_TOUCH' }
  if ($p) {
    Write-Output ('PID_ALIVE tag={0} pid={1} name={2}' -f $tag,$id,$p.Name)
    if ($tag -eq 'R10_LOCK') { $aliveLockRelated = $true }
  } else { Write-Output ('PID_DEAD tag={0} pid={1}' -f $tag,$id) }
}
Write-Output '=== PORT 9876 ==='
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT_BUSY state={0} pid={1}' -f $_.State,$_.OwningProcess) } } else { Write-Output 'PORT_9876_FREE' }
Write-Output '=== BLENDER ==='
$bl = Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) } } else { Write-Output 'NO_BLENDER' }
Write-Output '=== SAME-TASK LIVE INSTANCES (no kill) ==='
$all = Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name,CommandLine
$hit = $false
foreach ($p in $all) {
  $cl = [string]$p.CommandLine
  if ($cl -match 'greybox_g1_flail_r10' -or $cl -match 'G1_FLAIL_r10' -or $cl -match 'g1_flail_cache_cause' -or $cl -match 'CACHE_CAUSE') {
    if ($cl -match '_tmp_inspect_g1_flail_cache_cause') { continue }
    Write-Output ('TASK_PROC pid={0} ppid={1} name={2} cmd={3}' -f $p.ProcessId,$p.ParentProcessId,$p.Name,$cl)
    $hit = $true
  }
}
if (-not $hit) { Write-Output 'NO_SAME_TASK_LIVE_PROC' }
Write-Output '=== R10 FROZEN SHAs ==='
$checks=@(
  @((Join-Path $R10 'work\K2_006A01_greybox_g1_flail.blend'),'16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8','R10_BLEND'),
  @((Join-Path $R10 'EXIT_G1_FLAIL_r10.json'),'d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a','R10_EXIT'),
  @((Join-Path $R10 'EXIT_G1_FLAIL_r10.validation.json'),'1fa47b8390ef448a4cbb9be3557d38c010ce65c126b60998f228f8c9efd86304','R10_VAL'),
  @((Join-Path $R10 'ASK_G1_FLAIL_r10.json'),'39c15693d193fe27896bb6ed1e6d2ab6c29782c8bd6189b45894872d4f28a1ea','R10_ASK')
)
$shaFail=$false
foreach ($c in $checks) {
  $got=Get-Sha256 $c[0]
  $fi=Get-Item -LiteralPath $c[0] -ErrorAction SilentlyContinue
  $ok=($got -eq $c[1])
  if (-not $ok) { $shaFail=$true }
  $mt=if($fi){$fi.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss.fffzzz')}else{'NA'}
  Write-Output ('{0} sha={1} exp_ok={2} mtime={3} size={4}' -f $c[2],$got,$ok,$mt,$(if($fi){$fi.Length}else{0}))
}
Write-Output '=== DIAG W ==='
if (Test-Path -LiteralPath $Wdiag) { Write-Output ('DIAG_W_ALREADY_EXISTS ' + $Wdiag) } else { Write-Output 'DIAG_W_ABSENT' }
$blocked=$false
if ($aliveLockRelated) { Write-Output 'BLOCK_REASON live r10 lock process'; $blocked=$true }
if ($busy) { Write-Output 'BLOCK_REASON port 9876 busy'; $blocked=$true }
if ($bl) { Write-Output 'BLOCK_REASON blender running'; $blocked=$true }
if ($hit) { Write-Output 'BLOCK_REASON same-task live process'; $blocked=$true }
if ($blocked) { Write-Output 'PREFLIGHT_BLOCKED_LIVE_PROCESS'; exit 3 }
if ($shaFail) { Write-Output 'PREFLIGHT_BLOCKED_SHA'; exit 2 }
Write-Output 'PREFLIGHT_OK_DEAD_FREE'
exit 0
