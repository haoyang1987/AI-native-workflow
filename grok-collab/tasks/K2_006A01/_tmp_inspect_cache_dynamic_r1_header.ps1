$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
function Get-Sha256([string]$p) {
  if (-not (Test-Path -LiteralPath $p)) { return 'MISSING' }
  (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
}
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'))
Write-Output '=== SESSION_START ==='
$ss=Join-Path $W 'logs\SESSION_CACHE_DYNAMIC_r1_START.txt'
if (Test-Path $ss) { Get-Content $ss -Raw } else { 'NO_SESSION_START' }
Write-Output '=== LOCK ==='
Get-Content "$W\RUNNING.lock" -Raw
$j = Get-Content "$W\RUNNING.lock" -Raw | ConvertFrom-Json
$wrap=[int]$j.codex_pid
$run=[int]$j.runner_pid
function Show-Proc([int]$id, [string]$tag) {
  $p=Get-CimInstance Win32_Process -Filter ("ProcessId=" + $id) -ErrorAction SilentlyContinue
  if (-not $p) { Write-Output ("DEAD tag={0} pid={1}" -f $tag,$id); return }
  Write-Output ("ALIVE tag={0} pid={1} name={2} ppid={3} cmd={4}" -f $tag,$id,$p.Name,$p.ParentProcessId,$p.CommandLine)
}
Show-Proc $run 'RUNNER'
Show-Proc $wrap 'LOCK_CODEX_PID'
$all=Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name,CommandLine
foreach ($p in $all) {
  if ($p.ParentProcessId -eq $wrap -or $p.ParentProcessId -eq $run) {
    Write-Output ("CHILD pid={0} ppid={1} name={2} cmd={3}" -f $p.ProcessId,$p.ParentProcessId,$p.Name,$p.CommandLine)
  }
}
foreach ($p in $all) {
  $cl=[string]$p.CommandLine
  $nm=[string]$p.Name
  if (($nm -eq 'codex.exe' -or $cl -match 'cache_dynamic_r1' -or $cl -match 'CACHE_DYNAMIC') -and ($cl -notmatch '_tmp_inspect')) {
    Write-Output ("RELATED pid={0} ppid={1} name={2} cmd={3}" -f $p.ProcessId,$p.ParentProcessId,$nm,$cl)
  }
}
Write-Output '=== LEFTOVERS ==='
Show-Proc 20640 'LEFTOVER'
Show-Proc 36816 'LEFTOVER'
Write-Output '=== BLENDER / PORT ==='
$bl=Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { $bl | ForEach-Object { Write-Output ('BLENDER_RUNNING pid={0}' -f $_.Id) } } else { Write-Output 'NO_BLENDER' }
$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT_BUSY pid={0}' -f $_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }
if (Test-Path "$W\_mcp\state\host_ready.json") { Write-Output 'UNEXPECTED_HOST_READY' } else { Write-Output 'NO_HOST_READY' }
Write-Output '=== RULE SHAs ==='
Write-Output ('BRIEF ' + (Get-Sha256 "$W\BRIEF.md"))
Write-Output ('TASK ' + (Get-Sha256 "$W\TASK.md"))
Write-Output ('AGENTS ' + (Get-Sha256 "$W\_rules\AGENTS.md"))
Write-Output ('K2 ' + (Get-Sha256 "$W\_rules\K2.md"))
Write-Output ('CODEX_DISPATCH ' + (Get-Sha256 "$W\_rules\codex-dispatch.md"))
Write-Output ('GREYBOX ' + (Get-Sha256 "$W\_rules\blender-greybox-delivery.md"))
Write-Output ('PLAN ' + (Get-Sha256 "$W\_rules\PLAN_CACHE_DYNAMIC_r1.md"))
Write-Output ('PLAN_HTML ' + (Get-Sha256 "$W\_rules\PLAN_CACHE_DYNAMIC_r1.html"))
Write-Output '=== R10 FREEZE ==='
Write-Output ('R10_EXIT ' + (Get-Sha256 "$R10\EXIT_G1_FLAIL_r10.json"))
Write-Output ('R10_REOPEN ' + (Get-Sha256 "$R10\qa\cache_reopened.json"))
Write-Output ('R10_BLEND ' + (Get-Sha256 "$R10\work\K2_006A01_greybox_g1_flail.blend"))
if (Test-Path "$R10\RUNNING.lock") { Write-Output 'R10_LIVE_LOCK_REAPPEARED' } else { Write-Output 'R10_NO_LIVE_LOCK' }
Write-Output '=== PRE LOG ==='
if (Test-Path "$W\logs\PRE.out.log") { Get-Content "$W\logs\PRE.out.log" -Raw }
