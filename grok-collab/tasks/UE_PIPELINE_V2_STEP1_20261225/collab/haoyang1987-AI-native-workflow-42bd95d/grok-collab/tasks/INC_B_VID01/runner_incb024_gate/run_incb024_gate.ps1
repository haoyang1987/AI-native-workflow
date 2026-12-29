# INC_B_P01 v0.2.4 HARD-gate runner (acc+bot+creative mute shots). Dist locked 3DB69019; CONFIG locked C8ACDEC0.
# Model gpt-6.1-sol / max / default (NO service_tier=fast / priority). Capacity -> wait 600s same-tier, max 36, no astra upgrade.
# Do NOT rebuild dist unless missing and rebuild restores same SHA. Do NOT modify src/config.ts or gameplay source.
# End: Codex exit -> npm test -> GATE -> stage+zip+EXIT PASS/DONE/FAIL. No box copy.
$env:PATH = 'C:\Users\Administrator\tools\node-v24.22.0-win-x64;' + $env:PATH
$base   = 'C:\Users\Administrator\playable_k2'
$rd     = 'C:\Users\Administrator\inc_b_v0_2_4_gate'
$cd     = "$base\inc_b_v0_2_4"
$old023 = "$base\inc_b_v0_2_3"
$old022 = "$base\inc_b_v0_2_2"
$old021 = "$base\inc_b_v0_2_1"
$oldV02 = "$base\inc_b_v0_2"
$old    = "$base\incb_p01_v0_1_3"
$lay    = "$base\inc_b_v0_2_layout"
$tag    = 'incb024_gate'
$rt     = 'incb024_gate'
$log    = "$rd\codex_$rt.log"
$rlog   = "$rd\codex_$rt.runner.log"
$err    = "$rd\codex_$rt.log.err"
$flag   = "$rd\EXIT_$tag.flag"
$prompt = "$rd\prompt_$rt.txt"
$cfgLockCopy = "$rd\cfg_lock_C8ACDEC0.ts"
$cfgDiffJs = "$rd\cfg_diff_$tag.cjs"
$exe    = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$model  = 'gpt-6.1-sol'; $effort = 'max'
$CFG_BASE_SHA = '722C6912A7D4972524CB0A71BD480CFEDC121A6055BA043A7BB41D6A8F46CD7D'
$CFG_021_SHA  = 'A92B1D3B7E7784C96F594D66C0F6B8895E4FD90ADA244ABEAAF2DE367D6265F1'
$CFG_LOCK_SHA = 'C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E'
$V022_SHA = 'C68DB8B6239E7ECB5025DC228619FB4B63C08C8AD06C291DCD4F0F3DE55E5948'
$V021_SHA = 'D1D7B4A58D4078C3F5AF2E1C3FDC1D5AB74EEC4832AEFFCB68351F635DA6135D'
$V02_SHA  = 'F867F0094F34EDDEED26F4BA144964882CE95FE6AD048D875C82E4CC00388066'
$V013_SHA = '044CCF9B3C38DF32815F6895BCDF99E8D090F3182591D7D3F5D86FBA3129CA2D'
$V023_SHA = 'BBB39D9A37F54DB8F26F55FC09BF177E1467CED43E9EFEF4E90456E5D06C9099'
$DIST_LOCK_SHA = '3DB6901918F40EF1F99D11D832A822C8CFF11E7CA17669599A5F4E8C526B915D'
$cfgPath = "$cd\src\config.ts"
$dist    = "$cd\dist\INC_B_P01_v0.2.4.html"
$shots   = "$cd\shots_v0_2_4"
$statusF = "$cd\STATUS_INC_B_P01_v0.2.4.md"
$bsmF    = "$cd\box_sync_manifest.json"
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
  @($cfgLockCopy, $CFG_LOCK_SHA, 'cfg_lock_copy')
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
  $dNow = ShaOf $dist; if ($dNow -ne $DIST_LOCK_SHA) { $r += ('dist_lock=' + $dNow) }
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
L ('START ' + (Get-Date -Format o) + ' wrapper_pid=' + $PID + ' runner=run_' + $rt + '.ps1 model=' + $model + ' effort=' + $effort + ' tier=default project=' + $cd + ' mode=hard_gate')
if (-not (Test-Path $cd)) { Fin 'FAIL' ('project_missing ' + $cd) 3 }
if (-not (Test-Path $dist)) { Fin 'FAIL' 'dist_missing_gate_requires_existing_3DB69019' 3 }
$d0 = ShaOf $dist; if ($d0 -ne $DIST_LOCK_SHA) { Fin 'FAIL' ('dist_not_locked_3DB69019 got=' + $d0) 3 }
$w0 = Watch; if ($w0) { Fin 'FAIL' ('precheck_sha_mismatch ' + $w0) 3 }
$c0 = ShaOf $cfgPath; if ($c0 -ne $CFG_LOCK_SHA) { Fin 'FAIL' ('project_config_not_C8ACDEC0 ' + $c0) 3 }
foreach ($f in (Get-ChildItem -LiteralPath "$cd\tools" -File)) { $script:prot += ,@($f.FullName, (ShaOf $f.FullName), ('tools_' + $f.Name)) }
foreach ($f in (Get-ChildItem -LiteralPath "$cd\src" -File -Recurse)) { $script:prot += ,@($f.FullName, (ShaOf $f.FullName), ('src_' + $f.Name)) }
foreach ($n in @("run_$rt.ps1", "cfg_diff_$tag.cjs", "_start_$rt.ps1", "prompt_$rt.txt", "cfg_lock_C8ACDEC0.ts", "TASK_GATE_incb024.md", "RULES_AGENTS_S6.md")) { $script:prot += ,@("$rd\$n", (ShaOf "$rd\$n"), ('rd_' + $n)) }
$script:prot += ,@($dist, $DIST_LOCK_SHA, 'dist_lock_file')
$mc = 'C:\Users\Administrator\.codex\models_cache.json'
$mt = if (Test-Path $mc) { [IO.File]::ReadAllText($mc) } else { '' }
if ($mt -notmatch '"slug"\s*:\s*"gpt-6\.1-sol"') { Fin 'FAIL' 'MODEL_UNAVAILABLE gpt-6.1-sol not in models_cache (no astra upgrade)' 5 }
L ('PREFLIGHT model gpt-6.1-sol present; effort=max tier=default; protected=' + $script:prot.Count + ' OK; config=' + $c0 + ' dist=' + $d0 + ' task=' + (ShaOf "$rd\TASK_GATE_incb024.md"))

# ---- Codex attempts ----
$ran = $false; $wdKill = ''; $hdrBad = ''; $code = -1; $nCap = 0; $nOther = 0; $round = 0
while (-not $ran) {
  $round++
  $off = (Get-Item $err).Length
  $out = "$rd\last_msg_$rt.txt"
  L ('ATTEMPT r' + $round + ' model=' + $model + ' effort=' + $effort + ' tier=default ' + (Get-Date -Format o))
  $cmdf = "$rd\_codex_attempt_$rt.cmd"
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

# ---- gate ----
Start-Sleep -Seconds 10
Set-Location $cd
$t = & npm test 2>&1 | Out-String; $tok = ($LASTEXITCODE -eq 0); [IO.File]::WriteAllText("$rd\npm_test_after_$tag.txt", $t, $ascii)
$sha = ShaOf $dist; $size = if (Test-Path $dist) { (Get-Item $dist).Length } else { 0 }
$le2mb = ($size -gt 0) -and ($size -le 2000000)
$cfg = ShaOf $cfgPath; $wEnd = Watch
& node $cfgDiffJs $cfgLockCopy $cfgPath "$rd\cfg_diff_final_$tag.json" 2>&1 | ForEach-Object { L ('CFGDIFF ' + $_) }
$cfgOk = ($LASTEXITCODE -eq 0)
$html = if (Test-Path $dist) { [IO.File]::ReadAllText($dist) } else { '' }
$ver = $html.Contains('content="INC_B_P01 v0.2.4"')
$emb = $html.Contains('__WOS1_CONFIG_SHA="' + $cfg.ToLower() + '"')
$ext = ([regex]::Matches($html, '(?i)(<script[^>]+src\s*=\s*["'']?https?:|<link[^>]+href\s*=\s*["'']?https?:|<img[^>]+src\s*=\s*["'']?https?:|url\(\s*["'']?https?:|@import\s+["'']?https?:)')).Count
$distLocked = ($sha -eq $DIST_LOCK_SHA)
$cfgLocked = ($cfg -eq $CFG_LOCK_SHA)
$need = @('E0_open_truck.png','E1_kitchen_truck.png','E2_load_pulse.png','V1_cam_follow_ambush.png','V2a_ambush_1.png','V2b_ambush_2.png','V2c_ambush_3.png','V3_defense_entry.png','V4_cta.png','shots_log.json','bot_runs.json')
$miss = @($need | Where-Object { -not (Test-Path "$shots\$_") })
$stOk = Test-Path $statusF; $bsOk = Test-Path $bsmF
$botOk = $false; $botInfo = ''
if (Test-Path "$shots\bot_runs.json") {
  try {
    $brRaw = Get-Content "$shots\bot_runs.json" -Raw -Encoding UTF8 | ConvertFrom-Json
    $br = @($brRaw)
    if ($brRaw.PSObject.Properties.Name -contains 'runs') { $br = @($brRaw.runs) }
    $ng = @($br | Where-Object { $_.choice -eq 'guard' }).Count
    $nf = @($br | Where-Object { $_.choice -eq 'fleet' }).Count
    $botInfo = 'runs=' + $br.Count + ' guard=' + $ng + ' fleet=' + $nf
    $botOk = ($ng -ge 1) -and ($nf -ge 1)
  } catch { $botInfo = 'parse_error' }
}
$bsMis = @()
if ($bsOk) {
  try {
    $bj = Get-Content $bsmF -Raw -Encoding UTF8 | ConvertFrom-Json
    if (-not $bj.files) { $bsMis += 'no_files_property' }
    else {
      foreach ($e in @($bj.files)) {
        $src = $e.src; if (-not $src) { $src = $e.path }
        if ($src -and ((ShaOf $src) -ne ('' + $e.sha256).ToUpper())) { $bsMis += $src }
      }
    }
  } catch { $bsMis += 'parse_error' }
}
$shotBad = @()
$hV1  = ShaOf "$shots\V1_cam_follow_ambush.png"
$hV2a = ShaOf "$shots\V2a_ambush_1.png"
$hV2b = ShaOf "$shots\V2b_ambush_2.png"
$hV2c = ShaOf "$shots\V2c_ambush_3.png"
$hV3  = ShaOf "$shots\V3_defense_entry.png"
$hV4  = ShaOf "$shots\V4_cta.png"
if ($hV2a -ne 'MISSING' -and $hV2a -eq $hV2b) { $shotBad += 'V2a_eq_V2b' }
if ($hV2a -ne 'MISSING' -and $hV2a -eq $hV2c) { $shotBad += 'V2a_eq_V2c' }
if ($hV2b -ne 'MISSING' -and $hV2b -eq $hV2c) { $shotBad += 'V2b_eq_V2c' }
# sample event policy soft-check from shots_log if present
$sampleBad = @()
if (Test-Path "$shots\shots_log.json") {
  try {
    $sl = Get-Content "$shots\shots_log.json" -Raw -Encoding UTF8 | ConvertFrom-Json
    $caps = @()
    if ($sl.captures) { $caps = @($sl.captures) }
    elseif ($sl.screenshots) { $caps = @($sl.screenshots) }
    $ev = @{}
    foreach ($c in $caps) {
      $nm = '' + $c.name; if (-not $nm) { $nm = '' + $c.file }
      $e = '' + $c.event
      if ($nm) { $ev[$nm] = $e }
    }
    $e2b = $ev['V2b_ambush_2.png']; $e2c = $ev['V2c_ambush_3.png']
    if ($e2b -and ($e2b -notmatch 'banditGrab|grab|carry')) { $sampleBad += ('V2b_event=' + $e2b) }
    if ($e2c -and ($e2c -match 'truckIntercepted\+')) { $sampleBad += ('V2c_decay=' + $e2c) }
    if ($e2b -and ($e2b -match 'truckIntercepted\+')) { $sampleBad += ('V2b_decay=' + $e2b) }
  } catch { $sampleBad += 'shots_log_parse_error' }
}
$shotInfo = 'V1=' + $hV1.Substring(0,[Math]::Min(16,$hV1.Length)) + ' V2a=' + $hV2a.Substring(0,[Math]::Min(16,$hV2a.Length)) + ' V2b=' + $hV2b.Substring(0,[Math]::Min(16,$hV2b.Length)) + ' V2c=' + $hV2c.Substring(0,[Math]::Min(16,$hV2c.Length)) + ' V3=' + $hV3.Substring(0,[Math]::Min(16,$hV3.Length)) + ' V4=' + $hV4.Substring(0,[Math]::Min(16,$hV4.Length))
L ('GATE dist_sha=' + $sha + ' size=' + $size + ' le_2MB=' + $le2mb + ' dist_locked=' + $distLocked + ' version=' + $ver + ' embedded_cfg=' + $emb + ' ext_links=' + $ext + ' config_sha=' + $cfg + ' cfg_locked=' + $cfgLocked + ' cfg_diff_pass=' + $cfgOk + ' protected_watch=' + ($(if ($wEnd) { $wEnd } else { 'OK' })) + ' npm_test=' + $tok + ' shots_missing=' + ($miss -join ',') + ' shot_bad=' + ($shotBad -join ',') + ' sample_bad=' + ($sampleBad -join ',') + ' bot=' + $botInfo + ' status=' + $stOk + ' box_sync_manifest=' + $bsOk + ' manifest_sha_mismatch=' + ($bsMis -join ',') + ' shots=' + $shotInfo + ' codex_exit=' + $code)
$hard = $distLocked -and ($size -gt 0) -and $le2mb -and $ver -and $emb -and ($ext -eq 0) -and $cfgOk -and $cfgLocked -and (-not $wEnd) -and $tok
if (-not $hard) { Fin 'FAIL' ('hard_gate_failed (see GATE) dist_locked=' + $distLocked + ' cfg_diff_pass=' + $cfgOk + ' cfg_locked=' + $cfgLocked + ' npm_test=' + $tok + ' version=' + $ver + ' le_2MB=' + $le2mb + ' emb=' + $emb + ' ext=' + $ext + ' watch=' + $wEnd) 6 }
$soft = ($miss.Count -eq 0) -and ($shotBad.Count -eq 0) -and ($sampleBad.Count -eq 0) -and $stOk -and $bsOk -and ($bsMis.Count -eq 0) -and $botOk

# ---- pack ----
$stage = "$rd\box_sync_$tag"; $zip = "$rd\box_sync_$tag.zip"
if (Test-Path $stage) { Remove-Item $stage -Recurse -Force }; if (Test-Path $zip) { Remove-Item $zip -Force }
New-Item -ItemType Directory -Force -Path "$stage\shots_INC_B_v0.2.4" | Out-Null
$items = @()
Copy-Item -LiteralPath $dist "$stage\INC_B_P01_v0.2.4.html"; $items += ,@('INC_B_P01_v0.2.4.html', '/workspace/playable/wos1/INC_B_P01_v0.2.4.html')
if ($stOk) { Copy-Item -LiteralPath $statusF "$stage\STATUS_INC_B_P01_v0.2.4.md"; $items += ,@('STATUS_INC_B_P01_v0.2.4.md', '/workspace/tasks/INC_B_VID01/STATUS_INC_B_P01_v0.2.4.md') }
if ($bsOk) { Copy-Item -LiteralPath $bsmF "$stage\box_sync_manifest.json"; $items += ,@('box_sync_manifest.json', '/workspace/playable/wos1/shots_INC_B_v0.2.4/box_sync_manifest.json') }
Copy-Item -LiteralPath "$rd\cfg_diff_final_$tag.json" "$stage\cfg_diff_final_$tag.json" -ErrorAction SilentlyContinue
if (Test-Path "$rd\cfg_diff_final_$tag.json") { $items += ,@("cfg_diff_final_$tag.json", "/workspace/playable/wos1/shots_INC_B_v0.2.4/cfg_diff_final_$tag.json") }
Copy-Item -LiteralPath "$rd\npm_test_after_$tag.txt" "$stage\npm_test_after_$tag.txt"; $items += ,@("npm_test_after_$tag.txt", "/workspace/playable/wos1/shots_INC_B_v0.2.4/npm_test_after_$tag.txt")
if (Test-Path $shots) { foreach ($f in (Get-ChildItem -LiteralPath $shots -File)) { Copy-Item -LiteralPath $f.FullName "$stage\shots_INC_B_v0.2.4\$($f.Name)"; $items += ,@("shots_INC_B_v0.2.4/$($f.Name)", "/workspace/playable/wos1/shots_INC_B_v0.2.4/$($f.Name)") } }
$mf = @()
foreach ($it in $items) { $fp = Join-Path $stage ($it[0] -replace '/', '\'); $mf += ('{"path":"' + $it[0] + '","box":"' + $it[1] + '","sha256":"' + (ShaOf $fp).ToLower() + '","bytes":' + (Get-Item -LiteralPath $fp).Length + '}') }
$dsLow = $sha.ToLower(); $stageDist = (ShaOf "$stage\INC_B_P01_v0.2.4.html")
$pm = '{"package":"INC_B_P01 v0.2.4 gate","packed_at":"' + (Get-Date -Format o) + '","gate":"' + $(if ($soft) { 'PASS' } else { 'DONE' }) + '","dist_sha256":"' + $dsLow + '","config_sha256":"' + $cfg.ToLower() + '","files":[' + ($mf -join ',') + ']}'
[IO.File]::WriteAllText("$stage\pack_manifest.json", $pm, (New-Object Text.UTF8Encoding $false))
if ($stageDist -ne $sha) { Fin 'FAIL' ('pack_dist_sha_mismatch stage=' + $stageDist + ' dist=' + $sha) 6 }
Compress-Archive -Path "$stage\*" -DestinationPath $zip -CompressionLevel Optimal
$zsha = ShaOf $zip; $zsz = if (Test-Path $zip) { (Get-Item $zip).Length } else { 0 }
L ('PACK zip=' + $zip + ' sha=' + $zsha + ' bytes=' + $zsz + ' files=' + $items.Count + ' (pack_manifest.json inside)')
if ($zsha -eq 'MISSING') { Fin 'FAIL' 'zip_failed' 6 }
if ($soft) { Fin 'PASS' ('dist_sha=' + $sha + ' size=' + $size + ' le_2MB=' + $le2mb + ' config_sha=' + $cfg + ' zip_sha=' + $zsha + ' bot=' + $botInfo + ' shot_bad= sample_bad=') 0 }
Fin 'DONE' ('hard_ok soft_incomplete dist_sha=' + $sha + ' size=' + $size + ' le_2MB=' + $le2mb + ' config_sha=' + $cfg + ' shots_missing=' + ($miss -join ',') + ' shot_bad=' + ($shotBad -join ',') + ' sample_bad=' + ($sampleBad -join ',') + ' status=' + $stOk + ' box_sync=' + $bsOk + ' manifest_mismatch=' + $bsMis.Count + ' bot=' + $botInfo + ' zip_sha=' + $zsha) 2
