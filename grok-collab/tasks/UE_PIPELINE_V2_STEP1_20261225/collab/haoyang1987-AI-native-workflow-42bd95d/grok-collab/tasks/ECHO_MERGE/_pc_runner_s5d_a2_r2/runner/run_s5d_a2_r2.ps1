# ECHO_MERGE S5d A2 r2 runner (BJQJPC-0853). Fill gaps only. ASCII-only file (PS 5.1).
# Model gpt-6.1-sol / max / service_tier=default; NO priority/fast. Capacity -> same tier wait 600s, max 6, no downgrade.
# Hard timeout 45 min per current session (capacity reopen restarts clock). New session, no resume.
# End: gate_s5d_a2_r2.py full (recompute evidence SHA) + inputs unchanged -> runner EXIT PASS/FAIL -> zip -> zipcheck.
# Zip name box_sync_echo_S5d_A2_r2.zip. Codex EXIT remains out_S5d\EXIT_S5d_A2.json.
$ErrorActionPreference = 'Continue'
$SEG   = 'C:\Users\Administrator\echo_s5d_a2_r2'
$RD    = "$SEG\runner"; $LD = "$RD\logs"
$TAG   = 'echo_S5d_A2_r2'
$MODEL = 'gpt-6.1-sol'; $EFFORT = 'max'
$EXE   = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$PY    = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$EXD   = Split-Path -Parent $MyInvocation.MyCommand.Path
$GATE  = "$EXD\gate_s5d_a2_r2.py"
$RLOG  = "$LD\$TAG.runner.log"; $CLOG = "$LD\codex_$TAG.out.log"; $ERR = "$LD\codex_$TAG.err.log"
$FLAG  = "$RD\EXIT_runner_$TAG.flag"; $LOCK = "$SEG\RUNNING_S5d.lock"; $SESF = "$LD\session_$TAG.txt"; $LAST = "$LD\last_msg_$TAG.txt"
$CODEX_EXIT = "$SEG\out_S5d\EXIT_S5d_A2.json"
$ZIP   = "$SEG\box_sync_$TAG.zip"; $PROMPT = "$RD\prompt_S5d_A2_r2.md"
$MAXCAP = 6; $MAXOTHER = 3; $WAIT = 600; $TIMEOUT_MIN = 45
$script:FinDone = $false; $script:State = 'running'; $script:Phase = 'starting'; $script:Cpid = ''; $script:CodexPid = ''; $script:NCap = 0
$script:CapFirst = ''; $script:Started = ''; $script:LastLock = 0; $script:HardAt = ''; $script:WrapAt = ''; $script:AttemptAt = ''
$utf8 = New-Object Text.UTF8Encoding $false
function Now { (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss') + '+08:00' }
function Epoch { [DateTimeOffset]::Now.ToUnixTimeSeconds() }
function L([string]$s) { [IO.File]::AppendAllText($RLOG, $s + "`n", $utf8) }
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
function KillTree([string]$id) { if ($id) { & taskkill.exe /F /T /PID $id 2>&1 | Out-Null } }
function ReadShared([string]$p) {
  if (-not (Test-Path $p)) { return ,([byte[]]@()) }
  $fs = New-Object IO.FileStream($p, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite)
  $bytes = New-Object byte[] $fs.Length; $null = $fs.Read($bytes, 0, $bytes.Length); $fs.Close(); return ,$bytes
}
function WriteLock {
  $sess = 'pending'; if (Test-Path $SESF) { $sess = (Get-Content $SESF -Raw).Trim() }
  $t = "task=ECHO_MERGE_S5d_A2_r2`nstate=$($script:State)`nphase=$($script:Phase)`nsession=$sess`npid=$PID`nwrapper_pid=$PID`ncmd_pid=$($script:Cpid)`ncodex_pid=$($script:CodexPid)`nstage=A2_r2`nhop=1`nmodel=$MODEL`neffort=$EFFORT`ntier=default`ncapacity_retries=$($script:NCap)`nhost=BJQJPC-0853`nmachineId=d812de87-cbd5-4df2-999c-d02ba6616ca1`npc_dir=$SEG`nexec_copy=C:\Users\Administrator\_runner_exec\echo_S5d_A2_r2`nbrief_sha256=cd4fe06beb083a9787c60d6c77cb3268e0b41c89df57753b84c5b4479e9d0123`nbrief_r2_sha256=dc5f309eb3203fe3dcef2c952393e9f7ffafcce09f7b93128ba30e2449195496`ntimeout_min=$TIMEOUT_MIN`nstarted=$($script:Started)`nheartbeat=$(Now)`nheartbeat_epoch=$(Epoch)`n"
  if ($script:AttemptAt) { $t += "attempt_r1=$($script:AttemptAt)`n" }
  if ($script:HardAt) { $t += "hard_timeout_at=$($script:HardAt)`n" }
  if ($script:WrapAt) { $t += "wrap_at=$($script:WrapAt)`n" }
  if ($script:CapFirst) { $t += "capacity_first_at=$($script:CapFirst)`n" }
  $t += "owner=Web frontend`nnote=A2_r2 fill gaps only; no priority/fast; no deploy; no block B; do not overwrite A1/r1 zip`n"
  [IO.File]::WriteAllText("$LOCK.tmp", $t, $utf8); Move-Item -Force "$LOCK.tmp" $LOCK; $script:LastLock = Epoch
}
function Cleanup { if (Test-Path $LOCK) { $c = Get-Content $LOCK -Raw; if ($c -match "(?m)^pid=$PID\s*$") { Remove-Item -Force $LOCK } } }
function VerifyInputs([string]$tagname) {
  $bad = @()
  foreach ($sumf in @("$RD\EXPECTED_SHA_S5d_A2_r2.txt", "$RD\BASE_SHA256SUMS.txt")) {
    if (-not (Test-Path $sumf)) { continue }
    foreach ($ln in (Get-Content $sumf)) {
      if ($ln -match '^([0-9a-f]{64}) [ *](.+)$') { $p = Join-Path $SEG ($matches[2] -replace '/', '\'); if ((ShaOf $p) -ne $matches[1]) { $bad += $matches[2] } }
    }
  }
  [IO.File]::WriteAllText("$LD\${tagname}_inputs_$TAG.log", ('BAD=' + ($bad -join ' ')), $utf8)
  return ($bad -join ' ')
}
function Fin([string]$kind, [string]$why, [string[]]$ev) {
  $line = "$kind $TAG $why $(Now)"; L ("EXIT " + $line)
  $o = @($line)
  foreach ($e in $ev) { if (Test-Path -LiteralPath $e) { $o += ("evidence=" + $e + " sha256=" + (ShaOf $e)) } else { $o += ("evidence_missing=" + $e) } }
  $sess = 'pending'; if (Test-Path $SESF) { $sess = (Get-Content $SESF -Raw).Trim() }
  $o += "runner_log=$RLOG"; $o += "codex_err_log=$ERR"; $o += "codex_exit_flag=$CODEX_EXIT"; $o += "zip=$ZIP"; $o += "model=$MODEL effort=$EFFORT tier=default"; $o += "session=$sess"
  [IO.File]::WriteAllText("$FLAG.tmp", (($o -join "`n") + "`n"), $utf8)
  $script:FinDone = $true; $script:State = "finished_" + $kind.ToLower(); $script:Phase = 'done'
  Move-Item -Force "$FLAG.tmp" $FLAG; Cleanup
  $zo = & $PY -c "import zipfile,hashlib,sys;from pathlib import Path;seg=Path(sys.argv[1]);zp=Path(sys.argv[2]);zp.unlink() if zp.exists() else None;z=zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED);skip=('in/','base/','base_s5c/','ref_s6a_r3b/','prev_','tmp_','box_sync_','work/node_modules/','work/.git/','fin_pc/','work/comics_webp/');ext={'.pdf','.webp','.lock','.bak','.tmp'};files=[f for f in seg.rglob('*') if f.is_file()];rel=lambda f:f.relative_to(seg).as_posix();[z.write(f,rel(f)) for f in files if not any(rel(f).startswith(s) for s in skip) and f.suffix.lower() not in ext and 'materials_purchased' not in rel(f) and 'prev_' not in Path(rel(f)).name];z.close();print('ZIP',zp,zp.stat().st_size,hashlib.sha256(zp.read_bytes()).hexdigest())" $SEG $ZIP 2>&1
  L ("PACK " + ($zo -join ' '))
  if ($kind -eq 'PASS') {
    $zc = & $PY $GATE zipcheck $ZIP 2>&1; $zrc = $LASTEXITCODE
    [IO.File]::WriteAllText("$LD\zipcheck_$TAG.log", ($zc -join "`n"), $utf8)
    if ($zrc -eq 0) { L ("ZIPCHECK PASS") } else {
      L ("ZIPCHECK FAIL " + ($zc -join ' ') + " -> EXIT FAIL")
      $ls = [IO.File]::ReadAllText($FLAG, $utf8) -split "`n"; $ls[0] = "FAIL $TAG gate:zipcheck codex_exit=0 $(Now)"
      [IO.File]::WriteAllText($FLAG, ($ls -join "`n"), $utf8)
      [IO.File]::AppendAllText($FLAG, ("evidence=$LD\zipcheck_$TAG.log sha256=" + (ShaOf "$LD\zipcheck_$TAG.log") + "`n"), $utf8)
    }
  }
  [IO.File]::AppendAllText($FLAG, ("zip_sha256=" + (ShaOf $ZIP) + "`n"), $utf8)
  exit 0
}

try {
  New-Item -ItemType Directory -Force $LD | Out-Null
  [IO.File]::WriteAllText($RLOG, '', $utf8)
  $script:Started = Now
  $PID | Set-Content -Encoding ascii "$LD\$TAG.wrapper.pid"
  L ("START $($script:Started) pid=$PID tag=$TAG model=$MODEL effort=$EFFORT tier=default seg=$SEG exd=$EXD host=BJQJPC-0853 timeout_min=$TIMEOUT_MIN")
  if (("$MODEL $EFFORT") -match 'priority|fast') { Fin 'FAIL' 'reject_priority' @($RLOG) }
  if (-not (Test-Path $EXE)) { Fin 'FAIL' 'codex_missing' @($RLOG) }
  foreach ($f in @($FLAG, $CODEX_EXIT)) {
    if (Test-Path $f) {
      $bak = $f -replace '\.flag$', ('_prev_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.flag')
      if ($f -like '*.json') { $bak = $f -replace '\.json$', ('_prev_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.json.bak') }
      Move-Item $f $bak; L "PREV renamed $f"
    }
  }
  if (Test-Path $ZIP) { Move-Item $ZIP ($ZIP -replace '\.zip$', ('_prev_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.zip.bak')) }
  if (Test-Path $LOCK) {
    $lk = Get-Content $LOCK -Raw; $op = ''; $he = 0
    if ($lk -match '(?m)^pid=(\d+)') { $op = $matches[1] }; if ($lk -match '(?m)^heartbeat_epoch=(\d+)') { $he = [int64]$matches[1] }
    $age = (Epoch) - $he
    if ($op -and $op -ne "$PID" -and (Get-Process -Id $op -ErrorAction SilentlyContinue) -and $age -lt 5400) { L "LOCKED live pid=$op age=${age}s"; [IO.File]::WriteAllText("$RD\EXIT_runner_${TAG}_locked.flag", "FAIL $TAG locked_by_pid_$op $(Now)`n", $utf8); $script:FinDone = $true; exit 9 }
    L "STALE_LOCK pid=$op age=${age}s -> take over"; Move-Item -Force $LOCK "$LD\RUNNING_S5d.lock.stale_$(Get-Date -Format HHmmss)"
  }
  $script:Phase = 'preflight'; WriteLock; $START_EPOCH = Epoch
  $bad = VerifyInputs 'preflight'
  if ($bad) { Fin 'FAIL' ("preflight_sha_mismatch " + $bad) @($RLOG) }
  if ((ShaOf $GATE) -ne (ShaOf "$RD\gate_s5d_a2_r2.py")) { Fin 'FAIL' 'exec_copy_differs_gate' @($RLOG) }
  if ((ShaOf "$EXD\run_s5d_a2_r2.ps1") -ne (ShaOf "$RD\run_s5d_a2_r2.ps1")) { Fin 'FAIL' 'exec_copy_differs_runner' @($RLOG) }
  L ("PREFLIGHT sha OK brief=" + (ShaOf "$SEG\in\BRIEF_S5d_TOPICS_DEPLOY.md") + " s5c_zip=" + (ShaOf "$SEG\in\box_sync_echo_S5c.zip") + " s6a_zip=" + (ShaOf "$SEG\in\box_sync_echo_S6a_r3b.zip") + " prompt=" + (ShaOf $PROMPT))
  $st = & $PY $GATE selftest 2>&1; if ($LASTEXITCODE -ne 0) { [IO.File]::WriteAllText("$LD\gate_selftest_$TAG.log", ($st -join "`n"), $utf8); Fin 'FAIL' 'gate_selftest_fail' @("$LD\gate_selftest_$TAG.log") }
  [IO.File]::WriteAllText("$LD\gate_selftest_$TAG.log", ($st -join "`n"), $utf8); L ("GATE_SELFTEST PASS (" + @($st | Where-Object { $_ -match '^SELFTEST OK' }).Count + " cases)")
  $mc = [IO.File]::ReadAllText('C:\Users\Administrator\.codex\models_cache.json')
  if ($mc -notmatch ('"slug"\s*:\s*"' + [regex]::Escape($MODEL) + '"')) { Fin 'FAIL' "MODEL_UNAVAILABLE_$MODEL" @($RLOG) }
  L ("PREFLIGHT model $MODEL in models_cache; " + ((& $EXE --version 2>&1) -join ' '))
  if (-not (Test-Path $CLOG)) { [IO.File]::WriteAllText($CLOG, '', $utf8) }; if (-not (Test-Path $ERR)) { [IO.File]::WriteAllText($ERR, '', $utf8) }
  $nOther = 0; $round = 0; $code = -1
  while ($true) {
    $round++; $off = (Get-Item $ERR).Length
    $script:AttemptAt = Now
    $stClock = Get-Date
    $script:HardAt = $stClock.AddMinutes($TIMEOUT_MIN).ToString('yyyy-MM-ddTHH:mm:ss') + '+08:00'
    $script:WrapAt = $stClock.AddMinutes(35).ToString('yyyy-MM-ddTHH:mm:ss') + '+08:00'
    L ("ATTEMPT r$round model=$MODEL effort=$EFFORT tier=default $($script:AttemptAt) hard=$($script:HardAt) wrap=$($script:WrapAt)")
    $cmdf = "$LD\_codex_attempt_$TAG.cmd"
    $line = '@"' + $EXE + '" exec --disable memories --disable hooks -m ' + $MODEL + ' -c model_reasoning_effort=' + $EFFORT + ' -c service_tier=default -C "' + $SEG + '" -s workspace-write --skip-git-repo-check -o "' + $LAST + '" - < "' + $PROMPT + '" 1>> "' + $CLOG + '" 2>> "' + $ERR + '"'
    [IO.File]::WriteAllText($cmdf, $line + "`r`n" + '@exit /b %ERRORLEVEL%' + "`r`n", (New-Object Text.ASCIIEncoding))
    $p = Start-Process -FilePath cmd.exe -ArgumentList @('/d', '/c', $cmdf) -WorkingDirectory $SEG -WindowStyle Hidden -PassThru
    $null = $p.Handle; $script:Cpid = "$($p.Id)"; $p.Id | Set-Content -Encoding ascii "$LD\codex_$TAG.cmd.pid"
    $stA = Get-Date; $hdr = $false; $bad = ''; $script:Phase = 'codex'; $script:State = 'running'
    Start-Sleep -Seconds 3
    $ch = Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | Where-Object { $_.Name -eq 'codex.exe' } | Select-Object -First 1
    if ($ch) { $script:CodexPid = "$($ch.ProcessId)"; $script:CodexPid | Set-Content -Encoding ascii "$LD\codex_$TAG.pid" }
    L ("CHILD cmd_pid=$($p.Id) codex_pid=$($script:CodexPid) args=exec --disable memories --disable hooks -m $MODEL -c model_reasoning_effort=$EFFORT -c service_tier=default"); WriteLock
    while (-not $p.HasExited) {
      $null = $p.WaitForExit(15000)
      if (-not $script:CodexPid) { $ch = Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | Where-Object { $_.Name -eq 'codex.exe' } | Select-Object -First 1; if ($ch) { $script:CodexPid = "$($ch.ProcessId)"; $script:CodexPid | Set-Content -Encoding ascii "$LD\codex_$TAG.pid"; WriteLock } }
      if (((Epoch) - $script:LastLock) -ge 300) { L "HEARTBEAT $(Now)"; WriteLock }
      if (-not $hdr) {
        $b = ReadShared $ERR
        if ($b.Length -gt $off) {
          $txt = [Text.Encoding]::UTF8.GetString($b, [int]$off, [int]($b.Length - $off)) -replace "`r", ''
          $mm = [regex]::Match($txt, '(?m)^model:\s*(\S+)'); $me = [regex]::Match($txt, '(?m)^reasoning effort:\s*(\S+)'); $sid = [regex]::Match($txt, '(?m)^session id:\s*(\S+)')
          if ($mm.Success -and $me.Success) {
            $hdr = $true
            $s = ''; if ($sid.Success) { $s = $sid.Groups[1].Value; [IO.File]::WriteAllText($SESF, $s, $utf8) }
            L ("HEADER r$round model=" + $mm.Groups[1].Value + " reasoning_effort=" + $me.Groups[1].Value + " session=$s tier=default $(Now)"); WriteLock
            if ($mm.Groups[1].Value -ne $MODEL -or $me.Groups[1].Value -ne $EFFORT) { $bad = 'model=' + $mm.Groups[1].Value + ' effort=' + $me.Groups[1].Value; L 'HEADER_MISMATCH -> kill'; KillTree $p.Id; break }
          }
        }
      }
      if (((Get-Date) - $stA).TotalMinutes -gt $TIMEOUT_MIN) { L "TIMEOUT ${TIMEOUT_MIN}min -> kill"; KillTree $p.Id; break }
    }
    $p.WaitForExit(); $code = $p.ExitCode; $runSec = [int]((Get-Date) - $stA).TotalSeconds
    if ($bad) { Fin 'FAIL' ("MODEL_HEADER_MISMATCH_" + $bad) @($RLOG) }
    Start-Sleep -Seconds 3
    $bb = ReadShared $ERR; $new = ''; if ($bb.Length -gt $off) { $new = [Text.Encoding]::UTF8.GetString($bb, [int]$off, [int]($bb.Length - $off)) }
    $tail = (($new -split "`r?`n") | Select-Object -Last 80) -join "`n"
    $kind = 'final'
    if ($code -ne 0) {
      if ($tail -match '(?i)model_not_found|does not exist|unknown model|unsupported model|model.*not available') { $kind = 'nomodel' }
      elseif ($tail -match '(?i)at capacity|rate limit|too many requests|(status|HTTP|code)[ :=]*429|overloaded') { $kind = 'capacity' }
      elseif ($runSec -lt 180) { $kind = 'short_exit' }
    }
    L ("ATTEMPT_END r$round exit=$code runSec=$runSec kind=$kind $(Now)")
    if ($kind -eq 'nomodel') { Fin 'FAIL' "MODEL_UNAVAILABLE_${MODEL}_no_downgrade" @($ERR) }
    if ($kind -eq 'final') { break }
    if ($kind -eq 'capacity') { $script:NCap++; if (-not $script:CapFirst) { $script:CapFirst = Now; L "CAPACITY_FIRST_AT $($script:CapFirst)" }; $script:Phase = 'capacity_retry'; WriteLock; L "RETRYABLE capacity #$($script:NCap)/$MAXCAP"; if ($script:NCap -ge $MAXCAP) { Fin 'FAIL' "BLOCKED_capacity_${MAXCAP}_rounds" @($RLOG) } }
    else { $nOther++; L "RETRYABLE $kind #$nOther/$MAXOTHER"; if ($nOther -gt $MAXOTHER) { Fin 'FAIL' "BLOCKED_${kind}_retries" @($ERR) } }
    L "WAIT ${WAIT}s same-tier"; $script:Cpid = ''; $script:CodexPid = ''
    for ($w = 0; $w -lt $WAIT; $w += 15) { Start-Sleep -Seconds 15; if (((Epoch) - $script:LastLock) -ge 300) { WriteLock } }
  }
  $script:Phase = 'gating'; $script:Cpid = ''; $script:CodexPid = ''; WriteLock
  L ("CODEX_DONE exit=$code rounds=$round cap=$($script:NCap) other=$nOther $(Now)")
  if ((Test-Path $LAST) -and ((Get-Content $LAST -Raw -Encoding UTF8) -match '(?s)```ask\s*(.*?)```')) { [IO.File]::WriteAllText("$SEG\ASK_S5d_A2.json", $matches[1].Trim() + "`n", $utf8); L "ASK block saved -> $SEG\ASK_S5d_A2.json" }
  $partial = $false
  if (Test-Path $CODEX_EXIT) {
    $rawExit = Get-Content $CODEX_EXIT -Raw -ErrorAction SilentlyContinue
    if ($rawExit -match '"status"\s*:\s*"PARTIAL"' -or $rawExit -match 'PARTIAL') { $partial = $true; L 'PARTIAL_EXIT status=PARTIAL' }
  }
  $g = & $PY $GATE full $SEG $START_EPOCH 2>&1; $gr = $LASTEXITCODE
  [IO.File]::WriteAllText("$LD\gate_full_$TAG.log", ($g -join "`n") + "`n", $utf8); L ("GATE " + ($g -join ' | '))
  $why = (($g | Where-Object { $_ -match '^GATE_WHY=' }) -replace '^GATE_WHY=', '') -join ' '
  $ib = VerifyInputs 'post'; if ($ib) { $gr = 1; $why += " inputs_changed[$ib]" }
  if (Test-Path $FLAG) { $gr = 1; $why += ' runner_exit_written_by_codex'; Move-Item $FLAG ($FLAG -replace '\.flag$', ('_tampered_' + (Get-Date -Format HHmmss) + '.flag')) }
  if (Test-Path "$SEG\ASK_S5d_A2.json") { $gr = 1; $why += ' ask_pending' }
  L ("GATE rc=$gr why=[$why] codex_exit=$code")
  $O = "$SEG\out_S5d"
  if ($partial) { $gr = 1; $why += ' partial_exit' }
  if ($gr -eq 0 -and $code -eq 0) { $evl = @("$O\EXIT_S5d_A2.json", "$O\STATUS_ECHO_MERGE_S5d_A2.md", "$LD\gate_full_$TAG.log"); if (Test-Path "$O\shots") { $evl += @(Get-ChildItem "$O\shots\*.png" | ForEach-Object { $_.FullName }) }; if (Test-Path "$O\src") { $evl += @(Get-ChildItem "$O\src\*.html" | ForEach-Object { $_.FullName }) }; Fin 'PASS' "codex_exit=$code gate_ok" $evl }
  else { Fin 'FAIL' ("gate:" + $(if ($why.Trim()) { $why.Trim() -replace '\s+', ',' } else { 'none' }) + " codex_exit=$code") @("$LD\gate_full_$TAG.log", $RLOG) }
}
finally {
  if (-not $script:FinDone) { [IO.File]::WriteAllText($FLAG, "FAIL $TAG wrapper_aborted phase=$($script:Phase) $(Now)`n", $utf8); L "EXIT FAIL $TAG wrapper_aborted phase=$($script:Phase) $(Now)"; Cleanup }
}
