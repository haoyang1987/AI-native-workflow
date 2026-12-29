$ErrorActionPreference = 'Continue'
$rd = 'C:\Users\Administrator\inc_b_v0_2_4_gate'
[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)

function Has-Utf8Seq([byte[]]$bytes, [byte[]]$seq) {
  for ($i=0; $i -le $bytes.Length - $seq.Length; $i++) {
    $ok = $true
    for ($j=0; $j -lt $seq.Length; $j++) { if ($bytes[$i+$j] -ne $seq[$j]) { $ok=$false; break } }
    if ($ok) { return $true }
  }
  return $false
}

# UTF-8 for 相对开局 / 相对出单
$seq1 = [byte[]](0xE7,0x9B,0xB8,0xE5,0xAF,0xB9,0xE5,0xBC,0x80,0xE5,0xB1,0x80)
$seq2 = [byte[]](0xE7,0x9B,0xB8,0xE5,0xAF,0xB9,0xE5,0x87,0xBA,0xE5,0x8D,0x95)

$pb = [IO.File]::ReadAllBytes("$rd\prompt_incb024_gate.txt")
$tb = [IO.File]::ReadAllBytes("$rd\TASK_GATE_incb024.md")
Write-Host ("PROMPT_BYTES=" + $pb.Length + " has_rel_start=" + (Has-Utf8Seq $pb $seq1) + " has_rel_order=" + (Has-Utf8Seq $pb $seq2))
Write-Host ("TASK_BYTES=" + $tb.Length + " has_rel_start=" + (Has-Utf8Seq $tb $seq1) + " has_rel_order=" + (Has-Utf8Seq $tb $seq2))

$wpid = (Get-Content "$rd\codex_incb024_gate_wrapper.pid" -Raw).Trim()
$cpid = if (Test-Path "$rd\codex_incb024_gate_cmd.pid") { (Get-Content "$rd\codex_incb024_gate_cmd.pid" -Raw).Trim() } else { '' }
Write-Host ("WRAPPER=" + $wpid + " CMD=" + $cpid)

# write PC lock
$started = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
$hb = Get-Date -Format 'yyyy-MM-ddTHH:mm:ss+08:00'
$lockObj = @{
  session = 'incb024_gate'
  phase = 'gate_r4_jp1_retry'
  note = 'JP1+Codex desktop restart; cleared locks; NEW session same-tier gpt-6.1-sol/max/default; no K2; no dual open; STOPPED r3 for JP1'
  wrapper = [int]$wpid
  cmd = if ($cpid) { [int]$cpid } else { 0 }
  model = 'gpt-6.1-sol'
  reasoning_effort = 'max'
  tier = 'default'
  heartbeat = $hb
  config_lock = 'C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E'
  dist_lock = '3DB6901918F40EF1F99D11D832A822C8CFF11E7CA17669599A5F4E8C526B915D'
  started = ($started + ' Asia/Shanghai')
}
$lockJson = ($lockObj | ConvertTo-Json -Compress)
[IO.File]::WriteAllText("$rd\RUNNING.lock", $lockJson + "`r`n", [Text.UTF8Encoding]::new($false))
Write-Host 'PC_LOCK_WRITTEN'
Write-Host $lockJson

# Observe up to ~90s for HEADER / capacity
$deadline = (Get-Date).AddSeconds(90)
$header = ''
$capHit = $false
$errSnap = ''
$sessionHint = ''
while ((Get-Date) -lt $deadline) {
  Start-Sleep -Seconds 5
  if (Test-Path "$rd\preflight_header_incb024_gate.txt") {
    $header = Get-Content "$rd\preflight_header_incb024_gate.txt" -Raw -ErrorAction SilentlyContinue
  }
  if (Test-Path "$rd\codex_incb024_gate.runner.log") {
    $rlog = Get-Content "$rd\codex_incb024_gate.runner.log" -Raw -ErrorAction SilentlyContinue
    if ($rlog -match 'capacity|HEADER') { }
  }
  if (Test-Path "$rd\codex_incb024_gate.log.err") {
    $errBytes = [IO.File]::ReadAllBytes("$rd\codex_incb024_gate.log.err")
    if ($errBytes.Length -gt 0) {
      $errSnap = [Text.Encoding]::UTF8.GetString($errBytes)
      if ($errSnap -match 'at capacity|rate limit|too many requests|\b429\b|overloaded') { $capHit = $true }
      $m = [regex]::Match($errSnap, 'session[_ ]?id[=: ]+([0-9a-fA-F-]{20,})')
      if (-not $m.Success) { $m = [regex]::Match($errSnap, '(?m)^session id:\s*(\S+)') }
      if (-not $m.Success) { $m = [regex]::Match($errSnap, 'thread_id[=: ]+([0-9a-fA-F-]{20,})') }
      if ($m.Success) { $sessionHint = $m.Groups[1].Value }
    }
  }
  # also check cmd still alive
  $cmdAlive = $false
  if ($cpid) { $cmdAlive = [bool](Get-Process -Id $cpid -ErrorAction SilentlyContinue) }
  $wrapAlive = [bool](Get-Process -Id $wpid -ErrorAction SilentlyContinue)
  Write-Host ("t=" + (Get-Date -Format 'HH:mm:ss') + " wrapAlive=" + $wrapAlive + " cmdAlive=" + $cmdAlive + " headerLen=" + ($(if($header){$header.Length}else{0})) + " errLen=" + ($(if(Test-Path "$rd\codex_incb024_gate.log.err"){(Get-Item "$rd\codex_incb024_gate.log.err").Length}else{0})) + " capHit=" + $capHit)

  if ($header -and $header.Trim().Length -gt 0) {
    # got header; continue a bit more to see instant capacity
    if ($capHit) { break }
    # if cmd already exited after header, break with result
    if (-not $cmdAlive -and ((Get-Date) -gt (Get-Date).AddSeconds(-50))) { }
  }
}

Write-Host '=== FINAL HEADER ==='
if (Test-Path "$rd\preflight_header_incb024_gate.txt") { Get-Content "$rd\preflight_header_incb024_gate.txt" -Raw } else { Write-Host '(no preflight_header yet)' }
Write-Host '=== RUNNER LOG ==='
Get-Content "$rd\codex_incb024_gate.runner.log" -Raw
Write-Host '=== ERR TAIL ==='
if (Test-Path "$rd\codex_incb024_gate.log.err") {
  $err = Get-Content "$rd\codex_incb024_gate.log.err" -Raw -ErrorAction SilentlyContinue
  if ($err.Length -gt 4000) { $err.Substring($err.Length-4000) } else { $err }
}
Write-Host '=== CAP_HIT ==='
Write-Host ("capHit=" + $capHit)
Write-Host ("sessionHint=" + $sessionHint)

# refresh cmd pid
if (Test-Path "$rd\codex_incb024_gate_cmd.pid") { Write-Host ("CMD_NOW=" + (Get-Content "$rd\codex_incb024_gate_cmd.pid" -Raw).Trim()) }
foreach ($p in @($wpid)) {
  $proc = Get-Process -Id $p -ErrorAction SilentlyContinue
  if ($proc) { Write-Host ("WRAPPER_ALIVE " + $p) } else { Write-Host ("WRAPPER_GONE " + $p) }
}
# look for session files / jsonl
Write-Host '=== session search ==='
Get-ChildItem 'C:\Users\Administrator\.codex\sessions' -Recurse -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 8 FullName, LastWriteTime, Length | Format-Table -AutoSize | Out-String -Width 220
