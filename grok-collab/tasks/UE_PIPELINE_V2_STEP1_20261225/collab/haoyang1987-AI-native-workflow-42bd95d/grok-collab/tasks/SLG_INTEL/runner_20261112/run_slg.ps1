# SLG_INTEL P0 20261112 runner: stage fetch (gpt-6.1-sol max) then write (gpt-6-astra max). default tier only. ASCII comments.
$rd   = 'C:\Users\Administrator\slg_intel\run_20261112'
$exe  = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$rlog = "$rd\runner.log"
$ascii = New-Object System.Text.ASCIIEncoding
function L([string]$s) { [IO.File]::AppendAllText($rlog, $s + "`r`n", $ascii) }
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
function KillTree([int]$id) { Get-CimInstance Win32_Process -Filter "ParentProcessId=$id" | ForEach-Object { KillTree $_.ProcessId }; Stop-Process -Id $id -Force -ErrorAction SilentlyContinue }
function Fin([string]$kind, [string]$why) { $s = 'EXIT ' + $kind + ' ' + $why + ' ' + (Get-Date -Format o); L $s; [IO.File]::WriteAllText("$rd\EXIT_final.flag", $s + "`r`n", $ascii); exit 0 }
function ReadShared([string]$p) { $fs = New-Object IO.FileStream($p, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite); $b = New-Object byte[] $fs.Length; $null = $fs.Read($b,0,$b.Length); $fs.Close(); return ,$b }
$inSha = @{ "$rd\inputs\filter_rules.yaml"='687c8b0c480663e50427304bfc3f8321ec8da3d5ee8f323f7886effdfdc29fb2'; "$rd\inputs\sources.yaml"='c52d2ffc2950767d6e57b045c407062f0332c3fe9c9ba2df36c7a905cd45e41e' }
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
      if ((Get-Date).AddSeconds(600) -gt $hardStop) { return 'FAIL capacity_no_time_left' }
      L "WAIT 600s same-tier retry"; Start-Sleep 600; continue
    }
    $v = Verify $exitF $st
    if ($v) { return ('FAIL verify ' + $v) }
    return 'PASS'
  }
}

$PID | Set-Content -Encoding ascii "$rd\wrapper.pid"
if (Test-Path "$rd\EXIT_final.flag") { Move-Item "$rd\EXIT_final.flag" ("$rd\EXIT_final.prev_" + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.flag') }
L ('START ' + (Get-Date -Format o) + " wrapper_pid=$PID")
$w0 = WatchIn; if ($w0) { Fin 'FAIL' ('precheck_inputs ' + $w0) }
$mc = [IO.File]::ReadAllText('C:\Users\Administrator\.codex\models_cache.json')
if ($mc -notmatch '"slug"\s*:\s*"gpt-6\.1-sol"' -or $mc -notmatch '"slug"\s*:\s*"gpt-6-astra"') { Fin 'FAIL' 'MODEL_UNAVAILABLE' }
$hardStop = [datetime]'2026-11-12T08:38:00'
$fetchStop = $hardStop.AddMinutes(-25)
$r1 = RunStage 'fetch' 'gpt-6.1-sol' 'max' 45 $fetchStop
L "STAGE fetch => $r1"
if ($r1 -ne 'PASS') {
  if (-not (Test-Path "$rd\work\raw\store_public\20261112.jsonl")) { Fin 'FAIL' ("fetch " + $r1) }
  L 'fetch not PASS but store raw exists; continue write stage with partial data'
}
$r2 = RunStage 'write' 'gpt-6-astra' 'max' 40 $hardStop
L "STAGE write => $r2"
if ($r2 -ne 'PASS') { Fin 'FAIL' ("fetch=$r1 write=$r2") }
$shaBody = ShaOf "$rd\reports\slg_intel_20261112.md"
$shaApp  = ShaOf "$rd\reports\slg_intel_20261112_appendix.md"
Fin 'PASS' ("fetch=$r1 write=$r2 report_sha=" + $shaBody + " appendix_sha=" + $shaApp)
