$ErrorActionPreference = 'Continue'
$rd = 'C:\Users\Administrator\inc_b_v0_2_4_gate'
Write-Host '=== date ==='
Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
Write-Host '=== pids ==='
foreach ($p in @(180756,147424,174412)) {
  $proc = Get-Process -Id $p -ErrorAction SilentlyContinue
  if ($proc) { Write-Host ("PID {0} ALIVE {1}" -f $p, $proc.ProcessName) } else { Write-Host ("PID {0} GONE" -f $p) }
}
Write-Host '=== current cmd pid file ==='
if (Test-Path "$rd\codex_incb024_gate_cmd.pid") { Get-Content "$rd\codex_incb024_gate_cmd.pid" -Raw }
Write-Host '=== runner log full ==='
Get-Content "$rd\codex_incb024_gate.runner.log" -Raw
Write-Host '=== header ==='
Get-Content "$rd\preflight_header_incb024_gate.txt" -Raw
Write-Host '=== lock ==='
Get-Content "$rd\RUNNING.lock" -Raw
Write-Host '=== EXIT? ==='
if (Test-Path "$rd\EXIT_incb024_gate.flag") { Get-Content "$rd\EXIT_incb024_gate.flag" -Raw } else { Write-Host 'no EXIT yet' }
Write-Host '=== r3 exit ==='
Get-Content "$rd\EXIT_incb024_gate_r3.flag" -Raw
# update PC lock with session + capacity observation
$hb = Get-Date -Format 'yyyy-MM-ddTHH:mm:ss+08:00'
$wpid = (Get-Content "$rd\codex_incb024_gate_wrapper.pid" -Raw).Trim()
$cpid = if (Test-Path "$rd\codex_incb024_gate_cmd.pid") { (Get-Content "$rd\codex_incb024_gate_cmd.pid" -Raw).Trim() } else { '0' }
$lockObj = [ordered]@{
  session = 'incb024_gate'
  phase = 'gate_r4_jp1_retry'
  note = 'JP1+Codex desktop restart; new session; HEADER ok; NOT instant capacity — hit capacity ~68s after HEADER after ~33933 tokens; WAIT600 same-tier'
  wrapper = [int]$wpid
  cmd = [int]$cpid
  model = 'gpt-6.1-sol'
  reasoning_effort = 'max'
  tier = 'default'
  codex_session = '01a19ce1-b553-7413-99ee-5ce2c1c69c2f'
  HEADER = 'HEADER r1 model=gpt-6.1-sol reasoning_effort=max 2026-11-02T23:30:14.6590966+08:00'
  capacity = 'hit_after_work_not_instant'
  heartbeat = $hb
  config_lock = 'C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E'
  dist_lock = '3DB6901918F40EF1F99D11D832A822C8CFF11E7CA17669599A5F4E8C526B915D'
  started = '2026-11-02 23:29:59 Asia/Shanghai'
}
$json = ($lockObj | ConvertTo-Json -Compress)
[IO.File]::WriteAllText("$rd\RUNNING.lock", $json + "`r`n", [Text.UTF8Encoding]::new($false))
Write-Host '=== updated lock ==='
Get-Content "$rd\RUNNING.lock" -Raw
# related processes for gate
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -and ($_.CommandLine -match 'run_incb024_gate|WAIT|_codex_attempt_incb024') } | ForEach-Object {
  Write-Host ("PROC PID={0} PPID={1} Name={2}" -f $_.ProcessId, $_.ParentProcessId, $_.Name)
  Write-Host ("CMD={0}" -f $_.CommandLine.Substring(0, [Math]::Min(200, $_.CommandLine.Length)))
}
