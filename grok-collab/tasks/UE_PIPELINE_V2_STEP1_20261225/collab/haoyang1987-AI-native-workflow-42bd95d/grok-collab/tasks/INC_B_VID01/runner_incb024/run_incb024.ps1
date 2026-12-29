# INC_B_P01 v0.2.4 Codex runner (display-only; CONFIG identity lock C8ACDEC0; no zip/bot/box). ASCII comments.
# Model gpt-6.1-sol / max / default tier (NO service_tier=fast / priority / astra). Capacity: 600s same-tier, max 36. Never downgrade/upgrade.
# Watchdog: protect old packages/projects/tools/task book/runner scripts. CONFIG must NOT change.
# End: Codex exit -> npm test -> GATE -> EXIT_incb024_build.flag PASS/FAIL. No zip, no box copy.
$env:PATH = 'C:\Users\Administrator\tools\node-v24.22.0-win-x64;' + $env:PATH
$base   = 'C:\Users\Administrator\playable_k2'
$rd     = 'C:\Users\Administrator\inc_b_v0_2_4'
$cd     = "$base\inc_b_v0_2_4"
$old023 = "$base\inc_b_v0_2_3"
$old022 = "$base\inc_b_v0_2_2"
$old021 = "$base\inc_b_v0_2_1"
$oldV02 = "$base\inc_b_v0_2"
$old    = "$base\incb_p01_v0_1_3"
$lay    = "$base\inc_b_v0_2_layout"
$tag    = 'incb024_build'
$rt     = 'incb024'
$log    = "$rd\codex_$rt.log"
$rlog   = "$rd\codex_$rt.runner.log"
$err    = "$rd\codex_$rt.log.err"
$flag   = "$rd\EXIT_$tag.flag"
$prompt = "$rd\prompt_$rt.txt"
$cfgLock= "$rd\cfg_lock_C8ACDEC0.ts"
$cfgDiffJs = "$rd\cfg_diff_$rt.cjs"
$exe    = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$model  = 'gpt-6.1-sol'; $effort = 'max'
$CFG_BASE_SHA = '722C6912A7D4972524CB0A71BD480CFEDC121A6055BA043A7BB41D6A8F46CD7D'
$CFG_021_SHA  = 'A92B1D3B7E7784C96F594D66C0F6B8895E4FD90ADA244ABEAAF2DE367D6265F1'
$CFG_LOCK_SHA = 'C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E'
$V023_SHA = 'BBB39D9A37F54DB8F26F55FC09BF177E1467CED43E9EFEF4E90456E5D06C9099'
$V022_SHA = 'C68DB8B6239E7ECB5025DC228619FB4B63C08C8AD06C291DCD4F0F3DE55E5948'
$V021_SHA = 'D1D7B4A58D4078C3F5AF2E1C3FDC1D5AB74EEC4832AEFFCB68351F635DA6135D'
$V02_SHA  = 'F867F0094F34EDDEED26F4BA144964882CE95FE6AD048D875C82E4CC00388066'
$V013_SHA = '044CCF9B3C38DF32815F6895BCDF99E8D090F3182591D7D3F5D86FBA3129CA2D'
$cfgPath = "$cd\src\config.ts"
$dist    = "$cd\dist\INC_B_P01_v0.2.4.html"
$partDir = "$rd\_prebuild"
$partF   = "$partDir\INC_B_P01_v0.2.4.html"
$statusF = "$cd\STATUS_INC_B_P01_v0.2.4.md"
$prot = @(
  @("$old023\dist\INC_B_P01_v0.2.3.html", $V023_SHA, 'v023_dist'),
  @("$old023\src\config.ts", $CFG_LOCK_SHA, 'v023_config'),
  @("$old022\dist\INC_B_P01_v0.2.2.html", $V022_SHA, 'v022_dist'),
  @("$old022\src\config.ts", $CFG_LOCK_SHA, 'v022_config'),
  @("$oldV02\dist\INC_B_P01_v0.2.html", $V02_SHA, 'v02_dist'),
  @("$oldV02\src\config.ts", $CFG_021_SHA, 'v02_config'),
  @("$old021\dist\INC_B_P01_v0.2.1.html", $V021_SHA, 'v021_dist'),
  @("$old021\src\config.ts", $CFG_021_SHA, 'v021_config'),
  @("$old\dist\INC_B_P01_v0.1.3.html", $V013_SHA, 'v013_dist'),
  @("$old\src\config.ts", $CFG_BASE_SHA, 'v013_config'),
  @("$base\incb_p01_v0_1\dist\INC_B_P01_v0.1.html", '0BCDCD9962B3223B0F1910B8626ACBD717C9F65508283A2F854D4A26D2E86CF4', 'v01_dist'),
  @("$base\incb_p01_v0_1_1\dist\INC_B_P01_v0.1.1.html", 'A0D012222B3BC096A6B4CA8A568B9F575CDEFAF5D7DEA39A33B2F95A8461DD41', 'v011_dist'),
  @("$base\incb_p01_v0_1_2\dist\INC_B_P01_v0.1.2.html", '56900DFEFC03E8CFA928741012485533BE34AE6509830299BFB058025D3AC18C', 'v012_dist'),
  @("$lay\ref\INC_B_P01_v0.1.3.html", $V013_SHA, 'layout_ref_v013'),
  @("$cd\refs_v0_2\INC_B_P01_v0.2_rules_spec.html", '6D2523E98EE4FB604A7762FD3AFE323F1D1BF91C57CF48F5E5776AEFF9A880CD', 'refs_spec'),
  @($cfgLock, $CFG_LOCK_SHA, 'cfg_lock_copy')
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
  $cNow = ShaOf $cfgPath; if ($cNow -ne $CFG_LOCK_SHA) { $r += ('config_lock=' + $cNow) }
  return ($r -join ' ')
}
function ReadShared([string]$p) {
  $fs = New-Object IO.FileStream($p, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite)
  $bytes = New-Object byte[] $fs.Length; $null = $fs.Read($bytes, 0, $bytes.Length); $fs.Close(); return ,$bytes
}
function CodexErrors([string]$txt) {
  $ls = $txt -split "`r?`n"; $n = $ls.Count; $from = [Math]::Max(0, $n - 60)
  $r = @(); for ($i = $from; $i -lt $n; $i++) { if ($ls[$i] -cmatch '^ERROR: ') { $r += $ls[$i] } }
  return ,$r
}

# ---- init ----
if (Test-Path $flag) { Move-Item $flag ("$rd\EXIT_$tag.prev_" + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.flag') }
if (Test-Path $rlog) { $i = 1; while (Test-Path "$rd\codex_$rt.runner.run$i.log") { $i++ }; Move-Item $rlog "$rd\codex_$rt.runner.run$i.log"; if (Test-Path $err) { Move-Item $err "$rd\codex_$rt.log.run$i.err" } }
if (-not (Test-Path $log)) { [IO.File]::WriteAllText($log, '', $ascii) }
[IO.File]::WriteAllText($rlog, '', $ascii); [IO.File]::WriteAllText($err, '', $ascii)
$PID | Set-Content -Encoding ascii "$rd\codex_${rt}_wrapper.pid"
L ('START ' + (Get-Date -Format o) + ' wrapper_pid=' + $PID + ' runner=run_' + $rt + '.ps1 model=' + $model + ' effort=' + $effort + ' tier=default project=' + $cd)
if (-not (Test-Path $cd)) { Fin 'FAIL' ('project_missing ' + $cd) 3 }
$w0 = Watch; if ($w0) { Fin 'FAIL' ('precheck_sha_mismatch ' + $w0) 3 }
$c0 = ShaOf $cfgPath; if ($c0 -ne $CFG_LOCK_SHA) { Fin 'FAIL' ('project_config_not_C8ACDEC0_at_start ' + $c0) 3 }
$PREBUILD_SHA = 'NONE'
if (Test-Path $dist) {
  $PREBUILD_SHA = ShaOf $dist
  New-Item -ItemType Directory -Force -Path $partDir | Out-Null
  $tgt = $partF; if (Test-Path $tgt) { $tgt = "$partDir\INC_B_P01_v0.2.4." + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.html' }
  Move-Item -LiteralPath $dist $tgt
  L ('PREFLIGHT moved existing dist -> ' + $tgt + ' sha=' + $PREBUILD_SHA)
  $script:prot += ,@($tgt, $PREBUILD_SHA, 'prebuild_partial')
} elseif (Test-Path $partF) { $PREBUILD_SHA = ShaOf $partF; $script:prot += ,@($partF, $PREBUILD_SHA, 'prebuild_partial') }
if (Test-Path $dist) { Fin 'FAIL' 'dist_still_present_after_move' 3 }
foreach ($f in (Get-ChildItem -LiteralPath "$cd\tools" -File)) { $script:prot += ,@($f.FullName, (ShaOf $f.FullName), ('tools_' + $f.Name)) }
foreach ($n in @("run_$rt.ps1", "cfg_diff_$rt.cjs", "_start_$rt.ps1", "prompt_$rt.txt", "cfg_lock_C8ACDEC0.ts", "RULES_AGENTS_S6.md", "TASK_CODEX_v0_2_4.md")) { $script:prot += ,@("$rd\$n", (ShaOf "$rd\$n"), ('rd_' + $n)) }
$script:prot += ,@("$cd\TASK_CODEX_v0_2_4.md", (ShaOf "$cd\TASK_CODEX_v0_2_4.md"), 'task_book')
$mc = 'C:\Users\Administrator\.codex\models_cache.json'
$mt = if (Test-Path $mc) { [IO.File]::ReadAllText($mc) } else { '' }
if ($mt -notmatch '"slug"\s*:\s*"gpt-6\.1-sol"') { Fin 'FAIL' 'MODEL_UNAVAILABLE gpt-6.1-sol not in models_cache (no astra upgrade)' 5 }
L ('PREFLIGHT model gpt-6.1-sol present; effort=max tier=default; protected=' + $script:prot.Count + ' OK; config_lock=' + $c0 + ' prebuild=' + $PREBUILD_SHA + ' task_book=' + (ShaOf "$cd\TASK_CODEX_v0_2_4.md") + ' tools_build=' + (ShaOf "$cd\tools\build_v12.mjs") + ' tools_test=' + (ShaOf "$cd\tools\test_v12.mjs"))

# ---- Codex attempts ----
$ran = $false; $wdKill = ''; $hdrBad = ''; $code = -1; $nCap = 0; $nOther = 0; $round = 0
while (-not $ran) {
  $round++
  $off = (Get-Item $err).Length
  $out = "$rd\last_msg_$rt.txt"
  L ('ATTEMPT r' + $round + ' model=' + $model + ' effort=' + $effort + ' tier=default ' + (Get-Date -Format o))
  $cmdf = "$rd\_codex_attempt_$rt.cmd"
  # NO service_tier=fast — use default only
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
          if ($mm.Groups[1].Value -ne $model -or $me.Groups[1].Value -ne $effort) { $hdrBad = $hl; L ('HEADER_MISMATCH -> kill (no downgrade/upgrade) ' + $hl); KillTree $p.Id; break }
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
  if (-not $hdrSeen -and $code -ne 0) { $mm = [regex]::Match($new, '(?m)^model:\s*(\S+)'); if ($mm.Success -and $mm.Groups[1].Value -ne $model) { Fin 'FAIL' ('MODEL_DOWNGRADE_HEADER post r' + $round + ' model=' + $mm.Groups[1].Value) 5 } }
  $nomodel = ($code -ne 0) -and [bool]($ce | Where-Object { $_ -match 'model_not_found|model .*does not exist|unknown model|unsupported model|not supported.*model|model.*not available' })
  $capHit  = ($code -ne 0) -and [bool]($ce | Where-Object { $_ -match 'at capacity|rate limit|too many requests|\b429\b|overloaded' })
  $mot     = ($code -ne 0) -and [bool]($ce | Where-Object { $_ -match 'max_output_tokens' })
  $short   = ($code -ne 0) -and ($runSec -lt 180)
  $kind = 'final'
  if ($nomodel) { $kind = 'nomodel' } elseif ($capHit) { $kind = 'capacity' } elseif ($mot) { $kind = 'max_output_tokens' } elseif ($short) { $kind = 'short_exit' }
  L ('ATTEMPT_END r' + $round + ' exit=' + $code + ' runSec=' + $runSec + ' kind=' + $kind + ' codex_errors=[' + $ceTxt + '] config=' + (ShaOf $cfgPath) + ' dist=' + (ShaOf $dist) + ' ' + (Get-Date -Format o))
  if ($kind -eq 'nomodel') { Fin 'FAIL' ('MODEL_UNAVAILABLE gpt-6.1-sol rejected by service (no astra upgrade) err=' + $ceTxt) 5 }
  if ($kind -eq 'final') { $ran = $true; break }
  if ($kind -eq 'capacity') { $nCap++; L ('RETRYABLE capacity #' + $nCap + '/' + $maxCap); if ($nCap -ge $maxCap) { Fin 'FAIL' ('BLOCKED capacity ' + $maxCap + ' rounds') 4 } }
  else { $nOther++; L ('RETRYABLE ' + $kind + ' #' + $nOther + '/' + $maxOther); if ($nOther -gt $maxOther) { Fin 'FAIL' ('BLOCKED retryable ' + $kind + ' exceeded ' + $maxOther + ' retries') 4 } }
  L ('WAIT ' + $waitSec + 's same-tier retry')
  for ($s = 0; $s -lt $waitSec; $s += 15) { Start-Sleep -Seconds 15; $wd = Watch; if ($wd) { Fin 'FAIL' ('WATCHDOG during wait ' + $wd) 7 } }
}
L ('CODEX_DONE exit=' + $code + ' rounds=' + $round + ' cap=' + $nCap + ' other=' + $nOther + ' ' + (Get-Date -Format o))

# ---- gate (build stage only; no zip/bot/box) ----
Start-Sleep -Seconds 10
Set-Location $cd
$t = & npm test 2>&1 | Out-String; $tok = ($LASTEXITCODE -eq 0); [IO.File]::WriteAllText("$rd\npm_test_after_$rt.txt", $t, $ascii)
$sha = ShaOf $dist; $size = if (Test-Path $dist) { (Get-Item $dist).Length } else { 0 }
$le2mb = ($size -gt 0) -and ($size -le 2000000)
$cfg = ShaOf $cfgPath; $wEnd = Watch
& node $cfgDiffJs $cfgLock $cfgPath "$rd\cfg_diff_final_$rt.json" 2>&1 | ForEach-Object { L ('CFGDIFF ' + $_) }
$cfgOk = ($LASTEXITCODE -eq 0)
$html = if (Test-Path $dist) { [IO.File]::ReadAllText($dist) } else { '' }
$ver = $html.Contains('content="INC_B_P01 v0.2.4"')
$emb = $html.Contains('__WOS1_CONFIG_SHA="' + $cfg.ToLower() + '"')
$ext = ([regex]::Matches($html, '(?i)(<script[^>]+src\s*=\s*["'']?https?:|<link[^>]+href\s*=\s*["'']?https?:|<img[^>]+src\s*=\s*["'']?https?:|url\(\s*["'']?https?:|@import\s+["'']?https?:)')).Count
$newBuild = ($sha -ne 'MISSING') -and ($sha -ne $PREBUILD_SHA) -and ($sha -ne $V023_SHA) -and ($sha -ne $V022_SHA) -and ($sha -ne $V021_SHA) -and ($sha -ne $V02_SHA)
$cfgFrozen = ($cfg -eq $CFG_LOCK_SHA)
$stOk = Test-Path $statusF
L ('GATE dist_sha=' + $sha + ' size=' + $size + ' le_2MB=' + $le2mb + ' new_build=' + $newBuild + ' version=' + $ver + ' embedded_cfg=' + $emb + ' ext_links=' + $ext + ' config_sha=' + $cfg + ' cfg_frozen=' + $cfgFrozen + ' cfg_diff_pass=' + $cfgOk + ' protected_watch=' + ($(if ($wEnd) { $wEnd } else { 'OK' })) + ' npm_test=' + $tok + ' status=' + $stOk + ' codex_exit=' + $code + ' prebuild=' + $PREBUILD_SHA + ' v023=' + $V023_SHA + ' v022=' + $V022_SHA)
$hard = $newBuild -and ($size -gt 0) -and $le2mb -and $ver -and $emb -and ($ext -eq 0) -and $cfgOk -and $cfgFrozen -and (-not $wEnd) -and $tok
if (-not $hard) { Fin 'FAIL' ('hard_gate_failed (see GATE) cfg_diff_pass=' + $cfgOk + ' cfg_frozen=' + $cfgFrozen + ' npm_test=' + $tok + ' version=' + $ver + ' new_build=' + $newBuild + ' le_2MB=' + $le2mb + ' watch=' + $wEnd) 6 }
Fin 'PASS' ('dist_sha=' + $sha + ' size=' + $size + ' le_2MB=' + $le2mb + ' config_lock=' + $CFG_LOCK_SHA + ' status=' + $stOk) 0
