$ErrorActionPreference = 'Continue'
$rd = 'C:\Users\Administrator\inc_b_v0_2_4_gate'
[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)

Write-Host '=== UTF8 check prompt ==='
$bytes = [IO.File]::ReadAllBytes("$rd\prompt_incb024_gate.txt")
$txt = [Text.Encoding]::UTF8.GetString($bytes)
if ($txt -match '相对开局' -and $txt -match '相对出单') { Write-Host 'PROMPT_UTF8_OK' } else { Write-Host 'PROMPT_UTF8_BAD'; Write-Host ($txt.Substring([Math]::Max(0,$txt.IndexOf('STATUS') ), 200)) }

$tbytes = [IO.File]::ReadAllBytes("$rd\TASK_GATE_incb024.md")
$tt = [Text.Encoding]::UTF8.GetString($tbytes)
if ($tt -match '相对开局' -and $tt -match '相对出单') { Write-Host 'TASK_UTF8_OK' } else { Write-Host 'TASK_UTF8_BAD' }

Write-Host '=== no leftover gate wrapper ==='
$leftover = Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -and ($_.CommandLine -match 'run_incb024_gate\.ps1') }
if ($leftover) { $leftover | ForEach-Object { Write-Host ("LEFTOVER " + $_.ProcessId) }; exit 2 } else { Write-Host 'NO_LEFTOVER_GATE' }

Write-Host '=== K2 ==='
$k2 = Get-Process -Id 174412 -ErrorAction SilentlyContinue
if ($k2) { Write-Host 'K2_ALIVE' } else { Write-Host 'K2_GONE' }

Write-Host '=== locks before start ==='
if (Test-Path "$rd\RUNNING.lock") { Write-Host 'PC_LOCK_STILL_EXISTS'; Get-Content "$rd\RUNNING.lock" -Raw; exit 3 } else { Write-Host 'PC_LOCK_CLEAR' }

Write-Host '=== start gate ==='
$out = & powershell -NoProfile -ExecutionPolicy Bypass -File "$rd\_start_incb024_gate.ps1"
Write-Host $out
Start-Sleep -Seconds 3

$wpid = $null
if (Test-Path "$rd\codex_incb024_gate_wrapper.pid") { $wpid = (Get-Content "$rd\codex_incb024_gate_wrapper.pid" -Raw).Trim(); Write-Host ("WRAPPER=" + $wpid) }
$cpid = $null
if (Test-Path "$rd\codex_incb024_gate_cmd.pid") { $cpid = (Get-Content "$rd\codex_incb024_gate_cmd.pid" -Raw).Trim(); Write-Host ("CMD=" + $cpid) }

# process check
foreach ($p in @($wpid, $cpid)) {
  if ($p) {
    $proc = Get-Process -Id $p -ErrorAction SilentlyContinue
    if ($proc) { Write-Host ("PID {0} ALIVE {1}" -f $p, $proc.ProcessName) } else { Write-Host ("PID {0} NOT_YET_OR_GONE" -f $p) }
  }
}

Write-Host '=== early runner log ==='
if (Test-Path "$rd\codex_incb024_gate.runner.log") { Get-Content "$rd\codex_incb024_gate.runner.log" -Raw }
Write-Host '=== DONE_START ==='
