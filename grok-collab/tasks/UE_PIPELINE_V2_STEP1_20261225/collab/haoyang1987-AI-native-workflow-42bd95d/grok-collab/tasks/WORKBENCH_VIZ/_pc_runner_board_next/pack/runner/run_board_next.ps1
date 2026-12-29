# BOARD_NEXT runner (BJQJPC-0853 / WIN-GBFB1H6D049). Store CLI 0.171.0-alpha.13.2
# model gpt-6.2-astra / reasoning max / service_tier default; no priority; no fallback.
# Hard timeout: 90 min from HEADER_OK; if no HEADER, wait at most 25 min.
# Capacity: same tier, 600s, max 6 rounds then stop (do not switch machine here).
# HEADER source of truth: rollout jsonl payload.thread_settings (stdout often has no model/effort).
$ErrorActionPreference = 'Continue'
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
[Console]::OutputEncoding = $OutputEncoding

$SEG = 'C:\Users\Administrator\codex-runs\board_next'
$CODEX = 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
$CODEX_VER_WANT = '0.171.0-alpha.13.2'
$MODEL = 'gpt-6.2-astra'
$EFFORT = 'max'
$TIER = 'default'
$MAXCAP = 6
$WAIT = 600
$TIMEOUT_MIN = 90
$HEADER_WAIT_MIN = 25
$BRIEF_SHA = 'f7aa7ea99f9f3fc2142ecb3266dcf7d55497e5a05a9ed37e9404055a4d632169'
$PY = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$GIT = 'C:\Program Files\Git\cmd\git.exe'
$NODE = 'C:\Program Files\nodejs\node.exe'
$PYDIR = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312'
$GITDIR = 'C:\Program Files\Git\cmd'
$NODEDIR = 'C:\Program Files\nodejs'
$HOSTN = $env:COMPUTERNAME
$MACHINE_ID = 'd812de87-cbd5-4df2-999c-d02ba6616ca1'
$FORBIDDEN_SESSION = '01a21738-2150-7820-a0f6-b8f0ae06db6e'

$env:PATH = "$PYDIR;$GITDIR;$NODEDIR;" + $env:PATH
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
$env:NO_COLOR = '1'
$env:TERM = 'xterm-256color'

function Now {
  (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss+08:00')
}
function L([string]$msg) {
  $line = "$(Now) $msg"
  Add-Content -LiteralPath $RLOG -Value $line -Encoding UTF8
  Write-Output $line
}
function Sha256([string]$path) {
  if (-not (Test-Path -LiteralPath $path)) { return $null }
  return (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower()
}

New-Item -ItemType Directory -Force -Path (Join-Path $SEG 'runner\logs'), (Join-Path $SEG 'out'), (Join-Path $SEG 'work') | Out-Null
$LOGDIR = Join-Path $SEG 'runner\logs'
$RLOG = Join-Path $LOGDIR 'board_next.runner.log'
$ST = Join-Path $SEG 'runner\STATUS_runner.md'
$HEADER_FLAG = Join-Path $LOGDIR 'HEADER_OK.txt'
$DONE_FLAG = Join-Path $LOGDIR 'RUNNER_DONE.txt'
$PIDFILE = Join-Path $LOGDIR 'wrapper.pid'
# $PID is this runner process (automatic). Never use $PID to taskkill a child; use $procId / $proc.Id.
Set-Content -LiteralPath $PIDFILE -Value $PID -Encoding ASCII
$STARTED = Now

L "START pid=$PID host=$HOSTN machineId=$MACHINE_ID model=$MODEL effort=$EFFORT tier=$TIER hop=1"
L "CODEX=$CODEX"
$codexVer = ''
try { $codexVer = ((& $CODEX --version) 2>&1 | Out-String).Trim(); L "CODEX_VER=$codexVer" } catch { L "CODEX_VER_FAIL $_" }
if ($codexVer -notmatch [regex]::Escape($CODEX_VER_WANT)) {
  L "ABORT CODEX_VER_MISMATCH want=$CODEX_VER_WANT got=$codexVer (no CLI fallback)"
  Set-Content -LiteralPath $DONE_FLAG -Value "FAIL CODEX_VER_MISMATCH $(Now)" -Encoding UTF8
  exit 4
}

# Preflight BRIEF SHA
$brief = Join-Path $SEG 'in\BRIEF_BOARD_NEXT.md'
$got = Sha256 $brief
L "BRIEF_SHA got=$got want=$BRIEF_SHA"
if ($got -ne $BRIEF_SHA) {
  L 'ABORT BRIEF_SHA_MISMATCH'
  Set-Content -LiteralPath $DONE_FLAG -Value "FAIL BRIEF_SHA_MISMATCH $(Now)" -Encoding UTF8
  exit 2
}

# Expected inventory
$bad = @()
foreach ($rel in @(
    @{p='in\BRIEF_BOARD_NEXT.md'; w='f7aa7ea99f9f3fc2142ecb3266dcf7d55497e5a05a9ed37e9404055a4d632169'},
    @{p='in\anomaly_audit_20261126.md'; w='ccdccfb9485e7cbf75be3b8fec2cfc4f5174480523f322fbaeacbf14566744f8'},
    @{p='ref\s2_gen_board.py'; w='4d6b84f3635210b861547fcfda11203a119fe8d65baef6d0c2e6e9a345d28e81'},
    @{p='ref\s2_index.html'; w='8545f199e9d309cebfd9b31c3d0144e73a39d56f5a64670606cf34e02b926031'},
    @{p='ref\s2_render_cards.py'; w='b0ef1c0ec0973d4ee014ebcead0e2cb229fbc3531c59d34d6dc4a8b141bb022e'},
    @{p='ref\s2_refresh.sh'; w='d0140074f0069375b22f3efb563a71fd33beff107c951e4608748a6ec865e79a'}
  )) {
  $h = Sha256 (Join-Path $SEG $rel.p)
  if ($h -ne $rel.w) { $bad += "$($rel.p) got=$h" }
}
if ($bad.Count -gt 0) {
  L "ABORT EXPECTED_SHA $($bad -join '; ')"
  Set-Content -LiteralPath $DONE_FLAG -Value "FAIL EXPECTED_SHA $(Now)" -Encoding UTF8
  exit 3
}
L 'EXPECTED_SHA_OK'

$statusLines = @(
  '# STATUS (runner) BOARD_NEXT',
  "- started: $STARTED (Asia/Shanghai) | model $MODEL | effort $EFFORT | service_tier=$TIER (priority off) | new session no resume | --disable memories --disable hooks | hop=1",
  "- runner: $PSCommandPath (PID $PID) | seg $SEG | host=$HOSTN machineId=$MACHINE_ID | hard timeout ${TIMEOUT_MIN}min from HEADER_OK (no HEADER wait ${HEADER_WAIT_MIN}min) | BRIEF sha256=$BRIEF_SHA",
  "- runtime: system Python/Git/Node (STATUS/runner logs only, never data.json)",
  "  - python=$PY",
  "  - git=$GIT",
  "  - node=$NODE",
  "- CLI: $CODEX (must be $CODEX_VER_WANT; do not use desktop 0.171.0-alpha.13, old Store 26.1117, or 0.163/0.169)"
)
Set-Content -LiteralPath $ST -Value $statusLines -Encoding UTF8

function Kill-Tree([int]$procId) {
  if ($procId -le 0) { return }
  try { taskkill /PID $procId /T /F 2>$null | Out-Null } catch {}
}

function Parse-Header([string]$text, [ref]$mm, [ref]$me, [ref]$sid, [ref]$tier) {
  if (-not $text) { return $false }
  $hit = $false
  if ($text -match '(?i)model[=: ]+([A-Za-z0-9._-]+)') { $mm.Value = $Matches[1]; $hit = $true }
  if ($text -match '(?i)(?:model_)?reasoning_effort[=: ]+([A-Za-z0-9._-]+)') { $me.Value = $Matches[1]; $hit = $true }
  if ($text -match '(?i)service_tier[=: ]+([A-Za-z0-9._-]+)') { $tier.Value = $Matches[1]; $hit = $true }
  if ($text -match '(?i)(?:session[_-]?id|session)[=: ]+([A-Za-z0-9._-]+)') { $sid.Value = $Matches[1]; $hit = $true }
  if ($text -match '"model"\s*:\s*"(gpt-[^"]+)"') { $mm.Value = $Matches[1]; $hit = $true }
  if ($text -match '"reasoning_effort"\s*:\s*"([^"]+)"') { $me.Value = $Matches[1]; $hit = $true }
  if ($text -match '"service_tier"\s*:\s*"([^"]+)"') { $tier.Value = $Matches[1]; $hit = $true }
  if ($text -match '"thread_id"\s*:\s*"([^"]+)"') { if (-not $sid.Value) { $sid.Value = $Matches[1] }; $hit = $true }
  if ($text -match '"session_id"\s*:\s*"([^"]+)"') { $sid.Value = $Matches[1]; $hit = $true }
  return ($hit -and $mm.Value)
}

function Get-RolloutHeader([datetime]$since) {
  $root = 'C:\Users\Administrator\.codex\sessions'
  $dirs = @()
  foreach ($delta in 0, -1) {
    $d = Join-Path $root ((Get-Date).AddDays($delta).ToString('yyyy\\MM\\dd'))
    if (Test-Path -LiteralPath $d) { $dirs += $d }
  }
  $cands = @()
  foreach ($dir in $dirs) {
    Get-ChildItem -LiteralPath $dir -Filter 'rollout-*.jsonl' -ErrorAction SilentlyContinue | ForEach-Object {
      if ($_.Name -match $FORBIDDEN_SESSION) { return }
      if ($_.CreationTime -lt $since.AddSeconds(-45) -and $_.LastWriteTime -lt $since.AddSeconds(-45)) { return }
      $cands += $_
    }
  }
  foreach ($f in ($cands | Sort-Object LastWriteTime -Descending)) {
    $raw = $null
    try { $raw = [System.IO.File]::ReadAllText($f.FullName) } catch { continue }
    if (-not $raw) { continue }
    $looksOurs = ($raw -match 'board_next' -or $raw -match 'BOARD_NEXT' -or $raw -match 'codex-runs\\board_next')
    $mm=''; $me=''; $tid=''; $sid=''
    if ($f.Name -match '(01[0-9a-f]{6}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})') { $sid = $Matches[1] }
    if ($sid -eq $FORBIDDEN_SESSION) { continue }
    [void](Parse-Header $raw ([ref]$mm) ([ref]$me) ([ref]$sid) ([ref]$tid))
    if ($mm -and $me) {
      if (-not $looksOurs -and $raw -notmatch 'thread_settings') { continue }
      return @{ Model=$mm; Effort=$me; Tier=$tid; Session=$sid; Path=$f.FullName; Ours=$looksOurs }
    }
  }
  return $null
}

function Is-Capacity([string]$text) {
  return ($text -match '(?i)capacity|overloaded|model is at capacity|server is busy|429|resource_exhausted|unavailable')
}

function Start-CodexRound([int]$round) {
  $CLOG = Join-Path $LOGDIR ("codex_r{0}.stdout.log" -f $round)
  $ERR = Join-Path $LOGDIR ("codex_r{0}.stderr.log" -f $round)
  $LAST = Join-Path $LOGDIR ("codex_r{0}.last.md" -f $round)
  $PROMPT = Join-Path $SEG 'runner\prompt_BOARD_NEXT.md'
  foreach ($f in @($CLOG,$ERR)) { if (Test-Path -LiteralPath $f) { Remove-Item -LiteralPath $f -Force } }

  $argStr = "exec --disable memories --disable hooks -m $MODEL -c model_reasoning_effort=max -c service_tier=default -c shell_environment_policy.inherit=all -C `"$SEG`" -s workspace-write --skip-git-repo-check --color never --json -o `"$LAST`" -"
  L "LAUNCH r$round $argStr"

  $cmd = "`"$CODEX`" $argStr < `"$PROMPT`" > `"$CLOG`" 2> `"$ERR`""
  $wrapper = Join-Path $LOGDIR ("launch_r{0}.cmd" -f $round)
  @(
    '@echo off',
    'chcp 65001 >NUL',
    "set PATH=$PYDIR;$GITDIR;$NODEDIR;%PATH%",
    'set PYTHONUTF8=1',
    'set PYTHONIOENCODING=utf-8',
    'set NO_COLOR=1',
    'set TERM=xterm-256color',
    "cd /d `"$SEG`"",
    $cmd
  ) | Set-Content -LiteralPath $wrapper -Encoding ASCII

  $proc = Start-Process -FilePath 'cmd.exe' -ArgumentList @('/c', $wrapper) -WorkingDirectory $SEG -PassThru -WindowStyle Hidden
  L "CHILD r$round wrapper_pid=$($proc.Id) launch=$wrapper"
  return @{ Proc = $proc; CLOG = $CLOG; ERR = $ERR; LAST = $LAST; Started = [DateTime]::Now }
}

# Main retry loop
$cap = 0
$final = 'FAIL'
$why = 'UNSTARTED'
$session = ''
$headerOkAt = $null
$gotHeader = $false

for ($round = 1; $round -le ($MAXCAP + 3); $round++) {
  $job = Start-CodexRound $round
  $proc = $job.Proc
  $mm = ''
  $me = ''
  $sid = ''
  $tierGot = ''
  $gotHeader = $false
  $mismatch = $false
  $sawCap = $false
  $hdrTs = $null
  $rolloutSrc = ''

  while (-not $proc.HasExited) {
    Start-Sleep -Seconds 5
    $chunk = ''
    try { $chunk = [System.IO.File]::ReadAllText($job.CLOG) } catch {}
    try { $chunk += "`n" + [System.IO.File]::ReadAllText($job.ERR) } catch {}
    if (-not $gotHeader) {
      $m1=''; $m2=''; $m3=''; $m4=''
      [void](Parse-Header $chunk ([ref]$m1) ([ref]$m2) ([ref]$m3) ([ref]$m4))
      $rh = Get-RolloutHeader $job.Started
      if ($rh) {
        $m1 = $rh.Model; $m2 = $rh.Effort; if ($rh.Session) { $m3 = $rh.Session }; if ($rh.Tier) { $m4 = $rh.Tier }
        $rolloutSrc = $rh.Path
        L "ROLLOUT_HIT path=$($rh.Path) model=$m1 effort=$m2 tier=$m4 session=$m3 ours=$($rh.Ours)"
      }
      if ($m1) { $mm=$m1 }
      if ($m2) { $me=$m2 }
      if ($m3) { $sid=$m3 }
      if ($m4) { $tierGot=$m4 }
      if ($mm -and $me) {
        $gotHeader = $true
        $hdrTs = [DateTime]::Now
        $headerOkAt = Now
        $session = $sid
        L "HEADER_CANDIDATE r$round model=$mm reasoning_effort=$me service_tier=$tierGot session=$sid src=$rolloutSrc $(Now)"
        if ($mm -ne $MODEL -or $me -ne $EFFORT -or ($tierGot -and $tierGot -ne $TIER)) {
          $mismatch = $true
          $why = "MODEL_HEADER_MISMATCH_model=$mm`_effort=$me`_tier=$tierGot"
          L "HEADER_MISMATCH -> kill ($why) no fallback"
          Kill-Tree $proc.Id
          break
        }
        $line = "HEADER_OK r$round model=$mm reasoning_effort=$me service_tier=$tierGot session=$sid tier=$TIER src=$rolloutSrc $(Now) clock=${TIMEOUT_MIN}min_from_here"
        L $line
        Set-Content -LiteralPath $HEADER_FLAG -Value $line -Encoding UTF8
        Add-Content -LiteralPath $ST -Value "- HEADER_OK r$round：model=$mm reasoning_effort=$me service_tier=$tierGot session=$sid src=$rolloutSrc $(Now)；硬超时自此时起 ${TIMEOUT_MIN}min" -Encoding UTF8
      }
      if (Is-Capacity $chunk) { $sawCap = $true }
      $waited = ([DateTime]::Now - $job.Started).TotalMinutes
      if (-not $gotHeader -and $waited -gt $HEADER_WAIT_MIN) {
        L "NO_HEADER ${HEADER_WAIT_MIN}min -> kill"
        $why = 'NO_HEADER'
        Kill-Tree $proc.Id
        break
      }
    } else {
      $elapsed = ([DateTime]::Now - $hdrTs).TotalMinutes
      if ($elapsed -gt $TIMEOUT_MIN) {
        L "TIMEOUT ${TIMEOUT_MIN}min after HEADER_OK -> kill"
        $why = 'SESSION_TIMEOUT'
        Kill-Tree $proc.Id
        break
      }
    }
  }
  try { $proc.WaitForExit(15000) | Out-Null } catch {}
  $exitCode = $proc.ExitCode
  L "CHILD_EXIT r$round code=$exitCode mismatch=$mismatch header=$gotHeader cap=$sawCap"

  if ($mismatch) { $final='FAIL'; break }

  if ($gotHeader) {
    $why = if ($why -eq 'UNSTARTED' -or $why -eq 'NO_HEADER') { "CODEX_EXIT_$exitCode" } else { $why }
    $final = if ($why -eq "CODEX_EXIT_0") { 'CHECK_EXIT' } else { 'FAIL' }
    if ($why -eq 'SESSION_TIMEOUT') { $final='FAIL' }
    break
  }

  if ($sawCap) {
    $cap++
    L "CAPACITY r$round ($cap/$MAXCAP)"
    if ($cap -ge $MAXCAP) { $why='CAPACITY_6'; $final='FAIL'; break }
    L "SLEEP $WAIT before retry (same tier)"
    Start-Sleep -Seconds $WAIT
    continue
  }
  $why = 'NO_HEADER'
  $final='FAIL'
  break
}

# Validate Codex EXIT if present
$exitAlt = @(
  (Join-Path $SEG 'out\EXIT'),
  (Join-Path $SEG 'out\EXIT.md'),
  (Join-Path $SEG 'out\EXIT_BOARD_NEXT'),
  (Join-Path $SEG 'EXIT')
) | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1

if ($final -eq 'CHECK_EXIT' -or $gotHeader) {
  if ($exitAlt) {
    $first = (Get-Content -LiteralPath $exitAlt -TotalCount 1)
    L "EXIT_FILE=$exitAlt first=$first"
    Add-Content -LiteralPath $ST -Value "- 发现 EXIT：$exitAlt 首行 '$first'" -Encoding UTF8
    if ($first -match '^BOARD_NEXT PASS\s*$') {
      $evFail = @()
      Get-Content -LiteralPath $exitAlt | Select-Object -Skip 1 | ForEach-Object {
        if ($_ -match 'evidence=(\S+)\s+sha256=([0-9a-fA-F]{64})') {
          $rel = $Matches[1]
          $wantH = $Matches[2].ToLower()
          $p = if ([System.IO.Path]::IsPathRooted($rel)) { $rel } else { Join-Path $SEG $rel }
          if (-not (Test-Path -LiteralPath $p)) { $p = Join-Path (Join-Path $SEG 'out') $rel }
          if (-not (Test-Path -LiteralPath $p)) { $evFail += "missing $rel"; return }
          $h = Sha256 $p
          if ($h -ne $wantH) { $evFail += "mismatch $rel got=$h want=$wantH" }
        }
      }
      if ($evFail.Count -gt 0) {
        $final='FAIL'; $why = 'EXIT_EVIDENCE_FAIL:' + ($evFail -join ',')
        L $why
      } else {
        $final='PASS'; $why='none'
        L 'RUNNER_EXIT_VALIDATE_PASS'
      }
    } elseif ($first -match '^BOARD_NEXT FAIL') {
      $final='FAIL'; $why='CODEX_EXIT_FAIL'
    } else {
      $final='FAIL'; $why='EXIT_BAD_HEADER'
    }
  } else {
    if ($final -eq 'CHECK_EXIT') { $final='FAIL'; $why='NO_EXIT_FILE' }
  }
}

$done = "RESULT=$final WHY=$why SESSION=$session HEADER_AT=$headerOkAt $(Now)"
L $done
Add-Content -LiteralPath $ST -Value "- 结束：$done" -Encoding UTF8
Set-Content -LiteralPath $DONE_FLAG -Value $done -Encoding UTF8
exit $(if ($final -eq 'PASS') { 0 } else { 1 })
