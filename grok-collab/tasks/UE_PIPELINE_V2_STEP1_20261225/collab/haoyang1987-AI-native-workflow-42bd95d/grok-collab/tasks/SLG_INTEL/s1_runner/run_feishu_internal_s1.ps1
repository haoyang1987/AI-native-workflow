# SLG_INTEL feishu_internal S1 runner. ASCII only.
# gpt-6.1-sol / max / default, sandbox workspace-write, NO priority, hop=1.
# Phase A: Codex (sandbox) fixes encoding, writes scripts/tests, writes S1_READY.json.
# Phase B: runner (outside sandbox, user Administrator) prechecks scripts, runs pull_once.ps1 run1+run2 (read-only lark-cli).
# Phase C: runner resumes same Codex session to write STATUS/EXIT. Then runner validates EXIT evidence.
# Capacity: same tier retry every 600s up to 6, never downgrade. Global backstop 80 min.
param([string]$model = 'gpt-6.1-sol', [string]$effort = 'max')
$rd      = 'C:\Users\Administrator\agent_autoloop_install\runner_feishu_internal'
$rt      = 'feishu_internal_s1'
$W       = "$rd\feishu_internal"
$log     = "$rd\codex_$rt.log"
$rlog    = "$rd\codex_$rt.runner.log"
$err     = "$rd\codex_$rt.log.err"
$flag    = "$rd\EXIT_feishu_internal_s1.flag"
$lock    = "$rd\RUNNING.lock"
$rootLock = 'C:\Users\Administrator\agent_autoloop_install\RUNNING.lock'
$promptA = "$rd\prompt_feishu_internal_s1.md"
$promptC = "$rd\prompt_feishu_internal_s1_finish.md"
$sesf    = "$rd\session_$rt.txt"
$ready   = "$rd\S1_READY.json"
$pdone   = "$rd\PULL_DONE_s1.json"
$evd     = "$rd\evidence\s1"
$exe     = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$env:PATH = 'C:\Users\Administrator\AppData\Roaming\npm;C:\Users\Administrator\tools\node-v24.22.0-win-x64;' + $env:PATH
$maxCap = 6; $maxOther = 3; $waitSec = 600
$limA = 50; $limC = 12; $limPull = 10; $totalMin = 80
$ascii  = New-Object System.Text.ASCIIEncoding
$utf8n  = New-Object System.Text.UTF8Encoding($false)
$t0 = Get-Date; $started = $t0.ToString('o'); $deadline = $t0.AddMinutes($totalMin)
$briefNeed = '953ec36ac84ab3e5719925eb66320a908ccfc63b95ec9e043d6e7aae062ee41f'
$briefOrigNeed = 'b4cab2decfaafad93189102dc45621476937d879c3d9dd9f205d5769c63904f8'
$script:phase = 'A'; $script:secretHit = $false
function L([string]$s) { [IO.File]::AppendAllText($rlog, $s + "`r`n", $ascii) }
function Sha([string]$p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() }
function WLock([string]$sess) {
  $t = "session=$sess`r`npid=$PID`r`nstage=feishu_internal_s1`r`nphase=$($script:phase)`r`ntask=SLG_INTEL`r`nmodel=$model`r`neffort=$effort`r`ntier=default`r`nmachine=BJQJPC-0853`r`nmachineId=d812de87-cbd5-4df2-999c-d02ba6616ca1`r`nhop=1`r`nstate=running`r`nsandbox=workspace-write`r`nstarted=$started`r`ndeadline=" + $deadline.ToString('o') + "`r`nheartbeat=" + (Get-Date -Format o) + "`r`n"
  [IO.File]::WriteAllText($lock, $t, $ascii); [IO.File]::WriteAllText($rootLock, $t, $ascii)
}
function CurSess { if (Test-Path $sesf) { (Get-Content $sesf -Raw).Trim() } else { 'pending' } }
function KillTree([int]$id) { Get-CimInstance Win32_Process -Filter "ParentProcessId=$id" | ForEach-Object { KillTree $_.ProcessId }; Stop-Process -Id $id -Force -ErrorAction SilentlyContinue }
function ReadShared([string]$p) { if (-not (Test-Path $p)) { return ,[byte[]]@() }; $fs = New-Object IO.FileStream($p, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite); $bytes = New-Object byte[] ([Math]::Max(0,$fs.Length)); if ($bytes.Length -gt 0) { $null = $fs.Read($bytes, 0, $bytes.Length) }; $fs.Close(); return ,$bytes }
function Unlock { foreach ($k in @($lock, $rootLock)) { if ((Test-Path $k) -and ((Get-Content $k -Raw) -match "pid=$PID")) { Remove-Item $k -Force -ErrorAction SilentlyContinue } } }
function Fin([string]$kind, [string]$why, [int]$code) {
  $s = $kind + ' ' + (Get-Date -Format o) + ' runner:' + $why
  $body = $s + "`r`nsession=" + (CurSess) + "`r`nstage=feishu_internal_s1`r`nphase=$($script:phase)`r`nmodel=$model effort=$effort tier=default`r`nsandbox=workspace-write hop=1`r`nrunner_log=$rlog`r`ncodex_err=$err`r`n"
  L ('EXIT ' + $s)
  if (-not (Test-Path $flag)) { [IO.File]::WriteAllText($flag, $body, $ascii) }
  Unlock; exit $code
}
function Remaining { ($deadline - (Get-Date)).TotalMinutes }

# Run one codex invocation with capacity retry. Returns exit code.
function RunCodex([string]$tag, [string]$cmdBody, [int]$limitMin) {
  $nCap = 0; $nOther = 0; $round = 0
  while ($true) {
    $round++; $off = (Get-Item $err).Length
    L ("ATTEMPT $tag r$round " + (Get-Date -Format o))
    $cmdf = "$rd\_codex_attempt_$rt`_$tag.cmd"
    [IO.File]::WriteAllText($cmdf, $cmdBody + "`r`n" + '@exit /b %ERRORLEVEL%' + "`r`n", $ascii)
    $p = Start-Process -FilePath cmd.exe -ArgumentList @('/d','/c',$cmdf) -WorkingDirectory $rd -WindowStyle Hidden -PassThru
    $null = $p.Handle; $p.Id | Set-Content -Encoding ascii "$rd\codex_${rt}_cmd.pid"
    L ("CHILD $tag cmd_pid=" + $p.Id); $st = Get-Date; $hdrSeen = $false; $lastHb = Get-Date; $hdrBad = ''
    while (-not $p.HasExited) {
      $null = $p.WaitForExit(15000)
      if (-not $hdrSeen) {
        $b = ReadShared $err
        if ($b.Length -gt $off) {
          $txt = [Text.Encoding]::UTF8.GetString($b, [int]$off, [int]($b.Length - $off))
          $mm = [regex]::Match($txt, '(?m)^model:\s*(\S+)'); $me = [regex]::Match($txt, '(?m)^reasoning effort:\s*(\S+)'); $si = [regex]::Match($txt, '(?m)^session id:\s*(\S+)'); $sb = [regex]::Match($txt, '(?m)^sandbox:\s*(\S+)')
          if ($mm.Success -and $me.Success) {
            $hdrSeen = $true
            $hl = "HEADER $tag r$round model=" + $mm.Groups[1].Value + ' reasoning_effort=' + $me.Groups[1].Value + ' sandbox=' + $sb.Groups[1].Value + ' session=' + $si.Groups[1].Value + ' ' + (Get-Date -Format o)
            L $hl
            if ($tag -eq 'A' -and $si.Success) { $si.Groups[1].Value | Set-Content -Encoding ascii $sesf; $script:deadline = (Get-Date).AddMinutes($totalMin); L ('DEADLINE ' + $script:deadline.ToString('o')) }
            WLock (CurSess)
            if ($mm.Groups[1].Value -ne $model -or $me.Groups[1].Value -ne $effort -or $sb.Groups[1].Value -ne 'workspace-write') { $hdrBad = $hl; L ('HEADER_MISMATCH -> kill ' + $hl); KillTree $p.Id; break }
          }
        }
      }
      if (((Get-Date) - $lastHb).TotalMinutes -ge 10) { WLock (CurSess); $lastHb = Get-Date; L ('HEARTBEAT ' + (Get-Date -Format o)) }
      if (((Get-Date) - $st).TotalMinutes -gt $limitMin -or (Remaining) -le 0) { L "TIMEOUT $tag -> kill"; KillTree $p.Id; break }
    }
    $p.WaitForExit(); $code = $p.ExitCode
    if ($hdrBad) { Fin 'FAIL' ('MODEL_HEADER_MISMATCH ' + $hdrBad) 5 }
    Start-Sleep -Seconds 3
    $bytes = ReadShared $err; $new = ''; if ($bytes.Length -gt $off) { $new = [Text.Encoding]::UTF8.GetString($bytes, [int]$off, [int]($bytes.Length - $off)) }
    $runSec = [int]((Get-Date) - $st).TotalSeconds
    $errs = (($new -split "`r?`n") | Where-Object { $_ -cmatch '^ERROR' } | Select-Object -Last 4) -join ' | '
    $capHit = ($code -ne 0) -and ($errs -match 'at capacity|rate limit|too many requests|\b429\b|overloaded|server is busy')
    $nomodel = ($code -ne 0) -and ($errs -match 'model_not_found|unknown model|unsupported model|does not exist')
    L ("ATTEMPT_END $tag r$round exit=$code runSec=$runSec cap=$capHit nomodel=$nomodel err=$errs")
    $done = ($code -eq 0) -or (Test-Path $flag) -or ($tag -eq 'A' -and (Test-Path $ready))
    if ($done) { return $code }
    if ($nomodel -and -not $capHit) { Fin 'FAIL' 'MODEL_UNAVAILABLE (no downgrade)' 5 }
    if ($capHit) { $nCap++; if ($nCap -ge $maxCap) { Fin 'FAIL' 'BLOCKED_capacity_6' 4 }; if ((Remaining) -lt 15 -and $hdrSeen) { Fin 'FAIL' 'capacity_near_deadline' 4 }; L ("WAIT 600s capacity #$nCap"); WLock (CurSess); Start-Sleep -Seconds $waitSec; continue }
    if ($runSec -lt 180) { $nOther++; if ($nOther -le $maxOther) { Start-Sleep -Seconds 60; continue } }
    return $code
  }
}

function RunPull([string]$entry, [string]$since, [string]$until, [string]$tag, [int]$limitMin) {
  $so = "$evd\pull_$tag.stdout.log"; $se = "$evd\pull_$tag.stderr.log"
  $a = @('-NoProfile','-ExecutionPolicy','Bypass','-File',$entry,'-Root',$W,'-Since',$since,'-Until',$until,'-Tag',$tag)
  L ("PULL $tag start " + (Get-Date -Format o) + " limitMin=$limitMin")
  $st = Get-Date
  $p = Start-Process -FilePath 'C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe' -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput $so -RedirectStandardError $se
  $null = $p.Handle; $to = $false; $lastHb = Get-Date
  while (-not $p.HasExited) {
    $null = $p.WaitForExit(15000)
    if (((Get-Date) - $lastHb).TotalMinutes -ge 10) { WLock (CurSess); $lastHb = Get-Date; L ('HEARTBEAT ' + (Get-Date -Format o)) }
    if (((Get-Date) - $st).TotalMinutes -gt $limitMin) { $to = $true; L "PULL $tag TIMEOUT -> kill"; KillTree $p.Id; break }
  }
  $p.WaitForExit(); $code = $p.ExitCode
  foreach ($f in @($so, $se, "$W\evidence\pull_$tag.json")) {
    if (Test-Path $f) {
      $t = [IO.File]::ReadAllText($f)
      if ($t -match '(?i)(access_token|refresh_token|app_secret|"token"\s*:\s*"[^"]{8,}|Bearer\s+[A-Za-z0-9._\-]{10,}|\b[ut]-[A-Za-z0-9_\-]{30,})') { $script:secretHit = $true; [IO.File]::WriteAllText($f, 'REDACTED_BY_RUNNER: secret-like pattern found' + "`r`n", $ascii); L "SECRET_PATTERN redacted $f" }
    }
  }
  $sec = [int]((Get-Date) - $st).TotalSeconds
  L ("PULL $tag end exit=$code timedOut=$to sec=$sec")
  $sum = "$W\evidence\pull_$tag.json"
  return [ordered]@{ tag=$tag; exit=$code; timed_out=$to; sec=$sec; stdout=@{path=$so; sha256=(Sha $so)}; stderr=@{path=$se; sha256=(Sha $se)}; summary=@{path=$sum; exists=(Test-Path $sum); sha256=$(if (Test-Path $sum) { Sha $sum } else { '' })} }
}

# ---------------- preflight ----------------
New-Item -ItemType Directory $evd -Force | Out-Null
if ($model -match 'priority|fast' -or $effort -match 'priority|fast') { [IO.File]::WriteAllText($flag, "FAIL $rt reject_priority`r`n", $ascii); exit 2 }
$ts = Get-Date -Format 'yyyyMMdd_HHmmss'
foreach ($f in @($flag, $ready, $pdone, "$rd\CODEX_RESULT_s1.txt", "$rd\STATUS_feishu_internal_s1.md")) { if (Test-Path $f) { Move-Item $f ("$rd\prev_" + $ts + '_' + (Split-Path $f -Leaf)) } }
foreach ($k in @($lock, $rootLock)) {
  if (Test-Path $k) {
    $lt = Get-Content $k -Raw; $op = [regex]::Match($lt, 'pid=(\d+)').Groups[1].Value
    if ($op -and (Get-Process -Id ([int]$op) -ErrorAction SilentlyContinue)) { [IO.File]::WriteAllText("$rd\EXIT_feishu_internal_s1_locked.flag", "FAIL locked_by_pid_$op $k`r`n", $ascii); exit 9 }
    Move-Item $k ($k + '.stale_' + (Get-Date -Format 'HHmmss'))
  }
}
[IO.File]::WriteAllText($rlog, '', $ascii); [IO.File]::WriteAllText($err, '', $ascii); if (-not (Test-Path $log)) { [IO.File]::WriteAllText($log, '', $ascii) }
$PID | Set-Content -Encoding ascii "$rd\codex_${rt}_wrapper.pid"
WLock 'pending'
L ("START $started wrapper_pid=$PID model=$model effort=$effort tier=default sandbox=workspace-write hop=1 totalMin=$totalMin")
if (-not (Test-Path $exe)) { Fin 'FAIL' 'codex_exe_missing' 3 }
foreach ($f in @($promptA, $promptC, "$rd\BRIEF_FEISHU_INTERNAL_S1.md", "$rd\BRIEF_FEISHU_INTERNAL.md")) { if (-not (Test-Path $f)) { Fin 'FAIL' ('missing ' + (Split-Path $f -Leaf)) 3 } }
$bs = Sha "$rd\BRIEF_FEISHU_INTERNAL_S1.md"; if ($bs -ne $briefNeed) { Fin 'FAIL' ('brief_s1_sha_mismatch ' + $bs) 3 }
$bo = Sha "$rd\BRIEF_FEISHU_INTERNAL.md"; if ($bo -ne $briefOrigNeed) { Fin 'FAIL' ('brief_orig_sha_mismatch ' + $bo) 3 }
$mc = 'C:\Users\Administrator\.codex\models_cache.json'
$mt = if (Test-Path $mc) { [IO.File]::ReadAllText($mc) } else { '' }
if ($mt -notmatch ('"slug"\s*:\s*"' + [regex]::Escape($model) + '"')) { Fin 'FAIL' ('MODEL_UNAVAILABLE ' + $model + ' (no downgrade)') 5 }
L ('PREFLIGHT promptA_sha=' + (Sha $promptA) + ' promptC_sha=' + (Sha $promptC) + ' runner_sha=' + (Sha $PSCommandPath) + ' brief_s1_sha=' + $bs + ' brief_orig_sha=' + $bo)

# ---------------- phase A ----------------
$q = '"'
$common = ' -m ' + $model + ' -c model_reasoning_effort=' + $effort + ' -c service_tier=default -c sandbox_workspace_write.network_access=true --skip-git-repo-check'
$cmdA = '@' + $q + $exe + $q + ' exec' + $common + ' -C ' + $q + $rd + $q + ' -s workspace-write -o ' + $q + "$rd\last_msg_${rt}_A.txt" + $q + ' - < ' + $q + $promptA + $q + ' 1>> ' + $q + $log + $q + ' 2>> ' + $q + $err + $q
$cA = RunCodex 'A' $cmdA $limA
L ("PHASE_A_END code=$cA ready=" + (Test-Path $ready) + ' exit=' + (Test-Path $flag))

# ---------------- phase B ----------------
if (-not (Test-Path $flag)) {
  if (-not (Test-Path $ready)) { Fin 'FAIL' 'phase_A_no_ready_no_exit' 2 }
  $script:phase = 'B'; WLock (CurSess)
  $pre = [ordered]@{ ready_sha256 = (Sha $ready); files = @(); scripts = @(); forbidden = @(); ok = $true; reason = '' }
  try { $rj = [IO.File]::ReadAllText($ready, [Text.Encoding]::UTF8) | ConvertFrom-Json } catch { Fin 'FAIL' 'ready_json_invalid' 2 }
  $entry = [string]$rj.entry
  if (-not $entry -or -not (Test-Path $entry) -or -not ((Resolve-Path $entry).Path.StartsWith($W, [StringComparison]::OrdinalIgnoreCase))) { $pre.ok = $false; $pre.reason += 'entry_bad;' }
  foreach ($f in @($rj.files)) {
    $okf = (Test-Path ([string]$f.path)) -and ((Sha ([string]$f.path)) -eq ([string]$f.sha256).ToLower())
    $pre.files += [ordered]@{ path = [string]$f.path; ok = $okf }; if (-not $okf) { $pre.ok = $false; $pre.reason += 'ready_sha_mismatch;' }
  }
  $bad = '(?i)(messages-send|messages-reply|messages-edit|messages-delete|messages-forward|messages-recall|chat-create|chat-update|chat-join|chat-members|members-add|members-delete|auth\W+login|auth\W+logout|[''"]login[''"]|[''"]logout[''"]|[''"]update[''"]|[''"]api[''"]|\+send|Register-ScheduledTask|New-ScheduledTask|schtasks|Invoke-WebRequest|Invoke-RestMethod|\bwsl(\.exe)?\b)'
  $scripts = Get-ChildItem $W -Recurse -File -Include *.ps1,*.psm1 | Where-Object { $_.FullName -notmatch '\\_prev_s0\\' }
  foreach ($s in $scripts) {
    $by = [IO.File]::ReadAllBytes($s.FullName)
    $bom = ($by.Length -ge 3 -and $by[0] -eq 0xEF -and $by[1] -eq 0xBB -and $by[2] -eq 0xBF)
    $na = 0; for ($i = 3; $i -lt $by.Length; $i++) { if ($by[$i] -gt 127) { $na++ } }
    $tk = $null; $pe = $null; $null = [System.Management.Automation.Language.Parser]::ParseFile($s.FullName, [ref]$tk, [ref]$pe)
    $ne = @($pe).Count
    $txt = [IO.File]::ReadAllText($s.FullName, [Text.Encoding]::UTF8)
    $hits = @([regex]::Matches($txt, $bad) | ForEach-Object { $_.Value } | Select-Object -Unique)
    $pre.scripts += [ordered]@{ path = $s.FullName; sha256 = (Sha $s.FullName); bom = $bom; non_ascii = $na; parse_errors = $ne; forbidden = $hits }
    if (-not $bom -or $na -gt 0 -or $ne -gt 0) { $pre.ok = $false; $pre.reason += 'encoding_or_parse:' + $s.Name + ';' }
    if ($hits.Count -gt 0) { $pre.ok = $false; $pre.reason += 'forbidden:' + $s.Name + '=' + ($hits -join ',') + ';' }
  }
  if (@($scripts).Count -eq 0) { $pre.ok = $false; $pre.reason += 'no_scripts;' }
  $prep = "$evd\runner_precheck.json"; [IO.File]::WriteAllText($prep, ($pre | ConvertTo-Json -Depth 6), $utf8n)
  L ('PRECHECK ok=' + $pre.ok + ' reason=' + $pre.reason + ' sha=' + (Sha $prep))
  $since = '2026-11-04T00:00:00+08:00'; $until = (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  $runs = @()
  if ($pre.ok) {
    $lim1 = [Math]::Max(1, [Math]::Min($limPull, [int]((Remaining) - $limC - 4)))
    $r1 = RunPull $entry $since $until 'run1' $lim1; $runs += $r1
    if ($r1.exit -eq 0 -and -not $r1.timed_out) {
      $lim2 = [Math]::Max(1, [Math]::Min($limPull, [int]((Remaining) - $limC - 2)))
      $r2 = RunPull $entry $since $until 'run2' $lim2; $runs += $r2
    }
  }
  $pd = [ordered]@{ written = (Get-Date -Format o); since = $since; until = $until; precheck = @{ ok = $pre.ok; reason = $pre.reason; path = $prep; sha256 = (Sha $prep) }; runs = $runs; secret_pattern_redacted = $script:secretHit; note = 'run as Administrator outside sandbox; lark-cli read-only' }
  [IO.File]::WriteAllText($pdone, ($pd | ConvertTo-Json -Depth 6), $utf8n)
  L ('PULL_DONE sha=' + (Sha $pdone))

  # ---------------- phase C ----------------
  $script:phase = 'C'; WLock (CurSess)
  $sess = CurSess
  if ($sess -eq 'pending') { Fin 'FAIL' 'no_session_for_resume' 2 }
  $limCc = [Math]::Max(3, [Math]::Min($limC, [int](Remaining)))
  $commonC = ' -m ' + $model + ' -c model_reasoning_effort=' + $effort + ' -c service_tier=default -c sandbox_mode=workspace-write -c sandbox_workspace_write.network_access=true --skip-git-repo-check'
  $cmdC = '@' + $q + $exe + $q + ' exec resume ' + $sess + $commonC + ' -o ' + $q + "$rd\last_msg_${rt}_C.txt" + $q + ' - < ' + $q + $promptC + $q + ' 1>> ' + $q + $log + $q + ' 2>> ' + $q + $err + $q
  $cC = RunCodex 'C' $cmdC $limCc
  L ("PHASE_C_END code=$cC exit=" + (Test-Path $flag))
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
if ($kind -eq 'PASS') {
  if ($nEv -eq 0) { $probs += 'no_evidence' }
  if (-not (Test-Path "$rd\STATUS_feishu_internal_s1.md")) { $probs += 'no_status' }
  if ($script:secretHit) { $probs += 'secret_pattern_redacted' }
}
$verdict = if ($probs.Count -eq 0) { 'ok' } else { $probs -join ',' }
L ("GATE first=[$first] evidence=$nEv check=$verdict")
if ($kind -eq 'PASS' -and $probs.Count -gt 0) {
  Copy-Item $flag ("$rd\prev_EXIT_feishu_internal_s1_codex_" + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.flag')
  $new = @('FAIL ' + (Get-Date -Format o) + ' runner_override: evidence_check_failed ' + $verdict) + ($lines | ForEach-Object { 'codex: ' + $_ })
  [IO.File]::WriteAllLines($flag, $new, $utf8n)
} else {
  [IO.File]::AppendAllText($flag, "`r`nrunner_check=$verdict evidence_lines=$nEv runner_log=$rlog`r`n", $utf8n)
}
Unlock
exit 0
