# K2_002P01 v3.7 knockback build runner. ASCII comments.
# Model gpt-6.1-sol / max / default (NO service_tier=fast/priority). Capacity 600s x36 same tier, never downgrade.
# Protect old packages/projects. New project config MAY change but only via knockback (gated by cfg_diff).
# End: Codex -> npm test -> cfg_diff -> GATE -> EXIT_k2002_v37_build.flag
$env:PATH = 'C:\Users\Administrator\tools\node-v24.22.0-win-x64;' + $env:PATH
$env:K2_OUT = 'K2_002P01_v3.7.html'
$base   = 'C:\Users\Administrator\playable_k2'
$rd     = 'C:\Users\Administrator\k2_002_v3_7'
$cd     = "$base\k2_phaser_v3_7"
$p3692  = "$base\k2_phaser_v3_6_9_2"
$tag    = 'k2002_v37'
$rt     = 'k2002_v37'
$log    = "$rd\codex_$rt.log"
$rlog   = "$rd\codex_$rt.runner.log"
$err    = "$rd\codex_$rt.log.err"
$flag   = "$rd\EXIT_k2002_v37_build.flag"
$prompt = "$rd\prompt_k2002_v37.txt"
$exe    = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$model  = 'gpt-6.1-sol'; $effort = 'max'
$CFG_OLD = '69BF31D887E9F8EE81B4D29BB4406D87F77A301ABB2537F20D6FB4BFC96EC190'
$V3692   = '4D9C02524E2C60C586F893D69E35EFCBB417A310C493F7A5D568968AB86AC075'
$V3691   = '7A729A6D9C3A092A34603574D2F28DBCB45BE7569348077C9B9BFDACE73CB153'
$V3682   = '6D82E56D55CA2E9BA37F3FB6C1A10FB322A27570549EA6699B03D6B3C8A3C389'
$cfgPath = "$cd\src\config.ts"
$cfgBase = "$p3692\src\config.ts"
$dist    = "$cd\dist\K2_002P01_v3.7.html"
$statusF = "$cd\STATUS_v3_7.md"
$prot = @(
  @("$p3692\src\config.ts", $CFG_OLD, 'cfg_v3692'),
  @("$p3692\dist\K2_002P01_v3.6.9.2.html", $V3692, 'v3692_dist'),
  @("$base\k2_phaser_v3_6_9_1\dist\K2_002P01_v3.6.9.1.html", $V3691, 'v3691_dist'),
  @("$base\k2_phaser_v3_6_8_2\dist\K2_002P01_v3.6.8.2.html", $V3682, 'v3682_dist')
)
$maxCap = 36; $maxOther = 3; $waitSec = 600; $timeoutMin = 480
$ascii  = New-Object System.Text.ASCIIEncoding
function L([string]$s) { [IO.File]::AppendAllText($rlog, $s + "`r`n", $ascii) }
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash } else { 'MISSING' } }
function KillTree([int]$id) { Get-CimInstance Win32_Process -Filter "ParentProcessId=$id" | ForEach-Object { KillTree $_.ProcessId }; Stop-Process -Id $id -Force -ErrorAction SilentlyContinue }
function Fin([string]$kind, [string]$why, [int]$code) { $s = 'EXIT ' + $kind + ' ' + $why + ' ' + (Get-Date -Format o); L $s; [IO.File]::WriteAllText($flag, $s + "`r`n", $ascii); exit $code }
function Watch() {
  $r = @()
  foreach ($e in $script:prot) { $h = ShaOf $e[0]; if ($h -ne $e[1]) { $r += ($e[2] + '=' + $h) } }
  return ($r -join ' ')
}
function ReadShared([string]$p) {
  $fs = New-Object IO.FileStream($p, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite)
  $bytes = New-Object byte[] $fs.Length; $null = $fs.Read($bytes, 0, $bytes.Length); $fs.Close(); return ,$bytes
}
function CodexErrors([string]$txt) {
  $ls = $txt -split "`r?`n"; $n = $ls.Count; $from = [Math]::Max(0, $n - 80)
  $r = @(); for ($i = $from; $i -lt $n; $i++) { if ($ls[$i] -cmatch '^ERROR: ') { $r += $ls[$i] } }
  return ,$r
}
function WaitWatch([int]$sec, [string]$why) {
  L ('WAIT ' + $sec + 's ' + $why)
  for ($s = 0; $s -lt $sec; $s += 15) { Start-Sleep -Seconds 15; $wd = Watch; if ($wd) { Fin 'FAIL' ('WATCHDOG during wait ' + $wd) 7 } }
}

# ---- init ----
if (Test-Path $flag) { Move-Item $flag ("$rd\EXIT_k2002_v37_build.prev_" + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.flag') }
if (Test-Path $rlog) { $i = 1; while (Test-Path "$rd\codex_$rt.runner.run$i.log") { $i++ }; Move-Item $rlog "$rd\codex_$rt.runner.run$i.log"; if (Test-Path $err) { Move-Item $err "$rd\codex_$rt.log.run$i.err" } }
if (-not (Test-Path $log)) { [IO.File]::WriteAllText($log, '', $ascii) }
[IO.File]::WriteAllText($rlog, '', $ascii); [IO.File]::WriteAllText($err, '', $ascii)
$PID | Set-Content -Encoding ascii "$rd\codex_${rt}_wrapper.pid"
L ('START ' + (Get-Date -Format o) + ' wrapper_pid=' + $PID + ' model=' + $model + ' effort=' + $effort + ' tier=default project=' + $cd)
if (-not (Test-Path $cd)) { Fin 'FAIL' ('project_missing ' + $cd) 3 }
if (-not (Test-Path $prompt)) { Fin 'FAIL' 'prompt_missing' 3 }
$w0 = Watch; if ($w0) { Fin 'FAIL' ('precheck_sha_mismatch ' + $w0) 3 }
$c0 = ShaOf $cfgPath
if ($c0 -ne $CFG_OLD) { L ('WARN project_config_not_base_at_start sha=' + $c0 + ' (allowed if resume mid-knockback; cfg_diff will gate)') } else { L ('PREFLIGHT project_config_base_ok ' + $c0) }
# lock runner artifacts after copy
foreach ($n in @('run_k2002_v37.ps1','_start_k2002_v37.ps1','prompt_k2002_v37.txt','cfg_diff_k2002_v37.cjs','BRIEF_K2_002P01_v3.7.md','RULES_AGENTS_S6.md','K2_v3_7_knockback_rules.html')) {
  if (Test-Path "$rd\$n") { $script:prot += ,@("$rd\$n", (ShaOf "$rd\$n"), ('rd_' + $n)) }
}
$mc = 'C:\Users\Administrator\.codex\models_cache.json'
$mt = if (Test-Path $mc) { [IO.File]::ReadAllText($mc) } else { '' }
if ($mt -notmatch '"slug"\s*:\s*"gpt-6\.1-sol"') { Fin 'FAIL' 'MODEL_UNAVAILABLE gpt-6.1-sol not in models_cache (no downgrade)' 5 }
L ('PREFLIGHT model gpt-6.1-sol present; effort=max tier=default; protected=' + $script:prot.Count + ' OK; cfg_base=' + (ShaOf $cfgBase) + ' cfg_proj=' + $c0 + ' prompt=' + (ShaOf $prompt))
Set-Location $cd
$t0 = & npm test 2>&1 | Out-String; [IO.File]::WriteAllText("$rd\npm_test_before_$rt.txt", $t0, $ascii); L ('NPM_TEST_BEFORE exit=' + $LASTEXITCODE)

# ---- Codex attempts ----
$ran = $false; $wdKill = ''; $hdrBad = ''; $code = -1; $nCap = 0; $nOther = 0; $round = 0
while (-not $ran) {
  $round++
  $off = (Get-Item $err).Length
  $out = "$rd\last_msg_$rt.txt"
  L ('ATTEMPT r' + $round + ' model=' + $model + ' effort=' + $effort + ' tier=default ' + (Get-Date -Format o))
  $cmdf = "$rd\_codex_attempt_$rt.cmd"
  # NO service_tier=fast — default only
  $line = '@"' + $exe + '" exec -m ' + $model + ' -c model_reasoning_effort=' + $effort + ' -C "' + $cd + '" -s workspace-write --skip-git-repo-check --add-dir "' + $rd + '" -o "' + $out + '" - < "' + $prompt + '" 1>> "' + $log + '" 2>> "' + $err + '"'
  [IO.File]::WriteAllText($cmdf, $line + "`r`n" + '@exit /b %ERRORLEVEL%' + "`r`n", $ascii)
  $p = Start-Process -FilePath cmd.exe -ArgumentList @('/d','/c',$cmdf) -WorkingDirectory $cd -WindowStyle Hidden -PassThru
  $null = $p.Handle; $p.Id | Set-Content -Encoding ascii "$rd\codex_${rt}_cmd.pid"
  L ('CHILD cmd_pid=' + $p.Id); $st = Get-Date; $hdrSeen = $false
  while (-not $p.HasExited) {
    $null = $p.WaitForExit(15000)
    if (-not $hdrSeen) {
      $b = ReadShared $err
      if ($b.Length -gt $off) {
        $txt = [Text.Encoding]::UTF8.GetString($b, [int]$off, [int]($b.Length - $off))
        $mm = [regex]::Match($txt, '(?m)^model:\s*(\S+)'); $me = [regex]::Match($txt, '(?m)^reasoning effort:\s*(\S+)')
        if ($mm.Success -and $me.Success) {
          $hdrSeen = $true
          $hl = 'HEADER r' + $round + ' model=' + $mm.Groups[1].Value + ' reasoning_effort=' + $me.Groups[1].Value + ' ' + (Get-Date -Format o)
          L $hl; [IO.File]::AppendAllText("$rd\preflight_header_$rt.txt", $hl + "`r`n", $ascii)
          if ($mm.Groups[1].Value -ne $model -or $me.Groups[1].Value -ne $effort) { $hdrBad = $hl; L ('HEADER_MISMATCH -> kill (no downgrade) ' + $hl); KillTree $p.Id; break }
        }
      }
    }
    $wd = Watch
    if ($wd) { $wdKill = $wd; L ('WATCHDOG sha changed -> kill ' + $wd + ' ' + (Get-Date -Format o)); KillTree $p.Id; break }
    if (((Get-Date) - $st).TotalMinutes -gt $timeoutMin) { L ('TIMEOUT ' + $timeoutMin + 'min -> kill'); KillTree $p.Id; break }
  }
  $p.WaitForExit(); $code = $p.ExitCode
  if ($hdrBad) { Fin 'FAIL' ('MODEL_DOWNGRADE_HEADER ' + $hdrBad) 5 }
  if ($wdKill) { Fin 'FAIL' ('WATCHDOG ' + $wdKill) 7 }
  Start-Sleep -Seconds 5
  $bytes = ReadShared $err; $new = ''
  if ($bytes.Length -gt $off) { $new = [Text.Encoding]::UTF8.GetString($bytes, [int]$off, [int]($bytes.Length - $off)) }
  $runSec = [int]((Get-Date) - $st).TotalSeconds
  $ce = CodexErrors $new; $ceTxt = ($ce -join ' | ')
  $allDone = (Test-Path "$cd\PROGRESS_k2002_v37.md") -and ([IO.File]::ReadAllText("$cd\PROGRESS_k2002_v37.md") -match 'ALL_DONE')
  $nomodel = ($code -ne 0) -and [bool]($ce | Where-Object { $_ -match 'model_not_found|model .*does not exist|unknown model|unsupported model|not supported.*model|model.*not available' })
  $capHit  = ($code -ne 0) -and [bool]($ce | Where-Object { $_ -match 'at capacity|rate limit|too many requests|\b429\b|overloaded|server is busy' })
  $mot     = ($code -ne 0) -and [bool]($ce | Where-Object { $_ -match 'max_output_tokens' })
  $short   = ($code -ne 0) -and ($runSec -lt 180)
  L ('ATTEMPT_END r' + $round + ' exit=' + $code + ' runSec=' + $runSec + ' capacity=' + $capHit + ' maxout=' + $mot + ' nomodel=' + $nomodel + ' all_done=' + $allDone + ' err=' + $ceTxt + ' ' + (Get-Date -Format o))
  if ($code -eq 0 -or $allDone) { $ran = $true; break }
  if ($nomodel -and -not $capHit) { Fin 'FAIL' 'MODEL_UNAVAILABLE gpt-6.1-sol rejected (no downgrade)' 5 }
  if ($capHit) { $nCap++; if ($nCap -ge $maxCap) { Fin 'FAIL' ('BLOCKED all capacity ' + $maxCap + ' rounds') 4 }; WaitWatch $waitSec ('capacity retry #' + $nCap); continue }
  if ($mot -or $short) { $nOther++; if ($nOther -le $maxOther) { WaitWatch 60 ('retryable exit #' + $nOther); continue } }
  $ran = $true
}

# ---- gate ----
Set-Location $cd
$t = & npm test 2>&1 | Out-String; $tok = ($LASTEXITCODE -eq 0); [IO.File]::WriteAllText("$rd\npm_test_after_$rt.txt", $t, $ascii)
$sha = ShaOf $dist; $size = if (Test-Path $dist) { (Get-Item $dist).Length } else { 0 }
$cfg = ShaOf $cfgPath; $wEnd = Watch
$html = if (Test-Path $dist) { [IO.File]::ReadAllText($dist) } else { '' }
$ver = $html.Contains('K2_002P01 v3.7 (CONFIG ')
$ext = ([regex]::Matches($html, '(?i)(<script[^>]+src\s*=\s*["'']?https?:|<link[^>]+href\s*=\s*["'']?https?:|<img[^>]+src\s*=\s*["'']?https?:|url\(\s*["'']?https?:|@import\s+["'']?https?:)')).Count
$cfgChanged = ($cfg -ne 'MISSING') -and ($cfg -ne $CFG_OLD)
# cfg_diff
$diffJson = "$rd\cfg_diff_k2002_v37.json"
$diffOk = $false
if ((Test-Path $cfgPath) -and (Test-Path $cfgBase) -and (Test-Path "$rd\cfg_diff_k2002_v37.cjs")) {
  $node = (Get-Command node).Source
  $pDiff = Start-Process -FilePath $node -ArgumentList @("$rd\cfg_diff_k2002_v37.cjs", $cfgBase, $cfgPath, $diffJson) -WorkingDirectory $cd -WindowStyle Hidden -PassThru -Wait -RedirectStandardOutput "$rd\cfg_diff_out.txt" -RedirectStandardError "$rd\cfg_diff_err.txt"
  if (Test-Path $diffJson) { try { $dj = Get-Content $diffJson -Raw -Encoding UTF8 | ConvertFrom-Json; $diffOk = ($dj.pass -eq $true) } catch { $diffOk = $false } }
  L ('CFG_DIFF exit=' + $pDiff.ExitCode + ' pass=' + $diffOk + ' newSha=' + $cfg)
}
$statusOk = (Test-Path $statusF)
$hard = $tok -and (Test-Path $dist) -and $ver -and ($ext -eq 0) -and $cfgChanged -and $diffOk -and (-not $wEnd) -and $statusOk
$soft = @()
if (-not (Test-Path "$cd\shots_v3_7")) { $soft += 'shots_missing' }
if (-not (Test-Path "$cd\deliverables_v37.txt")) { $soft += 'deliverables_missing' }
$sum = @"
GATE tok=$tok dist=$sha size=$size ver=$ver ext=$ext cfg=$cfg cfgChanged=$cfgChanged diffOk=$diffOk statusOk=$statusOk watchdog=$wEnd soft=$($soft -join ',') hard=$hard
"@
[IO.File]::WriteAllText("$rd\gate_summary_$rt.txt", $sum + "`r`n", $ascii)
L $sum
if ($hard) {
  Fin 'PASS' ("dist_sha=$sha size=$size config=$cfg soft=$($soft -join ',')") 0
} else {
  Fin 'FAIL' ("gate " + $sum) 2
}
