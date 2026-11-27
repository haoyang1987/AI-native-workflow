$ErrorActionPreference='Continue'
$R9='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9'
$R6='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6'
$W10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
function Get-Sha256([string]$p) {
  if (-not (Test-Path -LiteralPath $p)) { return 'MISSING' }
  $sha = [System.Security.Cryptography.SHA256]::Create()
  $fs = [System.IO.File]::OpenRead($p)
  try { -join ($sha.ComputeHash($fs) | ForEach-Object { $_.ToString('x2') }) }
  finally { $fs.Dispose(); $sha.Dispose() }
}
Write-Output ('HOST={0} NOW={1}' -f $env:COMPUTERNAME, (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'))
Write-Output '=== R9 LOCK ==='
$lp = Join-Path $R9 'RUNNING.lock'
$bak = Join-Path $R9 'RUNNING.lock.g1_flail_r9_collected.bak'
if (Test-Path -LiteralPath $lp) {
  Write-Output 'R9_LIVE_LOCK_PRESENT'
  Get-Content -LiteralPath $lp -Raw
} else { Write-Output 'R9_NO_LIVE_LOCK' }
if (Test-Path -LiteralPath $bak) { Write-Output 'R9_BAK_ALREADY_EXISTS' } else { Write-Output 'R9_BAK_ABSENT' }
Write-Output '=== PID CHECK (do not kill) ==='
$ids = @(50048,1496,48896,47064,50988,20640,36816)
# also try parse lock if present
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
    } else {
      if ($raw -match 'state=([^\r\n]+)') { Write-Output ('LOCK_STATE={0}' -f $Matches[1].Trim()) }
      if ($raw -match 'session=([^\r\n]+)') { Write-Output ('LOCK_SESSION={0}' -f $Matches[1].Trim()) }
      foreach ($n in @('runner_pid','codex_pid','lock_wrapper_pid','mcp_host_pid','mcp_for_blender_pid')) {
        if ($raw -match ("{0}=(\d+)" -f $n)) { $ids += [int]$Matches[1]; $lockPids += [int]$Matches[1] }
      }
    }
  } catch { Write-Output ('LOCK_PARSE_WARN ' + $_.Exception.Message) }
}
$ids = $ids | Select-Object -Unique
$aliveLockRelated = $false
foreach ($id in $ids) {
  $p = Get-Process -Id $id -ErrorAction SilentlyContinue
  $tag = 'OTHER'
  if ($lockPids -contains [int]$id) { $tag = 'R9_LOCK' }
  if ($id -eq 20640 -or $id -eq 36816) { $tag = 'LEFTOVER_DO_NOT_TOUCH' }
  if ($p) {
    Write-Output ('PID_ALIVE tag={0} pid={1} name={2}' -f $tag,$id,$p.Name)
    if ($tag -eq 'R9_LOCK') { $aliveLockRelated = $true }
  } else {
    Write-Output ('PID_DEAD tag={0} pid={1}' -f $tag,$id)
  }
}
Write-Output '=== PORT 9876 ==='
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) {
  $busy | ForEach-Object { Write-Output ('PORT_BUSY state={0} pid={1}' -f $_.State,$_.OwningProcess) }
} else { Write-Output 'PORT_9876_FREE' }
Write-Output '=== BLENDER ==='
$bl = Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) } } else { Write-Output 'NO_BLENDER' }
Write-Output '=== SAME-TASK LIVE INSTANCES (r9/r10 paths, no kill) ==='
$all = Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name,CommandLine
$hit = $false
foreach ($p in $all) {
  $cl = [string]$p.CommandLine
  if ($cl -match 'greybox_g1_flail_r9' -or $cl -match 'greybox_g1_flail_r10' -or $cl -match 'G1_FLAIL_r9' -or $cl -match 'G1_FLAIL_r10') {
    # ignore this inspect script itself
    if ($cl -match '_tmp_inspect_g1_flail_r10_pre') { continue }
    Write-Output ('TASK_PROC pid={0} ppid={1} name={2} cmd={3}' -f $p.ProcessId,$p.ParentProcessId,$p.Name,$cl)
    $hit = $true
  }
}
if (-not $hit) { Write-Output 'NO_SAME_TASK_LIVE_PROC' }
Write-Output '=== R9 FROZEN SHAs ==='
$expBlend='517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10'
$expExit='baf6953d5b727ff729482ee56aadad9baa50e86a80ec04084c6de4c3553dd579'
$expVal='165ea9dbf986938a197e213bda43bbb3091c35d1647be9ead90fa9a09e7db935'
$expAsk='30e642dd014900385269692363200625e72fc071b11ec0b8894b0cb44613ed4a'
$paths=@{
  'R9_BLEND' = (Join-Path $R9 'work\K2_006A01_greybox_g1_flail.blend');
  'R9_EXIT' = (Join-Path $R9 'EXIT_G1_FLAIL_r9.json');
  'R9_VAL' = (Join-Path $R9 'EXIT_G1_FLAIL_r9.validation.json');
  'R9_ASK' = (Join-Path $R9 'ASK_G1_FLAIL_r9.json')
}
$exps=@{ 'R9_BLEND'=$expBlend; 'R9_EXIT'=$expExit; 'R9_VAL'=$expVal; 'R9_ASK'=$expAsk }
$shaFail=$false
foreach ($k in @('R9_BLEND','R9_EXIT','R9_VAL','R9_ASK')) {
  $p=$paths[$k]
  $got=Get-Sha256 $p
  $fi=Get-Item -LiteralPath $p -ErrorAction SilentlyContinue
  $mt = if ($fi) { $fi.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss.fffzzz') } else { 'NA' }
  $ok = ($got -eq $exps[$k])
  if (-not $ok) { $shaFail=$true }
  Write-Output ('{0} sha={1} exp_ok={2} mtime={3} size={4}' -f $k,$got,$ok,$mt,$(if($fi){$fi.Length}else{0}))
}
if (Test-Path -LiteralPath (Join-Path $R9 'work\assets\C18')) { Write-Output 'R9_C18_OK' } else { Write-Output 'R9_C18_MISSING' }
if (Test-Path -LiteralPath (Join-Path $R9 'work\blendcache_K2_006A01_greybox_g1_flail')) { Write-Output 'R9_CACHE_OK' } else { Write-Output 'R9_CACHE_MISSING' }
Write-Output '=== R6 DETECTOR (read-only hash) ==='
$r6py = Join-Path $R6 '_mcp\r6_collision.py'
$expR6='3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902'
$gotR6=Get-Sha256 $r6py
Write-Output ('R6_COLLISION sha={0} exp_ok={1} path={2}' -f $gotR6,($gotR6 -eq $expR6),$r6py)
Write-Output '=== R10 W ==='
if (Test-Path -LiteralPath $W10) { Write-Output ('R10_W_ALREADY_EXISTS ' + $W10) } else { Write-Output 'R10_W_ABSENT' }
$blocked = $false
if ($aliveLockRelated) { Write-Output 'BLOCK_REASON live r9 lock process'; $blocked=$true }
if ($busy) { Write-Output 'BLOCK_REASON port 9876 busy'; $blocked=$true }
if ($bl) { Write-Output 'BLOCK_REASON blender running'; $blocked=$true }
if ($hit) { Write-Output 'BLOCK_REASON same-task live process'; $blocked=$true }
if ($shaFail) { Write-Output 'BLOCK_REASON r9 frozen sha mismatch' }
if ($blocked) { Write-Output 'PREFLIGHT_BLOCKED_LIVE_PROCESS'; exit 3 }
if ($shaFail) { Write-Output 'PREFLIGHT_BLOCKED_SHA'; exit 2 }
Write-Output 'PREFLIGHT_OK_DEAD_FREE'
exit 0
