$ErrorActionPreference='Continue'
$Dyn='C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11'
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
}
Show-Lock 'CACHE_DYNAMIC' $Dyn
Show-Lock 'R10' $R10
Show-Lock 'NEW_W' $W
$ids=@(48844,46936,51128,20640,36816,36204,50288)
Write-Output '=== PID CHECK (do not kill) ==='
$aliveTask=$false
foreach ($id in $ids) {
  $p=Get-Process -Id $id -ErrorAction SilentlyContinue
  $tag='OTHER'
  if ($id -in 48844,46936,51128) { $tag='CACHE_DYNAMIC' }
  if ($id -in 20640,36816,36204,50288) { $tag='DESKTOP_DO_NOT_TOUCH' }
  if ($p) {
    Write-Output ('PID_ALIVE tag={0} pid={1} name={2}' -f $tag,$id,$p.Name)
    if ($tag -eq 'CACHE_DYNAMIC') { $script:aliveTask=$true }
  } else { Write-Output ('PID_DEAD tag={0} pid={1}' -f $tag,$id) }
}
# also parse lock pids if present
if (Test-Path (Join-Path $Dyn 'RUNNING.lock')) {
  try {
    $raw=Get-Content (Join-Path $Dyn 'RUNNING.lock') -Raw
    $j=$null
    try { $j=$raw | ConvertFrom-Json } catch {}
    if ($j) {
      foreach ($k in @('runner_pid','codex_pid','lock_wrapper_pid','mcp_host_pid','mcp_for_blender_pid')) {
        if ($j.PSObject.Properties.Name -contains $k -and $j.$k) {
          $id=[int]$j.$k
          $p=Get-Process -Id $id -ErrorAction SilentlyContinue
          if ($p) { Write-Output ('LOCK_PID_ALIVE key={0} pid={1} name={2}' -f $k,$id,$p.Name); $script:aliveTask=$true }
          else { Write-Output ('LOCK_PID_DEAD key={0} pid={1}' -f $k,$id) }
        }
      }
    }
  } catch { Write-Output ('LOCK_PARSE_WARN ' + $_.Exception.Message) }
}
Write-Output '=== PORT 9876 / BLENDER ==='
$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT_BUSY state={0} pid={1}' -f $_.State,$_.OwningProcess) } } else { Write-Output 'PORT_9876_FREE' }
$bl=Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) } } else { Write-Output 'NO_BLENDER' }
Write-Output '=== SAME-TASK LIVE INSTANCES (ignore this inspect) ==='
$all=Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name,CommandLine
$hit=$false
foreach ($p in $all) {
  $cl=[string]$p.CommandLine
  if ($cl -match '_tmp_inspect_g1_flail_r11') { continue }
  if ($cl -match 'greybox_g1_flail_r11' -or $cl -match 'G1_FLAIL_r11' -or $cl -match 'cache_dynamic_r1' -or $cl -match 'CACHE_DYNAMIC' -or $cl -match 'greybox_g1_flail_r10') {
    # allow leftover desktop cmds without these paths
    Write-Output ('TASK_PROC pid={0} ppid={1} name={2} cmd={3}' -f $p.ProcessId,$p.ParentProcessId,$p.Name,$cl)
    $hit=$true
  }
}
if (-not $hit) { Write-Output 'NO_SAME_TASK_LIVE_PROC' }
Write-Output '=== FROZEN ==='
$checks=@(
  @((Join-Path $R10 'work\K2_006A01_greybox_g1_flail.blend'),'16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8','R10_BLEND'),
  @((Join-Path $R10 'EXIT_G1_FLAIL_r10.json'),'d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a','R10_EXIT'),
  @((Join-Path $R10 'EXIT_G1_FLAIL_r10.validation.json'),'1fa47b8390ef448a4cbb9be3557d38c010ce65c126b60998f228f8c9efd86304','R10_VAL'),
  @((Join-Path $R10 'ASK_G1_FLAIL_r10.json'),'39c15693d193fe27896bb6ed1e6d2ab6c29782c8bd6189b45894872d4f28a1ea','R10_ASK'),
  @((Join-Path $R10 'ref\collision_validator\r6_collision.py'),'3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902','R10_DETECTOR')
)
$shaFail=$false
foreach ($c in $checks) {
  $got=Get-Sha256 $c[0]
  $ok=($got -eq $c[1])
  if (-not $ok) { $shaFail=$true }
  $fi=Get-Item -LiteralPath $c[0] -ErrorAction SilentlyContinue
  Write-Output ('{0} sha={1} exp_ok={2} size={3}' -f $c[2],$got,$ok,$(if($fi){$fi.Length}else{0}))
}
if (Test-Path -LiteralPath $W) { Write-Output ('NEW_W_ALREADY_EXISTS ' + $W) } else { Write-Output 'NEW_W_ABSENT' }
$bak=Join-Path $Dyn 'RUNNING.lock.g1_flail_cache_dynamic_r1_collected.bak'
if (Test-Path $bak) { Write-Output 'DYN_BAK_ALREADY_EXISTS' } else { Write-Output 'DYN_BAK_ABSENT' }
$blocked=$false
if ($aliveTask) { Write-Output 'BLOCK_REASON live cache_dynamic pid'; $blocked=$true }
if ($busy) { Write-Output 'BLOCK_REASON port 9876 busy'; $blocked=$true }
if ($bl) { Write-Output 'BLOCK_REASON blender running'; $blocked=$true }
if ($hit) { Write-Output 'BLOCK_REASON same-task live process'; $blocked=$true }
if (Test-Path -LiteralPath $W) { Write-Output 'BLOCK_REASON new W already exists'; $blocked=$true }
if ($blocked) { Write-Output 'PREFLIGHT_BLOCKED'; exit 3 }
if ($shaFail) { Write-Output 'PREFLIGHT_BLOCKED_SHA'; exit 2 }
Write-Output 'PREFLIGHT_OK_DEAD_FREE'
exit 0
