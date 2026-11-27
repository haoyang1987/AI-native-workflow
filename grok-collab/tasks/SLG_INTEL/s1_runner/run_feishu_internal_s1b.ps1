# SLG_INTEL feishu_internal S1 takeover runner (s1b). ASCII only.
# Takes over from run_feishu_internal_s1.ps1 (sha d591266f...) during phase A: adopts the running
# Codex A process (cmd pid), then runs phase B with Jarvis four hard gates, then resumes the same
# session for phase C. gpt-6.1-sol / max / default / workspace-write / hop=1. No priority.
# Gates (any fail -> no pull, record PARTIAL):
#  G1 path+SHA lock: only scripts listed in READY; set of scripts under W must equal READY set; SHA re-hashed right before each run.
#  G2 whitelist: lark-cli only via gate shim (node.exe on PATH) allowing im +chat-search/+chat-list/+chat-messages-list/+messages-mget/+threads-messages-list;
#     writes only under W\raw, W\state, W\evidence (snapshot diff).
#  G3 at most two runs; no resident process (descendants killed, recorded); no scheduled task (before/after diff).
#  G4 no login-state access (static scan + Codex log grep); token-like strings redacted in raw/state/evidence/logs BEFORE hashing.
param([int]$adoptCmdPid = 0, [string]$adoptSession = '', [string]$aStarted = '', [string]$deadlineIso = '', [int]$oldWrapperPid = 0)
$model = 'gpt-6.1-sol'; $effort = 'max'
$rd      = 'C:\Users\Administrator\agent_autoloop_install\runner_feishu_internal'
$rt      = 'feishu_internal_s1'
$W       = "$rd\feishu_internal"
$log     = "$rd\codex_$rt.log"
$rlog    = "$rd\codex_$rt.runner.log"
$err     = "$rd\codex_$rt.log.err"
$flag    = "$rd\EXIT_feishu_internal_s1.flag"
$lock    = "$rd\RUNNING.lock"
$rootLock = 'C:\Users\Administrator\agent_autoloop_install\RUNNING.lock'
$promptC = "$rd\prompt_feishu_internal_s1_finish_v2.md"
$sesf    = "$rd\session_$rt.txt"
$ready   = "$rd\S1_READY.json"
$pdone   = "$rd\PULL_DONE_s1.json"
$evd     = "$rd\evidence\s1"
$gateDir = "$rd\gate"
$shim    = "$gateDir\node.exe"
$gateLog = "$evd\lark_gate_commands.log"
$exe     = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$larkCmd = 'C:\Users\Administrator\AppData\Roaming\npm\lark-cli.cmd'
$realNode = 'C:\Users\Administrator\tools\node-v24.22.0-win-x64\node.exe'
$larkBin = 'C:\Users\Administrator\AppData\Roaming\npm\node_modules\@larksuite\cli\bin\lark-cli.exe'
$shimNeed = 'b0fdb719c4e1dde405d3971040b5134550d1ebe53c21d080960816be25ee0870'
$env:PATH = $gateDir + ';C:\Users\Administrator\AppData\Roaming\npm;C:\Users\Administrator\tools\node-v24.22.0-win-x64;' + $env:PATH
$env:S1_GATE_LOG = $gateLog
$limA = 50; $limC = 12; $limPull = 10; $maxRuns = 2
$ascii = New-Object System.Text.ASCIIEncoding
$utf8n = New-Object System.Text.UTF8Encoding($false)
$t0 = if ($aStarted) { [datetime]::Parse($aStarted) } else { Get-Date }
$started = $t0.ToString('o')
$deadline = if ($deadlineIso) { [datetime]::Parse($deadlineIso) } else { (Get-Date).AddMinutes(80) }
$script:phase = 'A'; $script:secretHit = $false; $script:violations = @(); $script:redactions = @()
$tokRe = '(?i)(access_token|refresh_token|app_secret|app_access_token|tenant_access_token)(["'']?\s*[:=]\s*["'']?)[^"''\s,}]+|Bearer\s+[A-Za-z0-9._\-]{10,}|\b(?:u|t|a|ur)-[A-Za-z0-9_\-\.]{30,}'
function L([string]$s) { [IO.File]::AppendAllText($rlog, $s + "`r`n", $ascii) }
function Sha([string]$p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() }
function CurSess { if (Test-Path $sesf) { (Get-Content $sesf -Raw).Trim() } else { 'pending' } }
function WLock([string]$sess) {
  $t = "session=$sess`r`npid=$PID`r`nrunner=run_feishu_internal_s1b.ps1`r`nstage=feishu_internal_s1`r`nphase=$($script:phase)`r`ntask=SLG_INTEL`r`nmodel=$model`r`neffort=$effort`r`ntier=default`r`nmachine=BJQJPC-0853`r`nmachineId=d812de87-cbd5-4df2-999c-d02ba6616ca1`r`nhop=1`r`nstate=running`r`nsandbox=workspace-write`r`nstarted=$started`r`ndeadline=" + $deadline.ToString('o') + "`r`nheartbeat=" + (Get-Date -Format o) + "`r`n"
  [IO.File]::WriteAllText($lock, $t, $ascii); [IO.File]::WriteAllText($rootLock, $t, $ascii)
}
function KillTree([int]$id) { Get-CimInstance Win32_Process -Filter "ParentProcessId=$id" | ForEach-Object { KillTree $_.ProcessId }; Stop-Process -Id $id -Force -ErrorAction SilentlyContinue }
function ReadShared([string]$p) { if (-not (Test-Path $p)) { return ,[byte[]]@() }; $fs = New-Object IO.FileStream($p, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite); $bytes = New-Object byte[] ([Math]::Max(0,$fs.Length)); if ($bytes.Length -gt 0) { $null = $fs.Read($bytes, 0, $bytes.Length) }; $fs.Close(); return ,$bytes }
function Unlock { foreach ($k in @($lock, $rootLock)) { if ((Test-Path $k) -and ((Get-Content $k -Raw) -match "pid=$PID")) { Remove-Item $k -Force -ErrorAction SilentlyContinue } } }
function Remaining { ($deadline - (Get-Date)).TotalMinutes }
function Fin([string]$kind, [string]$why, [int]$code) {
  $s = $kind + ' ' + (Get-Date -Format o) + ' runner_s1b:' + $why
  $body = $s + "`r`nsession=" + (CurSess) + "`r`nstage=feishu_internal_s1`r`nphase=$($script:phase)`r`nmodel=$model effort=$effort tier=default`r`nsandbox=workspace-write hop=1`r`nrunner_log=$rlog`r`n"
  L ('EXIT ' + $s)
  if (-not (Test-Path $flag)) { [IO.File]::WriteAllText($flag, $body, $ascii) }
  Unlock; exit $code
}
function Redact([string]$f) {
  if (-not (Test-Path -LiteralPath $f)) { return }
  $t = [IO.File]::ReadAllText($f, [Text.Encoding]::UTF8)
  if ($t -match $tokRe) {
    $n = ([regex]::Matches($t, $tokRe)).Count
    $t2 = [regex]::Replace($t, $tokRe, '***REDACTED_BY_RUNNER***')
    [IO.File]::WriteAllText($f, $t2, $utf8n); $script:secretHit = $true
    $script:redactions += [ordered]@{ path = $f; matches = $n }; L "REDACTED $n in $f"
  }
}
function Snap([string]$root) {
  $h = @{}
  Get-ChildItem $root -Recurse -File -Force -ErrorAction SilentlyContinue | ForEach-Object { $h[$_.FullName] = ('' + $_.Length + '|' + $_.LastWriteTimeUtc.Ticks) }
  return $h
}
function Descendants([int]$root, $all) {
  $out = @(); $q = New-Object System.Collections.Queue; $q.Enqueue($root)
  while ($q.Count -gt 0) { $x = $q.Dequeue(); foreach ($c in $all) { if ($c.ParentProcessId -eq $x -and $c.ProcessId -ne $x) { $out += $c; $q.Enqueue([int]$c.ProcessId) } } }
  return $out
}

# Watch a cmd/codex process until exit. Header check only for phase C (phase A header already verified by s1 runner).
function WatchCodex([System.Diagnostics.Process]$p, [string]$tag, [int]$limitMin, [datetime]$st, [long]$off, [bool]$checkHdr) {
  $hdrSeen = -not $checkHdr; $lastHb = Get-Date
  while (-not $p.HasExited) {
    $null = $p.WaitForExit(15000)
    if (-not $hdrSeen) {
      $b = ReadShared $err
      if ($b.Length -gt $off) {
        $txt = [Text.Encoding]::UTF8.GetString($b, [int]$off, [int]($b.Length - $off))
        $mm = [regex]::Match($txt, '(?m)^model:\s*(\S+)'); $me = [regex]::Match($txt, '(?m)^reasoning effort:\s*(\S+)'); $sb = [regex]::Match($txt, '(?m)^sandbox:\s*(\S+)'); $si = [regex]::Match($txt, '(?m)^session id:\s*(\S+)')
        if ($mm.Success -and $me.Success) {
          $hdrSeen = $true
          $hl = "HEADER $tag model=" + $mm.Groups[1].Value + ' reasoning_effort=' + $me.Groups[1].Value + ' sandbox=' + $sb.Groups[1].Value + ' session=' + $si.Groups[1].Value + ' ' + (Get-Date -Format o); L $hl
          if ($mm.Groups[1].Value -ne $model -or $me.Groups[1].Value -ne $effort -or ($sb.Success -and $sb.Groups[1].Value -ne 'workspace-write')) { L ('HEADER_MISMATCH -> kill ' + $hl); KillTree $p.Id; Fin 'FAIL' ('MODEL_HEADER_MISMATCH ' + $hl) 5 }
        }
      }
    }
    if (((Get-Date) - $lastHb).TotalMinutes -ge 10) { WLock (CurSess); $lastHb = Get-Date; L ('HEARTBEAT ' + (Get-Date -Format o)) }
    if (((Get-Date) - $st).TotalMinutes -gt $limitMin -or (Remaining) -le 0) { L "TIMEOUT $tag -> kill"; KillTree $p.Id; break }
  }
  $p.WaitForExit()
}

function RunPull([string]$entry, [string]$since, [string]$until, [string]$tag, [int]$limitMin, $readyFiles) {
  # G1: re-hash immediately before execution
  foreach ($f in $readyFiles) { if ((Sha $f.path) -ne $f.sha256) { $script:violations += "G1_sha_changed_before_$tag"; L "G1 FAIL sha changed $($f.path)"; return $null } }
  if ((Sha $shim) -ne $shimNeed) { $script:violations += "G2_shim_changed_before_$tag"; L 'G2 FAIL shim sha changed'; return $null }
  $so = "$evd\pull_$tag.stdout.log"; $se = "$evd\pull_$tag.stderr.log"
  $tasksBefore = @(Get-ScheduledTask -ErrorAction SilentlyContinue | ForEach-Object { $_.TaskPath + $_.TaskName })
  $snapW = Snap $W; $snapRd = @{}; Get-ChildItem $rd -File -Force | ForEach-Object { $snapRd[$_.FullName] = ('' + $_.Length + '|' + $_.LastWriteTimeUtc.Ticks) }
  $a = @('-NoProfile','-NonInteractive','-ExecutionPolicy','Bypass','-File',$entry,'-Root',$W,'-Since',$since,'-Until',$until,'-Tag',$tag)
  L ("PULL $tag start " + (Get-Date -Format o) + " limitMin=$limitMin")
  [IO.File]::AppendAllText($gateLog, (Get-Date -Format o) + " RUN $tag powershell -File <entry> -Root <W> -Since $since -Until $until -Tag $tag`r`n", $utf8n)
  $st = Get-Date
  $p = Start-Process -FilePath 'C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe' -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput $so -RedirectStandardError $se
  $null = $p.Handle; $to = $false; $lastHb = Get-Date; $seen = @{}
  $okImg = @('powershell.exe','cmd.exe','conhost.exe','node.exe','lark-cli.exe','chcp.com')
  while (-not $p.HasExited) {
    $null = $p.WaitForExit(700)
    $all = @(Get-CimInstance Win32_Process -Property ProcessId,ParentProcessId,Name,ExecutablePath -ErrorAction SilentlyContinue)
    foreach ($d in (Descendants $p.Id $all)) {
      $seen[[int]$d.ProcessId] = 1
      $nm = ([string]$d.Name).ToLower(); $ep = ([string]$d.ExecutablePath).ToLower()
      $bad = ''
      if ($okImg -notcontains $nm) { $bad = 'G2_unexpected_process_' + $nm }
      elseif ($nm -eq 'node.exe' -and $ep -and $ep -ne $shim.ToLower() -and $ep -ne $realNode.ToLower()) { $bad = 'G2_node_not_gated' }
      elseif ($nm -eq 'node.exe' -and $ep -eq $realNode.ToLower()) { $par = $all | Where-Object { $_.ProcessId -eq $d.ParentProcessId }; if (-not $par -or ([string]$par.ExecutablePath).ToLower() -ne $shim.ToLower()) { $bad = 'G2_real_node_without_gate' } }
      elseif ($nm -eq 'lark-cli.exe') { $par = $all | Where-Object { $_.ProcessId -eq $d.ParentProcessId }; if (-not $par -or ([string]$par.ExecutablePath).ToLower() -ne $realNode.ToLower()) { $bad = 'G2_lark_bin_direct' } }
      if ($bad) { $script:violations += $bad; L "VIOLATION $bad pid=$($d.ProcessId) -> kill run"; KillTree $p.Id; break }
    }
    if (((Get-Date) - $lastHb).TotalMinutes -ge 10) { WLock (CurSess); $lastHb = Get-Date; L ('HEARTBEAT ' + (Get-Date -Format o)) }
    if (((Get-Date) - $st).TotalMinutes -gt $limitMin) { $to = $true; L "PULL $tag TIMEOUT -> kill"; KillTree $p.Id; break }
  }
  $p.WaitForExit(); $code = $p.ExitCode
  # G3: no resident processes
  $resid = @(); foreach ($k in $seen.Keys) { $pp = Get-Process -Id $k -ErrorAction SilentlyContinue; if ($pp) { $resid += ('' + $k + ':' + $pp.ProcessName); Stop-Process -Id $k -Force -ErrorAction SilentlyContinue } }
  if ($resid.Count -gt 0) { $script:violations += "G3_resident_process_$tag"; L ('RESIDENT killed ' + ($resid -join ',')) }
  $tasksAfter = @(Get-ScheduledTask -ErrorAction SilentlyContinue | ForEach-Object { $_.TaskPath + $_.TaskName })
  $newTasks = @($tasksAfter | Where-Object { $tasksBefore -notcontains $_ })
  foreach ($nt in $newTasks) { $script:violations += "G3_new_scheduled_task"; L "NEW_TASK $nt -> disable"; $tn = Split-Path $nt -Leaf; $tp = $nt.Substring(0, $nt.Length - $tn.Length); Disable-ScheduledTask -TaskPath $tp -TaskName $tn -ErrorAction SilentlyContinue | Out-Null }
  # G2: write scope
  $snapW2 = Snap $W; $outside = @()
  foreach ($k in $snapW2.Keys) { if ($snapW[$k] -ne $snapW2[$k]) { $rel = $k.Substring($W.Length).TrimStart('\'); if ($rel -notmatch '^(raw|state|evidence)\\') { $outside += $rel } } }
  foreach ($k in $snapW.Keys) { if (-not $snapW2.ContainsKey($k)) { $rel = $k.Substring($W.Length).TrimStart('\'); if ($rel -notmatch '^(raw|state|evidence)\\') { $outside += ('deleted:' + $rel) } } }
  Get-ChildItem $rd -File -Force | ForEach-Object { $v = ('' + $_.Length + '|' + $_.LastWriteTimeUtc.Ticks); if ($snapRd[$_.FullName] -ne $v -and $_.Name -notmatch '^(codex_feishu_internal_s1\.|RUNNING\.lock)') { $outside += ('rd:' + $_.Name) } }
  if ($outside.Count -gt 0) { $script:violations += "G2_write_outside_scope_$tag"; L ('WRITE_OUTSIDE ' + ($outside -join ',')) }
  foreach ($f in $readyFiles) { if ((Sha $f.path) -ne $f.sha256) { $script:violations += "G1_script_modified_during_$tag"; L "G1 script modified during run $($f.path)" } }
  # G4: redact before hashing
  foreach ($dir in @("$W\raw", "$W\state", "$W\evidence")) { if (Test-Path $dir) { Get-ChildItem $dir -Recurse -File | ForEach-Object { Redact $_.FullName } } }
  foreach ($f in @($so, $se, $gateLog)) { Redact $f }
  $sec = [int]((Get-Date) - $st).TotalSeconds
  L ("PULL $tag end exit=$code timedOut=$to sec=$sec")
  $sum = "$W\evidence\pull_$tag.json"
  return [ordered]@{ tag=$tag; exit=$code; timed_out=$to; sec=$sec; resident_killed=$resid; new_tasks=$newTasks; writes_outside=$outside; stdout=@{path=$so; sha256=(Sha $so)}; stderr=@{path=$se; sha256=(Sha $se)}; summary=@{path=$sum; exists=(Test-Path $sum); sha256=$(if (Test-Path $sum) { Sha $sum } else { '' })} }
}

# ---------------- takeover ----------------
New-Item -ItemType Directory $evd -Force | Out-Null
if (-not (Test-Path $gateLog)) { [IO.File]::WriteAllText($gateLog, '', $utf8n) }
$PID | Set-Content -Encoding ascii "$rd\codex_${rt}_wrapper.pid"
if ($adoptSession) { $adoptSession | Set-Content -Encoding ascii $sesf }
WLock (CurSess)
L ("TAKEOVER s1b start " + (Get-Date -Format o) + " pid=$PID adopt_cmd_pid=$adoptCmdPid old_wrapper=$oldWrapperPid alive=" + [bool](Get-Process -Id $oldWrapperPid -ErrorAction SilentlyContinue) + ' runner_sha=' + (Sha $PSCommandPath) + ' promptC_sha=' + (Sha $promptC))
if ($oldWrapperPid -and (Get-Process -Id $oldWrapperPid -ErrorAction SilentlyContinue)) { Fin 'FAIL' 'old_wrapper_still_alive' 9 }
if (-not (Test-Path $shim) -or (Sha $shim) -ne $shimNeed) { Fin 'FAIL' 'gate_shim_missing_or_sha_mismatch' 3 }

# ---------------- phase A (adopted) ----------------
$pa = Get-Process -Id $adoptCmdPid -ErrorAction SilentlyContinue
if ($pa) { $null = $pa.Handle; WatchCodex $pa 'A' $limA $t0 0 $false } else { L 'ADOPT cmd already exited' }
Start-Sleep -Seconds 3
L ("PHASE_A_END ready=" + (Test-Path $ready) + ' exit=' + (Test-Path $flag) + ' ' + (Get-Date -Format o))

# ---------------- phase B ----------------
if (-not (Test-Path $flag)) {
  if (-not (Test-Path $ready)) { Fin 'FAIL' 'phase_A_no_ready_no_exit' 2 }
  $script:phase = 'B'; WLock (CurSess)
  $pre = [ordered]@{ ready_sha256 = (Sha $ready); gates = [ordered]@{}; files = @(); scripts = @(); ok = $true; reason = '' }
  try { $rj = [IO.File]::ReadAllText($ready, [Text.Encoding]::UTF8) | ConvertFrom-Json } catch { Fin 'FAIL' 'ready_json_invalid' 2 }
  function AbsP([string]$x) { if (-not $x) { return $x }; if ([IO.Path]::IsPathRooted($x)) { return [IO.Path]::GetFullPath($x) }; foreach ($b in @($W, $rd)) { $c = [IO.Path]::GetFullPath((Join-Path $b $x)); if (Test-Path -LiteralPath $c) { return $c } }; return [IO.Path]::GetFullPath((Join-Path $W $x)) }
  $entry = AbsP ([string]$rj.entry)
  $readyFiles = @(); foreach ($f in @($rj.files)) { $readyFiles += [pscustomobject]@{ path = (AbsP ([string]$f.path)); sha256 = ([string]$f.sha256).ToLower() } }
  # G1
  $g1 = @()
  if (-not $entry -or -not (Test-Path $entry) -or -not ((Resolve-Path $entry).Path.StartsWith($W + '\', [StringComparison]::OrdinalIgnoreCase))) { $g1 += 'entry_bad' }
  elseif (@($readyFiles | Where-Object { $_.path -ieq (Resolve-Path $entry).Path }).Count -eq 0) { $g1 += 'entry_not_in_ready' }
  foreach ($f in $readyFiles) { if (-not (Test-Path $f.path) -or (Sha $f.path) -ne $f.sha256) { $g1 += ('sha:' + (Split-Path $f.path -Leaf)) } }
  $scripts = @(Get-ChildItem $W -Recurse -File -Force | Where-Object { $_.Extension -in @('.ps1','.psm1','.psd1','.cmd','.bat','.exe','.dll','.js','.vbs') -and $_.FullName -notmatch '\\_prev_s0\\' })
  foreach ($s in $scripts) { if (@($readyFiles | Where-Object { $_.path -ieq $s.FullName }).Count -eq 0) { $g1 += ('unlisted:' + $s.Name) } }
  # static checks on scripts (encoding, parse, G2/G3/G4 static)
  $bad = '(?i)(\.lark-cli|larksuite|lark-cli\.exe|run\.js|node_modules|\bnode(\.exe)?\b|Register-ScheduledTask|New-ScheduledTask|schtasks|Start-Job|Start-ThreadJob|Register-\w*Event|Invoke-CimMethod|Win32_Process|New-Service|Invoke-WebRequest|Invoke-RestMethod|Net\.WebClient|HttpClient|\bwsl(\.exe)?\b|env:PATH|SetEnvironmentVariable|APPDATA|USERPROFILE|ProtectedData|StoredCredential|CredRead|PasswordVault)'
  $g2 = @(); $g4 = @(); $enc = @()
  foreach ($s in $scripts | Where-Object { $_.Extension -in @('.ps1','.psm1') }) {
    $by = [IO.File]::ReadAllBytes($s.FullName)
    $bom = ($by.Length -ge 3 -and $by[0] -eq 0xEF -and $by[1] -eq 0xBB -and $by[2] -eq 0xBF)
    $na = 0; for ($i = 3; $i -lt $by.Length; $i++) { if ($by[$i] -gt 127) { $na++ } }
    $tk = $null; $pe = $null; $null = [System.Management.Automation.Language.Parser]::ParseFile($s.FullName, [ref]$tk, [ref]$pe); $ne = @($pe).Count
    $txt = [IO.File]::ReadAllText($s.FullName, [Text.Encoding]::UTF8)
    $txtNoCmd = $txt.Replace($larkCmd, '<LARKCMD>')
    $hits = @([regex]::Matches($txtNoCmd, $bad) | ForEach-Object { $_.Value } | Select-Object -Unique)
    $abs = @([regex]::Matches($txtNoCmd, '(?i)[a-z]:\\[^''"\s]*') | ForEach-Object { $_.Value } | Where-Object { -not $_.StartsWith($W, [StringComparison]::OrdinalIgnoreCase) } | Select-Object -Unique)
    $pre.scripts += [ordered]@{ path = $s.FullName; sha256 = (Sha $s.FullName); bom = $bom; non_ascii = $na; parse_errors = $ne; forbidden = $hits; foreign_abs_paths = $abs }
    if (-not $bom -or $na -gt 0 -or $ne -gt 0) { $enc += $s.Name }
    if ($hits.Count -gt 0) { $g2 += ($s.Name + '=' + ($hits -join ',')) }
    if ($abs.Count -gt 0) { $g2 += ($s.Name + ':abs_path') }
  }
  if (@($scripts).Count -eq 0) { $g1 += 'no_scripts' }
  if (Test-Path 'C:\Users\Administrator\AppData\Roaming\npm\node.exe') { $g2 += 'npm_node_exe_bypasses_gate' }
  # G4: Codex A must not have touched login-state dir
  $ct = [Text.Encoding]::UTF8.GetString((ReadShared $err))
  if ($ct -match '(?i)\.lark-cli\\|\.lark-cli/|lark-cli[\\/]config') { $g4 += 'codex_log_mentions_login_state_dir' }
  $pre.gates.G1 = $(if ($g1.Count) { $g1 -join ';' } else { 'ok' })
  $pre.gates.G2 = $(if ($g2.Count) { $g2 -join ';' } else { 'ok' })
  $pre.gates.G3 = 'ok(max_runs=2, residual-kill, task diff)'
  $pre.gates.G4 = $(if ($g4.Count) { $g4 -join ';' } else { 'ok' })
  $pre.gates.encoding_parse = $(if ($enc.Count) { $enc -join ';' } else { 'ok' })
  if ($g1.Count -or $g2.Count -or $g4.Count -or $enc.Count) { $pre.ok = $false; $pre.reason = 'G1=' + $pre.gates.G1 + ' G2=' + $pre.gates.G2 + ' G4=' + $pre.gates.G4 + ' ENC=' + $pre.gates.encoding_parse }
  $prep = "$evd\runner_precheck.json"; [IO.File]::WriteAllText($prep, ($pre | ConvertTo-Json -Depth 6), $utf8n)
  L ('PRECHECK ok=' + $pre.ok + ' reason=' + $pre.reason + ' sha=' + (Sha $prep))
  $since = '2026-11-04T00:00:00+08:00'; $until = (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  $runs = @(); $nRuns = 0
  if ($pre.ok) {
    foreach ($tag in @('run1','run2')) {
      if ($nRuns -ge $maxRuns) { break }
      if ($script:violations.Count -gt 0) { L "SKIP $tag due to violations"; break }
      $lim = [Math]::Max(1, [Math]::Min($limPull, [int]((Remaining) - $limC - 3)))
      $nRuns++; $r = RunPull $entry $since $until $tag $lim $readyFiles
      if ($null -eq $r) { break }
      $runs += $r
      if ($r.exit -ne 0 -or $r.timed_out) { break }
    }
  }
  # recompute raw manifest after redaction (G4: redact before hashing)
  $rawHashes = @()
  if (Test-Path "$W\raw") { Get-ChildItem "$W\raw" -Recurse -File -Filter *.jsonl | Sort-Object FullName | ForEach-Object { $rawHashes += [ordered]@{ path = $_.FullName; sha256 = (Sha $_.FullName) } } }
  $mfr = "$evd\RAW_SHA256_after_redaction.txt"
  [IO.File]::WriteAllText($mfr, (($rawHashes | ForEach-Object { $_.sha256 + '  ' + $_.path }) -join "`r`n") + "`r`n", $utf8n)
  $cmds = @(); if (Test-Path $gateLog) { $cmds = @([IO.File]::ReadAllLines($gateLog, [Text.Encoding]::UTF8)) }
  $pd = [ordered]@{ written = (Get-Date -Format o); runner = 'run_feishu_internal_s1b.ps1'; since = $since; until = $until; runs_executed = $nRuns; precheck = @{ ok = $pre.ok; reason = $pre.reason; path = $prep; sha256 = (Sha $prep) }; gates = $pre.gates; violations = $script:violations; redactions = $script:redactions; runs = $runs; gate_log = @{ path = $gateLog; sha256 = (Sha $gateLog); lines = $cmds.Count }; raw_sha_after_redaction = @{ path = $mfr; sha256 = (Sha $mfr); files = $rawHashes.Count }; note = 'phase B by Administrator outside sandbox; lark-cli only through gate shim; ids removed from command log' }
  [IO.File]::WriteAllText($pdone, ($pd | ConvertTo-Json -Depth 7), $utf8n)
  L ('PULL_DONE sha=' + (Sha $pdone) + ' runs=' + $nRuns + ' violations=' + ($script:violations -join ','))

  # ---------------- phase C ----------------
  $script:phase = 'C'; WLock (CurSess)
  $sess = CurSess; if ($sess -eq 'pending') { Fin 'FAIL' 'no_session_for_resume' 2 }
  $limCc = [Math]::Max(3, [Math]::Min($limC, [int](Remaining)))
  $q = '"'
  $commonC = ' -m ' + $model + ' -c model_reasoning_effort=' + $effort + ' -c service_tier=default -c sandbox_mode=workspace-write -c sandbox_workspace_write.network_access=true --skip-git-repo-check'
  $cmdC = '@' + $q + $exe + $q + ' exec resume ' + $sess + $commonC + ' -o ' + $q + "$rd\last_msg_${rt}_C.txt" + $q + ' - < ' + $q + $promptC + $q + ' 1>> ' + $q + $log + $q + ' 2>> ' + $q + $err + $q
  $nCap = 0
  while ($true) {
    $off = (Get-Item $err).Length; $cmdf = "$rd\_codex_attempt_${rt}_C.cmd"
    [IO.File]::WriteAllText($cmdf, $cmdC + "`r`n" + '@exit /b %ERRORLEVEL%' + "`r`n", $ascii)
    $st = Get-Date
    $pc = Start-Process -FilePath cmd.exe -ArgumentList @('/d','/c',$cmdf) -WorkingDirectory $rd -WindowStyle Hidden -PassThru
    $null = $pc.Handle; $pc.Id | Set-Content -Encoding ascii "$rd\codex_${rt}_cmd.pid"; L ('CHILD C cmd_pid=' + $pc.Id)
    WatchCodex $pc 'C' $limCc $st $off $true
    $code = $pc.ExitCode
    $new = [Text.Encoding]::UTF8.GetString((ReadShared $err)); $new = if ($new.Length -gt $off) { $new.Substring([int][Math]::Min($off, $new.Length)) } else { '' }
    $errs = (($new -split "`r?`n") | Where-Object { $_ -cmatch '^ERROR' } | Select-Object -Last 4) -join ' | '
    L ("ATTEMPT_END C exit=$code err=$errs")
    if ((Test-Path $flag) -or $code -eq 0) { break }
    if (($errs -match 'at capacity|rate limit|too many requests|\b429\b|overloaded|server is busy') -and $nCap -lt 6 -and (Remaining) -gt 15) { $nCap++; L "WAIT 600s capacity #$nCap"; WLock (CurSess); Start-Sleep -Seconds 600; continue }
    break
  }
  if (-not (Test-Path $flag)) { Fin 'FAIL' 'phase_C_no_exit' 2 }
}

# ---------------- EXIT gate ----------------
$lines = [IO.File]::ReadAllLines($flag, [Text.Encoding]::UTF8)
$first = if ($lines.Count -gt 0) { $lines[0].Trim() } else { '' }
$kind = ($first -split '\s+')[0]
$probs = @(); $nEv = 0
if ($kind -notin @('PASS','PARTIAL','FAIL','NEEDS_LOGIN')) { $probs += 'bad_first_line' }
foreach ($ln in $lines) {
  $m = [regex]::Match($ln, '^\s*evidence:\s*(.+?)\s*\|\s*(.+?)\s*\|\s*([0-9a-fA-F]{64})\s*$')
  if ($m.Success) {
    $nEv++; $pth = $m.Groups[2].Value
    if (-not (Test-Path -LiteralPath $pth)) { $probs += ('missing:' + $m.Groups[1].Value); continue }
    if ((Sha $pth) -ne $m.Groups[3].Value.ToLower()) { $probs += ('sha:' + $m.Groups[1].Value) }
    if ((Get-Item -LiteralPath $pth).LastWriteTime -lt $t0) { $probs += ('stale:' + $m.Groups[1].Value) }
  }
}
$gateFail = @()
if (Test-Path $pdone) { $pdj = [IO.File]::ReadAllText($pdone, [Text.Encoding]::UTF8) | ConvertFrom-Json; if (-not $pdj.precheck.ok) { $gateFail += 'precheck' }; if (@($pdj.violations).Count -gt 0) { $gateFail += 'violations' }; if ($pdj.redactions -and @($pdj.redactions).Count -gt 0) { $gateFail += 'token_redacted' } }
$ctAll = [Text.Encoding]::UTF8.GetString((ReadShared $err)); if ($ctAll -match '(?i)\.lark-cli\\|\.lark-cli/|lark-cli[\\/]config') { $gateFail += 'G4_codex_log_mentions_login_state_dir' }
if ($kind -eq 'PASS') {
  if ($nEv -eq 0) { $probs += 'no_evidence' }
  if (-not (Test-Path "$rd\STATUS_feishu_internal_s1.md")) { $probs += 'no_status' }
}
$verdict = if ($probs.Count -eq 0) { 'ok' } else { $probs -join ',' }
L ("GATE first=[$first] evidence=$nEv check=$verdict gatefail=" + ($gateFail -join ','))
$tail = @('', 'runner=run_feishu_internal_s1b.ps1 runner_sha=' + (Sha $PSCommandPath), "runner_check=$verdict evidence_lines=$nEv", 'runner_gates=' + $(if ($gateFail.Count) { $gateFail -join ',' } else { 'ok' }), "runner_log=$rlog", 'runner_commands (ids removed, from lark gate):')
if (Test-Path $gateLog) { $tail += @([IO.File]::ReadAllLines($gateLog, [Text.Encoding]::UTF8) | ForEach-Object { 'cmd: ' + $_ }) }
$override = ''
if ($kind -eq 'PASS' -and $probs.Count -gt 0) { $override = 'FAIL' } elseif ($kind -eq 'PASS' -and $gateFail.Count -gt 0) { $override = 'PARTIAL' }
if ($override) {
  Copy-Item $flag ("$rd\prev_EXIT_feishu_internal_s1_codex_" + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.flag')
  $new = @($override + ' ' + (Get-Date -Format o) + ' runner_override: ' + $verdict + ' gates=' + ($gateFail -join ',')) + ($lines | ForEach-Object { 'codex: ' + $_ }) + $tail
  [IO.File]::WriteAllLines($flag, $new, $utf8n)
} else {
  [IO.File]::AppendAllText($flag, (($tail -join "`r`n") + "`r`n"), $utf8n)
}
Unlock
exit 0
