$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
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
Get-Content "$W\RUNNING.lock" -Raw
Write-Output '=== HEADER ==='
Get-Content "$W\logs\HEADER_G1_FLAIL_r8.txt" -Raw
Write-Output '=== SESSION START ==='
if (Test-Path "$W\logs\SESSION_G1_FLAIL_r8_START.txt") { Get-Content "$W\logs\SESSION_G1_FLAIL_r8_START.txt" -Raw } else { 'NO_SESSION_START' }
Write-Output '=== blender_version.json ==='
if (Test-Path "$W\qa\blender_version.json") { Get-Content "$W\qa\blender_version.json" -Raw } else { 'NO_VERSION' }
Write-Output '=== host_ready ==='
if (Test-Path "$W\_mcp\state\host_ready.json") { Get-Content "$W\_mcp\state\host_ready.json" -Raw }
Write-Output '=== SHAs ==='
$paths=@(
  "$W\work\K2_006A01_greybox_g1_flail.blend",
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
# blender zip
$zip='C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip'
$exe='C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
Write-Output ('SHA_ZIP {0} {1}' -f (Get-Sha256 $zip), $zip)
Write-Output ('EXE_EXISTS {0}' -f (Test-Path $exe))
Write-Output '=== PROCESSES lock pids and children ==='
$lock = Get-Content "$W\RUNNING.lock" -Raw | ConvertFrom-Json
$seed = @([int]$lock.runner_pid, [int]$lock.codex_pid)
# also host from host_ready
$all = Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name,CommandLine,CreationDate
# map
$map = @{}
foreach ($p in $all) { $map[[int]$p.ProcessId] = $p }
function Show-Proc($id, $tag) {
  if ($map.ContainsKey([int]$id)) {
    $p=$map[[int]$id]
    Write-Output ('PROC {0} pid={1} ppid={2} name={3} created={4} cmd={5}' -f $tag,$p.ProcessId,$p.ParentProcessId,$p.Name,$p.CreationDate,$p.CommandLine)
  } else {
    Write-Output ('PROC {0} pid={1} DEAD' -f $tag,$id)
  }
}
Show-Proc $lock.runner_pid 'runner_lock'
Show-Proc $lock.codex_pid 'codex_lock'
# children tree from runner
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
      if ([int]$p.ParentProcessId -eq $id) {
        $out += $p
        $q.Enqueue([int]$p.ProcessId)
      }
    }
  }
  return $out
}
Write-Output '=== TREE from runner ==='
Get-Desc ([int]$lock.runner_pid) | ForEach-Object {
  Write-Output ('CHILD pid={0} ppid={1} name={2} cmd={3}' -f $_.ProcessId,$_.ParentProcessId,$_.Name,$_.CommandLine)
}
Write-Output '=== TREE from lock.codex_pid ==='
Get-Desc ([int]$lock.codex_pid) | ForEach-Object {
  Write-Output ('CHILD pid={0} ppid={1} name={2} cmd={3}' -f $_.ProcessId,$_.ParentProcessId,$_.Name,$_.CommandLine)
}
Write-Output '=== blender / python / mcp / ffplay ==='
$all | Where-Object { $_.Name -match 'blender|python|mcp|ffplay|codex|cmd' -and ($_.CommandLine -match 'g1_flail_r8|9876|mcp-for-blender|factory-startup|blender-5.2.4|K2_006A01_greybox_g1_flail_r8|codex.exe') } | ForEach-Object {
  Write-Output ('MATCH pid={0} ppid={1} name={2} cmd={3}' -f $_.ProcessId,$_.ParentProcessId,$_.Name,$_.CommandLine)
}
Write-Output '=== leftover 20640/36816 ==='
Show-Proc 20640 'leftover_20640'
Show-Proc 36816 'leftover_36816'
Write-Output '=== ALL blender ==='
$all | Where-Object { $_.Name -match 'blender' } | ForEach-Object {
  Write-Output ('BLENDER pid={0} ppid={1} cmd={2}' -f $_.ProcessId,$_.ParentProcessId,$_.CommandLine)
}
Write-Output '=== PRIORITY / RESUME CHECK on r7 cmds ==='
$all | Where-Object { $_.CommandLine -and ($_.CommandLine -match 'g1_flail_r8|01a1e3a6|codex.exe exec') } | ForEach-Object {
  $c=$_.CommandLine
  $pri = $c -match 'priority'
  $res6 = $c -match '01a1e3a6|01a1e336'
  $resold = $c -match '01a1ddee|01a1dd77|01a1d8f4|01a1d5f0|01a1d58c'
  Write-Output ('CMDCHK pid={0} name={1} has_priority={2} resume_r6={3} resume_old={4}' -f $_.ProcessId,$_.Name,$pri,$res6,$resold)
  Write-Output ('CMDLINE {0}' -f $c)
}
Write-Output '=== PRE.out tail ==='
if (Test-Path "$W\logs\PRE.out.log") { Get-Content "$W\logs\PRE.out.log" -Tail 80 }
Write-Output '=== r6 write check (mtime of frozen) ==='
foreach ($p in @("$R7\work\K2_006A01_greybox_g1_flail.blend","$R7\EXIT_G1_FLAIL_r7.json","$R7\EXIT_G1_FLAIL_r7.validation.json")) {
  $i=Get-Item -LiteralPath $p
  Write-Output ('MTIME {0} {1}' -f $i.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss.fffzzz'), $p)
}
# port owners
Write-Output '=== 9876 owners ==='
Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue | ForEach-Object {
  Write-Output ('PORT state={0} pid={1}' -f $_.State,$_.OwningProcess)
}
# cache/c18 present in r7, and r6 still present
Write-Output ('R7_C18 {0}' -f (Test-Path "$W\work\assets\C18"))
Write-Output ('R7_CACHE {0}' -f (Test-Path "$W\work\blendcache_K2_006A01_greybox_g1_flail"))
Write-Output ('R6_C18 {0}' -f (Test-Path "$R7\work\assets\C18"))
Write-Output ('R6_CACHE {0}' -f (Test-Path "$R7\work\blendcache_K2_006A01_greybox_g1_flail"))
