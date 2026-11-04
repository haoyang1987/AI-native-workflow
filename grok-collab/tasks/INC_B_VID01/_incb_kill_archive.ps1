$ErrorActionPreference = 'Continue'
$gate = 'C:\Users\Administrator\inc_b_v0_2_4_gate'
function Kill-Tree([int]$RootPid) {
  if ($RootPid -le 0) { return }
  $children = Get-CimInstance Win32_Process | Where-Object { $_.ParentProcessId -eq $RootPid }
  foreach ($c in $children) {
    Kill-Tree -RootPid ([int]$c.ProcessId)
  }
  $p = Get-Process -Id $RootPid -ErrorAction SilentlyContinue
  if ($p) {
    Write-Host ("KILL PID={0} Name={1}" -f $RootPid, $p.ProcessName)
    Stop-Process -Id $RootPid -Force -ErrorAction SilentlyContinue
  } else {
    Write-Host ("SKIP PID={0} already gone" -f $RootPid)
  }
}

Write-Host '=== BEFORE kill ==='
foreach ($p in @(143964,149856,174412)) {
  $proc = Get-Process -Id $p -ErrorAction SilentlyContinue
  if ($proc) { Write-Host ("PID {0} ALIVE {1}" -f $p, $proc.ProcessName) } else { Write-Host ("PID {0} GONE" -f $p) }
}

# Extra children of wrapper
Get-CimInstance Win32_Process | Where-Object { $_.ParentProcessId -eq 143964 -or $_.ProcessId -eq 143964 } | ForEach-Object {
  Write-Host ("CHILD/SELF PID={0} PPID={1} Name={2} CMD={3}" -f $_.ProcessId, $_.ParentProcessId, $_.Name, $_.CommandLine)
}

Write-Host '=== KillTree wrapper 143964 (DO NOT touch 174412) ==='
Kill-Tree -RootPid 143964
Start-Sleep -Seconds 2

Write-Host '=== AFTER kill ==='
foreach ($p in @(143964,149856,174412,167012)) {
  $proc = Get-Process -Id $p -ErrorAction SilentlyContinue
  if ($proc) { Write-Host ("PID {0} STILL ALIVE {1}" -f $p, $proc.ProcessName) } else { Write-Host ("PID {0} GONE" -f $p) }
}

# Also check any leftover run_incb024_gate / codex for this gate
Write-Host '=== leftover gate processes ==='
Get-CimInstance Win32_Process | Where-Object {
  $_.CommandLine -and ($_.CommandLine -match 'run_incb024_gate|incb024_gate|_codex_attempt_incb024_gate')
} | ForEach-Object {
  Write-Host ("LEFTOVER PID={0} PPID={1} Name={2}" -f $_.ProcessId, $_.ParentProcessId, $_.Name)
  Write-Host ("CMD={0}" -f $_.CommandLine)
}

Write-Host '=== Archive to *_r3.* ==='
$stampNote = @"
STOPPED for JP1+Codex desktop restart
Asia/Shanghai: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
killed wrapper=143964 (KillTree); cmd=149856 was already gone
K2 wait 174412 NOT touched
reason: Clash node -> 日本-PRO-JP1 (Osaka); Codex/ChatGPT desktop restarted; assume egress marked causing false capacity
"@

# Write STOPPED note into runner log before rename
$runnerLog = Join-Path $gate 'codex_incb024_gate.runner.log'
if (Test-Path $runnerLog) {
  Add-Content -Path $runnerLog -Value ("`n==== STOPPED for JP1+Codex desktop restart @ {0} Asia/Shanghai ====`n{1}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $stampNote) -Encoding UTF8
}

# Files to archive if exist and not already _r3
$pairs = @(
  @('EXIT_incb024_gate.flag', 'EXIT_incb024_gate_r3.flag'),
  @('codex_incb024_gate.runner.log', 'codex_incb024_gate_r3.runner.log'),
  @('codex_incb024_gate.log', 'codex_incb024_gate_r3.log'),
  @('codex_incb024_gate.log.err', 'codex_incb024_gate_r3.log.err'),
  @('preflight_header_incb024_gate.txt', 'preflight_header_incb024_gate_r3.txt'),
  @('codex_incb024_gate_wrapper.pid', 'codex_incb024_gate_wrapper_r3.pid'),
  @('codex_incb024_gate_cmd.pid', 'codex_incb024_gate_cmd_r3.pid')
)
foreach ($pair in $pairs) {
  $src = Join-Path $gate $pair[0]
  $dst = Join-Path $gate $pair[1]
  if (Test-Path $src) {
    if (Test-Path $dst) {
      Write-Host ("WARN dest exists, will overwrite: {0}" -f $pair[1])
      Remove-Item $dst -Force
    }
    Move-Item -Path $src -Destination $dst -Force
    Write-Host ("ARCHIVED {0} -> {1}" -f $pair[0], $pair[1])
  } else {
    Write-Host ("MISS {0}" -f $pair[0])
  }
}

# Also write a STOPPED flag if no EXIT was present
$r3exit = Join-Path $gate 'EXIT_incb024_gate_r3.flag'
if (-not (Test-Path $r3exit)) {
  $body = @"
STOPPED
reason=STOPPED for JP1+Codex desktop restart
wrapper=143964
cmd=149856(already_gone)
at=$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss+08:00')
"@
  Set-Content -Path $r3exit -Value $body -Encoding UTF8
  Write-Host 'WROTE EXIT_incb024_gate_r3.flag STOPPED'
} else {
  Add-Content -Path $r3exit -Value ("`nNOTE: STOPPED for JP1+Codex desktop restart @ {0}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')) -Encoding UTF8
  Write-Host 'ANNOTATED existing EXIT_incb024_gate_r3.flag'
}

Write-Host '=== Backup and clear PC RUNNING.lock ==='
$lock = Join-Path $gate 'RUNNING.lock'
$bak = Join-Path $gate 'RUNNING.lock.r3.bak'
if (Test-Path $lock) {
  Copy-Item $lock $bak -Force
  Write-Host 'BACKED UP RUNNING.lock -> RUNNING.lock.r3.bak'
  Write-Host '--- lock content ---'
  Get-Content $lock -Raw
  Remove-Item $lock -Force
  Write-Host 'CLEARED PC RUNNING.lock'
} else {
  Write-Host 'PC RUNNING.lock already absent'
}

Write-Host '=== K2 still alive? ==='
$k2 = Get-Process -Id 174412 -ErrorAction SilentlyContinue
if ($k2) { Write-Host 'K2 174412 ALIVE OK' } else { Write-Host 'WARNING K2 174412 GONE' }

Write-Host '=== archive listing ==='
Get-ChildItem $gate | Where-Object { $_.Name -match '_r3|RUNNING' } | Select-Object Name,Length,LastWriteTime | Format-Table -AutoSize | Out-String -Width 200
