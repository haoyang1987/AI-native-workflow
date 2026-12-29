# AI_APP_LANDSCAPE adclaw_cli_check runner (read-only). ASCII only.
# Model gpt-6.1-sol / max / default tier (NO priority/fast). Capacity: same tier retry every 600s up to 36, never downgrade.
param([string]$model = 'gpt-6.1-sol', [string]$effort = 'max')
$rd     = 'C:\Users\Administrator\ai_app_landscape_adclaw'
$rt     = 'adclaw_cli_check'
$log    = "$rd\codex_$rt.log"
$rlog   = "$rd\codex_$rt.runner.log"
$err    = "$rd\codex_$rt.log.err"
$flag   = "$rd\EXIT_adclaw_cli_check.txt"
$lock   = "$rd\RUNNING.lock"
$prompt = "$rd\prompt_adclaw_cli_check.md"
$sesf   = "$rd\session_$rt.txt"
$exe    = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$adc    = 'C:\Users\Administrator\.adclaw'
$env:PATH = 'C:\Users\Administrator\AppData\Roaming\npm;C:\Users\Administrator\tools\node-v24.22.0-win-x64;' + $env:PATH
$maxCap = 36; $maxOther = 3; $waitSec = 600; $timeoutMin = 60
$ascii  = New-Object System.Text.ASCIIEncoding
$started = Get-Date -Format o
function L([string]$s) { [IO.File]::AppendAllText($rlog, $s + "`r`n", $ascii) }
function WLock([string]$sess) { $t = "session=$sess`r`npid=$PID`r`nstage=$rt`r`nmodel=$model`r`neffort=$effort`r`ntier=default`r`nmachine=BJQJPC-0853`r`nstarted=$started`r`nheartbeat=" + (Get-Date -Format o) + "`r`n"; [IO.File]::WriteAllText($lock, $t, $ascii) }
function AdcHash() { if (-not (Test-Path $adc)) { return 'NO_DIR' }; $s = (Get-ChildItem $adc -Recurse -File -ErrorAction SilentlyContinue | Sort-Object FullName | ForEach-Object { $_.FullName + ':' + (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash }) -join '|'; $b = [Text.Encoding]::UTF8.GetBytes($s); $h = [Security.Cryptography.SHA256]::Create().ComputeHash($b); return ([BitConverter]::ToString($h) -replace '-','') }
function KillTree([int]$id) { Get-CimInstance Win32_Process -Filter "ParentProcessId=$id" | ForEach-Object { KillTree $_.ProcessId }; Stop-Process -Id $id -Force -ErrorAction SilentlyContinue }
function ReadShared([string]$p) { $fs = New-Object IO.FileStream($p, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite); $bytes = New-Object byte[] $fs.Length; $null = $fs.Read($bytes, 0, $bytes.Length); $fs.Close(); return ,$bytes }
function Fin([string]$kind, [string]$why, [int]$code) {
  $sess = if (Test-Path $sesf) { (Get-Content $sesf -Raw).Trim() } else { 'NONE' }
  $s = $kind + ' ' + $rt + ' ' + $why + ' ' + (Get-Date -Format o)
  $body = $s + "`r`nsession=$sess`r`nmodel=$model effort=$effort tier=default`r`nrunner_log=$rlog`r`ncodex_err=$err`r`ncodex_result=$rd\CODEX_RESULT.txt`r`nresult_md=$rd\RESULT_adclaw_cli_check.md`r`nevidence_dir=$rd\evidence`r`nadclaw_dir_sha_before=$script:adc0`r`nadclaw_dir_sha_after=" + (AdcHash) + "`r`n"
  L ('EXIT ' + $s); [IO.File]::WriteAllText($flag, $body, $ascii)
  if ((Test-Path $lock) -and ((Get-Content $lock -Raw) -match "pid=$PID")) { Remove-Item $lock -Force }
  exit $code }

if (-not (Test-Path $rd)) { New-Item -ItemType Directory $rd | Out-Null }
New-Item -ItemType Directory "$rd\evidence" -Force | Out-Null
if ($model -match 'priority|fast' -or $effort -match 'priority|fast') { [IO.File]::WriteAllText($flag, "FAIL $rt reject_priority`r`n", $ascii); exit 2 }
if (Test-Path $flag) { Move-Item $flag ("$rd\EXIT_adclaw_cli_check.prev_" + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.txt') }
if (Test-Path "$rd\CODEX_RESULT.txt") { Move-Item "$rd\CODEX_RESULT.txt" ("$rd\CODEX_RESULT.prev_" + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.txt') }
if (Test-Path $lock) {
  $lt = Get-Content $lock -Raw; $op = [regex]::Match($lt, 'pid=(\d+)').Groups[1].Value
  if ($op -and (Get-Process -Id ([int]$op) -ErrorAction SilentlyContinue)) { [IO.File]::WriteAllText("$rd\EXIT_adclaw_cli_check_locked.txt", "FAIL locked_by_pid_$op`r`n", $ascii); exit 9 }
  Move-Item $lock ("$rd\RUNNING.lock.stale_" + (Get-Date -Format 'HHmmss'))
}
[IO.File]::WriteAllText($rlog, '', $ascii); [IO.File]::WriteAllText($err, '', $ascii); if (-not (Test-Path $log)) { [IO.File]::WriteAllText($log, '', $ascii) }
$PID | Set-Content -Encoding ascii "$rd\codex_${rt}_wrapper.pid"
WLock 'pending'
$script:adc0 = AdcHash
L ('START ' + $started + ' wrapper_pid=' + $PID + ' model=' + $model + ' effort=' + $effort + ' tier=default adclaw_dir_sha=' + $script:adc0)
if (-not (Test-Path $exe)) { Fin 'FAIL' 'codex_exe_missing' 3 }
if (-not (Test-Path $prompt)) { Fin 'FAIL' 'prompt_missing' 3 }
$mc = 'C:\Users\Administrator\.codex\models_cache.json'
$mt = if (Test-Path $mc) { [IO.File]::ReadAllText($mc) } else { '' }
if ($mt -notmatch ('"slug"\s*:\s*"' + [regex]::Escape($model) + '"')) { Fin 'FAIL' ('MODEL_UNAVAILABLE ' + $model + ' (no downgrade)') 5 }
L ('PREFLIGHT model present prompt_sha=' + (Get-FileHash $prompt -Algorithm SHA256).Hash + ' runner_sha=' + (Get-FileHash $PSCommandPath -Algorithm SHA256).Hash)

$ran = $false; $hdrBad = ''; $code = -1; $nCap = 0; $nOther = 0; $round = 0
while (-not $ran) {
  $round++; $off = (Get-Item $err).Length; $out = "$rd\last_msg_$rt.txt"
  L ('ATTEMPT r' + $round + ' ' + (Get-Date -Format o))
  $cmdf = "$rd\_codex_attempt_$rt.cmd"
  $line = '@"' + $exe + '" exec -m ' + $model + ' -c model_reasoning_effort=' + $effort + ' -c sandbox_workspace_write.network_access=true -C "' + $rd + '" -s workspace-write --skip-git-repo-check -o "' + $out + '" - < "' + $prompt + '" 1>> "' + $log + '" 2>> "' + $err + '"'
  [IO.File]::WriteAllText($cmdf, $line + "`r`n" + '@exit /b %ERRORLEVEL%' + "`r`n", $ascii)
  $p = Start-Process -FilePath cmd.exe -ArgumentList @('/d','/c',$cmdf) -WorkingDirectory $rd -WindowStyle Hidden -PassThru
  $null = $p.Handle; $p.Id | Set-Content -Encoding ascii "$rd\codex_${rt}_cmd.pid"
  L ('CHILD cmd_pid=' + $p.Id); $st = Get-Date; $hdrSeen = $false; $lastHb = Get-Date
  while (-not $p.HasExited) {
    $null = $p.WaitForExit(15000)
    if (-not $hdrSeen) {
      $b = ReadShared $err
      if ($b.Length -gt $off) {
        $txt = [Text.Encoding]::UTF8.GetString($b, [int]$off, [int]($b.Length - $off))
        $mm = [regex]::Match($txt, '(?m)^model:\s*(\S+)'); $me = [regex]::Match($txt, '(?m)^reasoning effort:\s*(\S+)'); $si = [regex]::Match($txt, '(?m)^session id:\s*(\S+)')
        if ($mm.Success -and $me.Success) {
          $hdrSeen = $true
          $hl = 'HEADER r' + $round + ' model=' + $mm.Groups[1].Value + ' reasoning_effort=' + $me.Groups[1].Value + ' session=' + $si.Groups[1].Value + ' ' + (Get-Date -Format o)
          L $hl; if ($si.Success) { $si.Groups[1].Value | Set-Content -Encoding ascii $sesf; WLock $si.Groups[1].Value }
          if ($mm.Groups[1].Value -ne $model -or $me.Groups[1].Value -ne $effort) { $hdrBad = $hl; L ('HEADER_MISMATCH -> kill ' + $hl); KillTree $p.Id; break }
        }
      }
    }
    if (((Get-Date) - $lastHb).TotalMinutes -ge 10) { $sx = if (Test-Path $sesf) { (Get-Content $sesf -Raw).Trim() } else { 'pending' }; WLock $sx; $lastHb = Get-Date; L ('HEARTBEAT ' + (Get-Date -Format o)) }
    if (((Get-Date) - $st).TotalMinutes -gt $timeoutMin) { L 'TIMEOUT -> kill'; KillTree $p.Id; break }
  }
  $p.WaitForExit(); $code = $p.ExitCode
  if ($hdrBad) { Fin 'FAIL' ('MODEL_HEADER_MISMATCH ' + $hdrBad) 5 }
  Start-Sleep -Seconds 3
  $bytes = ReadShared $err; $new = ''; if ($bytes.Length -gt $off) { $new = [Text.Encoding]::UTF8.GetString($bytes, [int]$off, [int]($bytes.Length - $off)) }
  $runSec = [int]((Get-Date) - $st).TotalSeconds
  $errs = (($new -split "`r?`n") | Where-Object { $_ -cmatch '^ERROR' }) -join ' | '
  $capHit = ($code -ne 0) -and ($errs -match 'at capacity|rate limit|too many requests|\b429\b|overloaded|server is busy')
  $nomodel = ($code -ne 0) -and ($errs -match 'model_not_found|unknown model|unsupported model|does not exist')
  L ('ATTEMPT_END r' + $round + ' exit=' + $code + ' runSec=' + $runSec + ' cap=' + $capHit + ' nomodel=' + $nomodel + ' err=' + $errs)
  if ($code -eq 0 -or (Test-Path "$rd\CODEX_RESULT.txt")) { $ran = $true; break }
  if ($nomodel -and -not $capHit) { Fin 'FAIL' 'MODEL_UNAVAILABLE (no downgrade)' 5 }
  if ($capHit) { $nCap++; if ($nCap -ge $maxCap) { Fin 'FAIL' 'BLOCKED_capacity_36' 4 }; L ('WAIT 600s capacity #' + $nCap); Start-Sleep -Seconds $waitSec; continue }
  if ($runSec -lt 180) { $nOther++; if ($nOther -le $maxOther) { Start-Sleep -Seconds 60; continue } }
  $ran = $true
}
$cr = "$rd\CODEX_RESULT.txt"
$first = if (Test-Path $cr) { ([IO.File]::ReadAllLines($cr, [Text.Encoding]::UTF8) | Select-Object -First 1).Trim() } else { '' }
$adc1 = AdcHash; $warn = if ($adc1 -ne $script:adc0) { ' WARN_adclaw_dir_changed' } else { ' adclaw_dir_unchanged' }
$hasRes = Test-Path "$rd\RESULT_adclaw_cli_check.md"; $nEv = (Get-ChildItem "$rd\evidence" -File -ErrorAction SilentlyContinue | Measure-Object).Count
L ('GATE first=[' + $first + '] result_md=' + $hasRes + ' evidence_files=' + $nEv + $warn)
if (-not $hasRes) { Fin 'FAIL' ('result_md_missing codex_exit=' + $code + $warn) 2 }
if ($first -match '^PASS') { if ($nEv -ge 3) { Fin 'PASS' ('evidence=' + $nEv + $warn) 0 } else { Fin 'FAIL' ('too_few_evidence=' + $nEv + $warn) 2 } }
elseif ($first -match '^NOT_INSTALLED') { Fin 'NOT_INSTALLED' ('evidence=' + $nEv + $warn) 0 }
elseif ($first -match '^NOT_LOGGED_IN') { Fin 'NOT_LOGGED_IN' ('evidence=' + $nEv + $warn) 0 }
else { Fin 'FAIL' ('codex_result=[' + $first + '] codex_exit=' + $code + $warn) 2 }
