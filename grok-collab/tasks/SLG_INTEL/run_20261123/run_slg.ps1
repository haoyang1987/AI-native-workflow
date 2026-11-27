# SLG_INTEL 20261123 runner: fetch gpt-6.2-sol max then write gpt-6.2-astra max; Codex fetch fail falls back to admin scripts. default tier only. ASCII comments.
$rd   = 'C:\Users\Administrator\slg_intel\run_20261123'
$exe  = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$rlog = "$rd\runner.log"
$ascii = New-Object System.Text.ASCIIEncoding
function L([string]$s) { [IO.File]::AppendAllText($rlog, $s + "`r`n", $ascii) }
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
function KillTree([int]$id) { Get-CimInstance Win32_Process -Filter "ParentProcessId=$id" | ForEach-Object { KillTree $_.ProcessId }; Stop-Process -Id $id -Force -ErrorAction SilentlyContinue }
function Fin([string]$kind, [string]$why) { $s = 'EXIT ' + $kind + ' ' + $why + ' ' + (Get-Date -Format o); L $s; [IO.File]::WriteAllText("$rd\EXIT_final.flag", $s + "`r`n", $ascii); exit 0 }
function ReadShared([string]$p) { $fs = New-Object IO.FileStream($p, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite); $b = New-Object byte[] $fs.Length; $null = $fs.Read($b,0,$b.Length); $fs.Close(); return ,$b }
$inSha = @{
  "$rd\inputs\filter_rules.yaml"='9280490b54f3200cddb0622ee3f7f224ed8ae03fadf66199a53e016f114fd4da'
  "$rd\inputs\sources.yaml"='a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09'
  "$rd\inputs\video_sources_v1.md"='90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0'
  "$rd\inputs\video_sources_scan_rules_v1.md"='d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c'
  "$rd\inputs\FORMAT_v3.md"='65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731'
}
function WatchIn() { $r=@(); foreach ($k in $inSha.Keys) { $h = ShaOf $k; if ($h -ne $inSha[$k]) { $r += "$k=$h" } }; return ($r -join ' ') }

function Verify([string]$exitF, [datetime]$st) {
  if (-not (Test-Path $exitF)) { return 'no_exit_file' }
  try { $j = [IO.File]::ReadAllText($exitF, [Text.Encoding]::UTF8) | ConvertFrom-Json } catch { return 'exit_json_parse_error' }
  if ($j.result -ne 'PASS') { return ('codex_result=' + $j.result) }
  if (-not $j.evidence -or $j.evidence.Count -lt 1) { return 'no_evidence' }
  foreach ($e in $j.evidence) {
    if (-not (Test-Path -LiteralPath $e.path)) { return ('missing ' + $e.path) }
    $h = ShaOf $e.path; if ($h -ne ([string]$e.sha256).ToLower()) { return ('sha_mismatch ' + $e.path + ' got=' + $h) }
    if ((Get-Item -LiteralPath $e.path).LastWriteTime -lt $st) { return ('stale ' + $e.path) }
  }
  return ''
}

function RunStage([string]$tag, [string]$model, [string]$effort, [int]$timeoutMin, [datetime]$hardStop) {
  $prompt = "$rd\prompt_$tag.txt"; $log = "$rd\codex_$tag.log"; $err = "$rd\codex_$tag.err"; $out = "$rd\last_msg_$tag.txt"; $exitF = "$rd\EXIT_$tag.json"
  if (Test-Path $exitF) { Move-Item $exitF ("$rd\EXIT_$tag.prev_" + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.json') }
  [IO.File]::WriteAllText($err, '', $ascii)
  $round = 0
  while ($true) {
    $round++; $st = Get-Date; $off = (Get-Item $err).Length
    L ("ATTEMPT $tag r$round model=$model effort=$effort tier=default " + (Get-Date -Format o))
    $cmdf = "$rd\_attempt_$tag.cmd"
    $line = '@"' + $exe + '" exec -m ' + $model + ' -c model_reasoning_effort=' + $effort + ' -c sandbox_workspace_write.network_access=true -C "' + $rd + '" -s workspace-write --skip-git-repo-check -o "' + $out + '" - < "' + $prompt + '" 1>> "' + $log + '" 2>> "' + $err + '"'
    [IO.File]::WriteAllText($cmdf, $line + "`r`n@exit /b %ERRORLEVEL%`r`n", $ascii)
    $p = Start-Process -FilePath cmd.exe -ArgumentList @('/d','/c',$cmdf) -WorkingDirectory $rd -WindowStyle Hidden -PassThru
    $null = $p.Handle; $p.Id | Set-Content -Encoding ascii "$rd\codex_${tag}_cmd.pid"
    $hdr = $false; $bad = ''
    while (-not $p.HasExited) {
      $null = $p.WaitForExit(15000)
      if (-not $hdr) {
        $b = ReadShared $err
        if ($b.Length -gt $off) { $t = [Text.Encoding]::UTF8.GetString($b,[int]$off,[int]($b.Length-$off)); $mm=[regex]::Match($t,'(?m)^model:\s*(\S+)'); $me=[regex]::Match($t,'(?m)^reasoning effort:\s*(\S+)')
          if ($mm.Success -and $me.Success) { $hdr=$true; L ("HEADER $tag r$round model=" + $mm.Groups[1].Value + ' reasoning_effort=' + $me.Groups[1].Value)
            if ($mm.Groups[1].Value -ne $model -or $me.Groups[1].Value -ne $effort) { $bad='header_mismatch'; KillTree $p.Id; break } } }
      }
      $w = WatchIn; if ($w) { $bad = 'inputs_changed ' + $w; KillTree $p.Id; break }
      if (((Get-Date) - $st).TotalMinutes -gt $timeoutMin -or (Get-Date) -gt $hardStop) { $bad = 'timeout'; L "TIMEOUT $tag"; KillTree $p.Id; break }
    }
    $p.WaitForExit(); $code = $p.ExitCode
    if ($bad -and $bad -ne 'timeout') { return ('FAIL ' + $bad) }
    Start-Sleep 3
    $b = ReadShared $err; $new = ''; if ($b.Length -gt $off) { $new = [Text.Encoding]::UTF8.GetString($b,[int]$off,[int]($b.Length-$off)) }
    $cap = ($code -ne 0) -and ($new -match 'at capacity|rate limit|too many requests|\b429\b|overloaded')
    L ("ATTEMPT_END $tag r$round exit=$code cap=$cap runSec=" + [int]((Get-Date)-$st).TotalSeconds)
    if ($cap) {
      if ($round -ge 6) { return 'FAIL capacity_6_rounds' }
      if ((Get-Date).AddSeconds(600) -gt $hardStop) { return 'FAIL capacity_no_time_left' }
      L "WAIT 600s same-tier retry"; Start-Sleep 600; continue
    }
    $v = Verify $exitF $st
    if ($v) { return ('FAIL verify ' + $v) }
    return 'PASS'
  }
}

function RunAdminFetch() {
  $srcDir = "$rd\fallback_sources"
  $dstDir = "$rd\work\sources"
  New-Item -ItemType Directory -Force -Path $dstDir | Out-Null
  if (Test-Path $srcDir) {
    Copy-Item -Path (Join-Path $srcDir '*') -Destination $dstDir -Recurse -Force
  }
  if (-not (Test-Path (Join-Path $dstDir 'prepare.py'))) { return 'FAIL admin_missing_prepare' }
  L ('ADMIN_FETCH_START ' + (Get-Date -Format o))
  $env:PYTHONIOENCODING = 'utf-8'
  $p1 = Start-Process -FilePath python.exe -ArgumentList @('prepare.py') -WorkingDirectory $dstDir -NoNewWindow -Wait -PassThru -RedirectStandardOutput "$rd\work\prepare.out" -RedirectStandardError "$rd\work\prepare.err"
  L ('prepare exit=' + $p1.ExitCode)
  if ($p1.ExitCode -ne 0) { return ('FAIL admin_prepare ' + $p1.ExitCode) }
  $p2 = Start-Process -FilePath python.exe -ArgumentList @('run_all.py') -WorkingDirectory $dstDir -NoNewWindow -Wait -PassThru -RedirectStandardOutput "$rd\work\run_all.out" -RedirectStandardError "$rd\work\run_all.err"
  L ('run_all exit=' + $p2.ExitCode)
  if ($p2.ExitCode -ne 0) { return ('FAIL admin_run_all ' + $p2.ExitCode) }
  $p3 = Start-Process -FilePath python.exe -ArgumentList @('finalize.py') -WorkingDirectory $dstDir -NoNewWindow -Wait -PassThru -RedirectStandardOutput "$rd\work\finalize.out" -RedirectStandardError "$rd\work\finalize.err"
  L ('finalize exit=' + $p3.ExitCode)
  if ($p3.ExitCode -ne 0) { return ('FAIL admin_finalize ' + $p3.ExitCode) }
  $v = Verify "$rd\EXIT_fetch.json" ([datetime]'2026-11-23T05:50:00')
  if ($v) { return ('FAIL admin_verify ' + $v) }
  L 'ADMIN_FETCH_PASS'
  return 'PASS'
}

$PID | Set-Content -Encoding ascii "$rd\wrapper.pid"
if (Test-Path "$rd\EXIT_final.flag") { Move-Item "$rd\EXIT_final.flag" ("$rd\EXIT_final.prev_" + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.flag') }
L ('START ' + (Get-Date -Format o) + " wrapper_pid=$PID")
$w0 = WatchIn; if ($w0) { Fin 'FAIL' ('precheck_inputs ' + $w0) }
$mc = [IO.File]::ReadAllText('C:\Users\Administrator\.codex\models_cache.json')
if ($mc -notmatch '"slug"\s*:\s*"gpt-6\.2-sol"' -or $mc -notmatch '"slug"\s*:\s*"gpt-6.2-astra"') { Fin 'FAIL' 'MODEL_UNAVAILABLE' }
$hardStop = [datetime]'2026-11-23T08:38:00'
$fetchStop = [datetime]'2026-11-23T08:00:00'
$r1 = RunStage 'fetch' 'gpt-6.2-sol' 'max' 30 $fetchStop
L "STAGE fetch => $r1"
if ($r1 -ne 'PASS') {
  L ("fetch Codex not PASS: " + $r1 + " ; fallback to date-patched admin scripts")
  $r1b = RunAdminFetch
  L "STAGE fetch_admin => $r1b"
  if ($r1b -eq 'PASS') { $r1 = 'PASS_ADMIN' }
  elseif (-not ((Test-Path "$rd\work\raw\video_prototype\20261123.jsonl") -or (Test-Path "$rd\work\fetch_summary.md"))) { Fin 'FAIL' ("fetch " + $r1 + " admin=" + $r1b) }
  else { L 'admin not PASS but partial raw/summary exists; continue write stage with partial data'; $r1 = $r1 + ';admin=' + $r1b }
}
$r2 = RunStage 'write' 'gpt-6.2-astra' 'max' 45 $hardStop
L "STAGE write => $r2"
if ($r2 -ne 'PASS') { Fin 'FAIL' ("fetch=$r1 write=$r2") }
$shaD = ShaOf "$rd\reports\slg_intel_20261123.md"
$shaDa = ShaOf "$rd\reports\slg_intel_20261123_appendix.md"
$shaW = ShaOf "$rd\reports\slg_weekly_20261123.md"
$shaWa = ShaOf "$rd\reports\slg_weekly_20261123_appendix.md"
$shaS = ShaOf "$rd\reports\selfcheck_20261123.txt"
Fin 'PASS' ("fetch=$r1 write=$r2 daily=" + $shaD + " daily_app=" + $shaDa + " weekly=" + $shaW + " weekly_app=" + $shaWa + " selfcheck=" + $shaS)
