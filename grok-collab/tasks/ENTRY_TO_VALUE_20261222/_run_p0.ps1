$ErrorActionPreference = 'Continue'
$d = 'D:\orca\playable-studio\entry_to_value_p0_20261222'
$task = 'ENTRY_TO_VALUE_P0_20261222'
Set-Location $d
"start=$(Get-Date -Format o)" | Out-File -Encoding utf8 "$d\_exec_start.txt"
"runner_pid=$PID" | Out-File -Append -Encoding utf8 "$d\_exec_start.txt"
$exe = 'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin\687af9035ca1144a\codex.exe'
$argLine = 'exec -s danger-full-access -m gpt-6.3-astra -c model_reasoning_effort=ultra -c approval_policy="never" --skip-git-repo-check -C "' + $d + '" -o "' + "$d\_last.txt" + '" -'
$p = Start-Process -FilePath $exe -ArgumentList $argLine -WorkingDirectory $d -RedirectStandardInput "$d\_prompt_p0.txt" -RedirectStandardOutput "$d\_exec.log" -RedirectStandardError "$d\_exec.err" -WindowStyle Hidden -PassThru
$null = $p.Handle
"codex_pid=$($p.Id)" | Out-File -Append -Encoding utf8 "$d\_exec_start.txt"
"args=$argLine" | Out-File -Append -Encoding utf8 "$d\_exec_start.txt"
$p.WaitForExit()
$code = $p.ExitCode
"exit=$code end=$(Get-Date -Format o)" | Out-File -Encoding utf8 "$d\_exec_exit.txt"
$result = 'FAIL'
$src = 'none'
$exitFile = "$d\EXIT.txt"
if (Test-Path -LiteralPath $exitFile) {
  $existing = Get-Content -LiteralPath $exitFile -Raw -Encoding UTF8
  $m = [regex]::Match($existing, '(?m)^\s*result\s*=\s*(PASS|FAIL|PARTIAL|ASK)\s*$')
  if ($m.Success) { $result = $m.Groups[1].Value; $src = 'EXIT.txt result line' } else { $result = 'FAIL'; $src = 'EXIT.txt without result line' }
} else { $src = 'no EXIT.txt' }
if ($code -ne 0) { $result = 'FAIL' }
$n = python 'C:\Users\Administrator\.config\codex-dispatch\notify_exit.py' --task $task --result $result --path $exitFile --dispatcher 'Jarvis' 2>&1
"notify=$n result=$result source=$src exit=$code at $(Get-Date -Format o)" | Out-File -Encoding utf8 "$d\_notify.txt"
