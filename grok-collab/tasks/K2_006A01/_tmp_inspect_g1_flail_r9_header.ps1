$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9'
$R8='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
$R7='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7'
function Get-Sha256([string]$p) {
  if (-not (Test-Path -LiteralPath $p)) { return 'MISSING' }
  $sha = [System.Security.Cryptography.SHA256]::Create()
  $fs = [System.IO.File]::OpenRead($p)
  try { -join ($sha.ComputeHash($fs) | ForEach-Object { $_.ToString('x2') }) }
  finally { $fs.Dispose(); $sha.Dispose() }
}
Write-Output ('NOW={0}' -f (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'))
Write-Output '=== LOCK ==='
if (Test-Path "$W\RUNNING.lock") { Get-Content "$W\RUNNING.lock" -Raw } else { 'NO_LOCK' }
Write-Output '=== HEADER ==='
if (Test-Path "$W\logs\HEADER_G1_FLAIL_r9.txt") { Get-Content "$W\logs\HEADER_G1_FLAIL_r9.txt" -Raw } else { 'NO_HEADER' }
Write-Output '=== SESSION START ==='
if (Test-Path "$W\logs\SESSION_G1_FLAIL_r9_START.txt") { Get-Content "$W\logs\SESSION_G1_FLAIL_r9_START.txt" -Raw } else { 'NO_SESSION_START' }
Write-Output '=== runner_launch ==='
if (Test-Path "$W\logs\runner_launch.txt") { Get-Content "$W\logs\runner_launch.txt" -Raw }
Write-Output '=== blender_version.json ==='
if (Test-Path "$W\qa\blender_version.json") { Get-Content "$W\qa\blender_version.json" -Raw } else { 'NO_VERSION' }
Write-Output '=== host_ready ==='
if (Test-Path "$W\_mcp\state\host_ready.json") { Get-Content "$W\_mcp\state\host_ready.json" -Raw } else { 'NO_HOST_READY' }
Write-Output '=== host log tail ==='
$hlogs = Get-ChildItem "$W\logs\mcp_host_*.log" -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending
if ($hlogs) { Write-Output ('HOSTLOG ' + $hlogs[0].FullName); Get-Content $hlogs[0].FullName -Tail 20 }
Write-Output '=== SHAs ==='
$paths=@(
  "$W\work\K2_006A01_greybox_g1_flail.blend",
  "$R8\work\K2_006A01_greybox_g1_flail.blend",
  "$R8\EXIT_G1_FLAIL_r8.json",
  "$R8\EXIT_G1_FLAIL_r8.validation.json",
  "$R8\ASK_G1_FLAIL_r8.json",
  "$R7\work\K2_006A01_greybox_g1_flail.blend",
  "$R7\EXIT_G1_FLAIL_r7.json",
  "$R7\EXIT_G1_FLAIL_r7.validation.json",
  "$W\BRIEF.md",
  "$W\TASK.md",
  "$W\_rules\AGENTS.md",
  "$W\_rules\K2.md",
  "$W\ref\run_live_playback.py"
)
foreach ($p in $paths) { Write-Output ('SHA {0} {1}' -f (Get-Sha256 $p), $p) }
$zip='C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip'
$exe='C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
Write-Output ('SHA_ZIP {0} {1}' -f (Get-Sha256 $zip), $zip)
Write-Output ('EXE_EXISTS {0}' -f (Test-Path $exe))
Write-Output '=== R8 live lock? ==='
if (Test-Path "$R8\RUNNING.lock") { Write-Output 'R8_LIVE_LOCK_PRESENT'; Get-Content "$R8\RUNNING.lock" -Raw } else { Write-Output 'R8_NO_LIVE_LOCK' }
if (Test-Path "$R8\RUNNING.lock.g1_flail_r8_collected.bak") { Write-Output 'R8_BAK_PRESENT' }
Write-Output '=== PROCESSES ==='
if (Test-Path "$W\RUNNING.lock") {
  $lock = Get-Content "$W\RUNNING.lock" -Raw | ConvertFrom-Json
  $all = Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name,CommandLine,CreationDate
  $map = @{}
  foreach ($p in $all) { $map[[int]$p.ProcessId] = $p }
  function Show-Proc($id, $tag) {
    if ($map.ContainsKey([int]$id)) {
      $p=$map[[int]$id]
      Write-Output ('PROC {0} pid={1} ppid={2} name={3} created={4} cmd={5}' -f $tag,$p.ProcessId,$p.ParentProcessId,$p.Name,$p.CreationDate,$p.CommandLine)
    } else { Write-Output ('PROC {0} pid={1} DEAD' -f $tag,$id) }
  }
  Show-Proc $lock.runner_pid 'runner_lock'
  Show-Proc $lock.codex_pid 'codex_lock'
  function Get-Desc([int]$root) {
    $out=@()
    $q=New-Object System.Collections.Queue
    $q.Enqueue($root)
    $seen=@{}
    while ($q.Count -gt 0) {
      $id=[int]$q.Dequeue()
      if ($seen.ContainsKey($id)) { continue }
      $seen[$id]=$true
      foreach ($p in $all) {
        if ([int]$p.ParentProcessId -eq $id) { $out += $p; $q.Enqueue([int]$p.ProcessId) }
      }
    }
    return $out
  }
  Write-Output '=== TREE from runner ==='
  Get-Desc ([int]$lock.runner_pid) | ForEach-Object {
    Write-Output ('CHILD pid={0} ppid={1} name={2} cmd={3}' -f $_.ProcessId,$_.ParentProcessId,$_.Name,$_.CommandLine)
  }
  # also search codex.exe / blender / mcp
  Write-Output '=== MATCHING PROCESSES ==='
  foreach ($p in $all) {
    $cl = [string]$p.CommandLine
    $nm = [string]$p.Name
    if ($nm -match 'codex|blender|python' -or $cl -match 'g1_flail_r9|mcp-for-blender|factory-startup|gpt-6-astra') {
      if ($nm -eq 'codex' -or $cl -match 'g1_flail_r9' -or $cl -match 'factory-startup' -or $cl -match 'mcp-for-blender' -or $cl -match 'K2_006A01_greybox_g1_flail_r9') {
        Write-Output ('MATCH pid={0} ppid={1} name={2} cmd={3}' -f $p.ProcessId,$p.ParentProcessId,$p.Name,$p.CommandLine)
      }
    }
  }
}
Write-Output '=== PORT 9876 ==='
$busy = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } } else { Write-Output 'PORT9876_FREE' }
Write-Output '=== leftovers 20640/36816 (do not touch) ==='
foreach ($id in 20640,36816) {
  $p = Get-Process -Id $id -ErrorAction SilentlyContinue
  if ($p) { Write-Output ('LEFTOVER_ALIVE pid={0} name={1}' -f $id,$p.Name) } else { Write-Output ('LEFTOVER_DEAD pid={0}' -f $id) }
}
Write-Output 'INSPECT_DONE'
