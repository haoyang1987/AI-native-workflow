$ErrorActionPreference = 'Continue'
$d = 'D:\orca\playable-studio\ue_koa_19136_truck_sizes_v4_C_20261225'
$task = 'UE_KOA_19136_TRUCK_V4_C_3SIZES_20261225'
$notifyTask = 'UE_KOA_19136_TRUCK_V4_C_3SIZES_20261225'
$ueLock = 'D:\K2_AssetLib\_queue\ue.lock'
Set-Location $d
"start=$(Get-Date -Format o)" | Out-File -Encoding utf8 "$d\_exec_start.txt"
"runner_pid=$PID" | Out-File -Append -Encoding utf8 "$d\_exec_start.txt"
$exe = 'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin\687af9035ca1144a\codex.exe'
$argLine = 'exec -s danger-full-access -m gpt-6.3-astra -c model_reasoning_effort=ultra -c approval_policy="never" --skip-git-repo-check -C "' + $d + '" -o "' + "$d\_last.txt" + '" -'
$p = Start-Process -FilePath $exe -ArgumentList $argLine -WorkingDirectory $d -RedirectStandardInput "$d\_prompt.txt" -RedirectStandardError "$d\_exec.err" -RedirectStandardOutput "$d\_exec.log" -WindowStyle Hidden -PassThru
$null = $p.Handle
"codex_pid=$($p.Id)" | Out-File -Append -Encoding utf8 "$d\_exec_start.txt"
"args=$argLine" | Out-File -Append -Encoding utf8 "$d\_exec_start.txt"
$startedIso = (Get-Date).ToString('o')
$lock = [ordered]@{ task=$task; name='ue_koa_19136_truck_sizes_v4_C_20261225'; stage='v4_C_3sizes'; session='codex_exec'; machine='company_pc BJQJPC-0853'; runner_pid=$PID; codex_pid=$p.Id; started=$startedIso; heartbeat=(Get-Date -Format o); state='running'; hop=1; model='gpt-6.3-astra'; effort='ultra'; speed='default' }
($lock | ConvertTo-Json) | Out-File -Encoding utf8 "$d\RUNNING.lock"
while (-not $p.HasExited) {
  Start-Sleep -Seconds 60
  if (-not $p.HasExited -and (Test-Path -LiteralPath "$d\RUNNING.lock")) {
    try {
      $lk = Get-Content -LiteralPath "$d\RUNNING.lock" -Raw -Encoding UTF8 | ConvertFrom-Json
      if ($lk.task -eq $task -and [int]$lk.codex_pid -eq $p.Id -and $lk.state -eq 'running') {
        $lk.heartbeat = (Get-Date -Format o)
        ($lk | ConvertTo-Json) | Out-File -Encoding utf8 "$d\RUNNING.lock"
      }
    } catch { }
  }
}
$code = $p.ExitCode
"exit=$code end=$(Get-Date -Format o)" | Out-File -Encoding utf8 "$d\_exec_exit.txt"
# Fallback: release ue.lock only if it belongs to this task (19136-v4-C-3sizes) and no Unreal process is still running.
$rel = 'ue.lock absent'
if (Test-Path -LiteralPath $ueLock) {
  $c = Get-Content -LiteralPath $ueLock -Raw -Encoding UTF8
  $ueAlive = @(Get-Process | Where-Object { $_.ProcessName -like 'Unreal*' }).Count
  if ($c -match '19136-v4-C-3sizes') {
    if ($ueAlive -eq 0) { Remove-Item -LiteralPath $ueLock -Force; $rel = 'released own 19136-v4-C-3sizes ue.lock' } else { $rel = 'own 19136-v4-C-3sizes ue.lock kept: Unreal still running' }
  } else { $rel = "ue.lock held by other task, untouched: $c" }
}
"ue_lock_release=$rel at $(Get-Date -Format o)" | Out-File -Encoding utf8 "$d\_ue_lock_release.txt"
$result = 'FAIL'
$src = 'none'
$exitFile = "$d\review\EXIT.txt"
if (-not (Test-Path -LiteralPath $exitFile) -and (Test-Path -LiteralPath "$d\EXIT.txt")) { $exitFile = "$d\EXIT.txt" }
if (Test-Path -LiteralPath $exitFile) {
  $existing = Get-Content -LiteralPath $exitFile -Raw -Encoding UTF8
  $m = [regex]::Match($existing, '(?m)^\s*result\s*=\s*(PASS|FAIL|PARTIAL|ASK)\s*$')
  if ($m.Success) { $result = $m.Groups[1].Value; $src = "$exitFile result line" } else { $result = 'FAIL'; $src = 'EXIT.txt without result line' }
  if ((Get-Item -LiteralPath $exitFile).LastWriteTime -lt [datetime]$startedIso) { $result = 'FAIL'; $src = 'EXIT.txt stale' }
} else {
  $src = 'no EXIT.txt'
}
if ($code -ne 0) { $result = 'FAIL' }
$n = python 'C:\Users\Administrator\.config\codex-dispatch\notify_exit.py' --task $notifyTask --result $result --path $exitFile --dispatcher 'Jarvis' 2>&1
"notify=$n result=$result source=$src exit=$code at $(Get-Date -Format o)" | Out-File -Encoding utf8 "$d\_notify.txt"
if (Test-Path -LiteralPath "$d\RUNNING.lock") {
  $lk = Get-Content -LiteralPath "$d\RUNNING.lock" -Raw -Encoding UTF8 | ConvertFrom-Json
  if ($lk.task -eq $task -and [int]$lk.codex_pid -eq $p.Id) {
    $lk.state = 'finished'; $lk.heartbeat = (Get-Date -Format o)
    ($lk | ConvertTo-Json) | Out-File -Encoding utf8 "$d\RUNNING.lock"
  }
}
