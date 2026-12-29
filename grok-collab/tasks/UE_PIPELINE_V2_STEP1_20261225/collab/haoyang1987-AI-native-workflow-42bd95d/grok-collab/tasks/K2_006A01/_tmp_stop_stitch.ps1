$ErrorActionPreference = 'Continue'
$W = 'C:\Users\Administrator\k2_replica\K2_006A01_stitch'
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$voidDir = Join-Path $W ("voided_" + $stamp)
New-Item -ItemType Directory -Path $voidDir -Force | Out-Null

$procs = @(Get-CimInstance Win32_Process)
$stitchIds = New-Object 'System.Collections.Generic.HashSet[int]'
foreach ($p in $procs) {
  $cl = [string]$p.CommandLine
  if ($cl -and $cl -match 'K2_006A01_stitch') { [void]$stitchIds.Add([int]$p.ProcessId) }
}
$changed = $true
while ($changed) {
  $changed = $false
  foreach ($p in $procs) {
    $pid = [int]$p.ProcessId
    $ppid = [int]$p.ParentProcessId
    if ($stitchIds.Contains($ppid) -and -not $stitchIds.Contains($pid)) {
      $name = [string]$p.Name
      $cl = [string]$p.CommandLine
      if ($cl -match 'K2_007A01' -or $name -match 'blender') { continue }
      [void]$stitchIds.Add($pid)
      $changed = $true
    }
  }
}

$blocked = @()
foreach ($p in $procs) {
  if ($stitchIds.Contains([int]$p.ProcessId)) {
    $cl = [string]$p.CommandLine
    $name = [string]$p.Name
    if ($cl -match 'K2_007A01' -or $name -match 'blender' -or $cl -match 'mcp-for-blender' -or $cl -match 'mcp_bg_host') {
      $blocked += $p.ProcessId
    }
  }
}
if ($blocked.Count -gt 0) {
  Write-Host ('ABORT_SAFETY ' + ($blocked -join ','))
  exit 2
}
if ($stitchIds.Count -eq 0) { Write-Host 'NO_STITCH_PROCS' }

Write-Host ('STITCH_PIDS ' + ((@($stitchIds) | Sort-Object) -join ','))

$toVoid = @(
  (Join-Path $W 'EXIT_STITCH.json'),
  (Join-Path $W 'out\K2_006A01_full_0-40.mp4'),
  (Join-Path $W 'STATUS.md'),
  (Join-Path $W 'qa\ffprobe_full.json'),
  (Join-Path $W 'qa\stitch_seams.json')
)
foreach ($f in $toVoid) {
  if (Test-Path $f) {
    $dest = Join-Path $voidDir (Split-Path $f -Leaf)
    Move-Item -LiteralPath $f -Destination $dest -Force
    Write-Host ('VOIDED ' + $f + ' -> ' + $dest)
  }
}
$when = Get-Date -Format 'yyyy-MM-ddTHH:mm:ssK'
$note = "STITCH_VOID`r`nreason: cancelled by Jarvis after 2026-11-12 09:28 camera/physics change; stitch output voided.`r`nwhen: $when`r`nmoved_to: $voidDir"
Set-Content -Path (Join-Path $W 'STITCH_VOID.txt') -Value $note -Encoding ASCII
Write-Host 'VOID_NOTE_WRITTEN'

$remain = New-Object 'System.Collections.Generic.HashSet[int]'
foreach ($id in $stitchIds) { [void]$remain.Add($id) }
$ordered = New-Object 'System.Collections.Generic.List[int]'
while ($remain.Count -gt 0) {
  $leaves = @()
  foreach ($id in @($remain)) {
    $hasChild = $false
    foreach ($p in $procs) {
      if ($remain.Contains([int]$p.ProcessId) -and [int]$p.ParentProcessId -eq $id) { $hasChild = $true; break }
    }
    if (-not $hasChild) { $leaves += $id }
  }
  if ($leaves.Count -eq 0) { $leaves = @($remain) }
  foreach ($id in $leaves) { $ordered.Add($id); [void]$remain.Remove($id) }
}

foreach ($id in $ordered) {
  $p = $procs | Where-Object { $_.ProcessId -eq $id } | Select-Object -First 1
  Write-Host ('STOP PID=' + $id + ' NAME=' + $p.Name)
  try {
    Stop-Process -Id $id -Force -ErrorAction Stop
    Write-Host ('STOPPED ' + $id)
  } catch {
    Write-Host ('STOP_FAIL ' + $id + ' ' + $_.Exception.Message)
  }
}

Start-Sleep -Seconds 2

$lock = Join-Path $W 'RUNNING.lock'
if (Test-Path $lock) {
  Copy-Item $lock (Join-Path $voidDir 'RUNNING.lock.bak') -Force
  Remove-Item $lock -Force
  Write-Host 'LOCK_REMOVED'
} else {
  Write-Host 'LOCK_ALREADY_GONE'
}

Write-Host '=== post-stop stitch procs ==='
$left = 0
Get-CimInstance Win32_Process | Where-Object {
  $cl = [string]$_.CommandLine
  ($cl -and $cl -match 'K2_006A01_stitch') -or (@(40000,31464,20668,4448) -contains $_.ProcessId)
} | ForEach-Object {
  $left++
  $cl = [string]$_.CommandLine
  if ($cl.Length -gt 180) { $cl = $cl.Substring(0,180) }
  Write-Host ('STILL PID=' + $_.ProcessId + ' NAME=' + $_.Name + ' CL=' + $cl)
}
if ($left -eq 0) { Write-Host 'STITCH_PROCS_CLEAR' }

Write-Host '=== 007 still up? ==='
foreach ($id in @(29956,37280,36840,37316,9440,33444,35224)) {
  $q = Get-Process -Id $id -ErrorAction SilentlyContinue
  if ($q) { Write-Host ('007_ALIVE ' + $id + ' ' + $q.ProcessName) } else { Write-Host ('007_MISSING ' + $id) }
}
$lock7 = 'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\RUNNING.lock'
if (Test-Path $lock7) { Write-Host '007_LOCK_OK' } else { Write-Host '007_LOCK_GONE' }
Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue | ForEach-Object {
  Write-Host ('PORT9876 state=' + $_.State + ' pid=' + $_.OwningProcess)
}
Write-Host 'STOP_DONE'
