$ErrorActionPreference = 'Continue'
$d = 'C:\Users\Administrator\Documents\Codex\W10_CLIP_20261221'
$task = 'W10_CLIP_20261221'
Set-Location $d
"start=$(Get-Date -Format o)" | Out-File -Encoding utf8 "$d\_exec_start.txt"
"runner_pid=$PID" | Out-File -Append -Encoding utf8 "$d\_exec_start.txt"
$exe = 'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin\687af9035ca1144a\codex.exe'
$argLine = 'exec -s danger-full-access -m gpt-6.3-astra -c model_reasoning_effort=ultra -c approval_policy="never" --skip-git-repo-check -C "' + $d + '" -o "' + "$d\_last.txt" + '" -'
$p = Start-Process -FilePath $exe -ArgumentList $argLine -WorkingDirectory $d -RedirectStandardInput "$d\_prompt.txt" -RedirectStandardOutput "$d\_exec.log" -RedirectStandardError "$d\_exec.err" -WindowStyle Hidden -PassThru
$null = $p.Handle
"codex_pid=$($p.Id)" | Out-File -Append -Encoding utf8 "$d\_exec_start.txt"
"args=$argLine" | Out-File -Append -Encoding utf8 "$d\_exec_start.txt"
$p.WaitForExit()
$code = $p.ExitCode
"exit=$code end=$(Get-Date -Format o)" | Out-File -Encoding utf8 "$d\_exec_exit.txt"
$result = 'FAIL'
$src = 'none'
$exitFile = "$d\out\EXIT_desc30.json"
if (Test-Path -LiteralPath $exitFile) {
  try {
    $j = Get-Content -LiteralPath $exitFile -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($j.result -in @('PASS','FAIL','PARTIAL','ASK')) { $result = $j.result; $src = 'out/EXIT_desc30.json result' } else { $src = 'EXIT json without valid result' }
  } catch { $src = 'EXIT json parse error' }
} elseif (Test-Path -LiteralPath "$d\out\ASK_desc30.json") {
  $result = 'ASK'; $src = 'out/ASK_desc30.json'; $exitFile = "$d\out\ASK_desc30.json"
} else { $src = 'no out/EXIT_desc30.json' }
if ($code -ne 0) { $result = 'FAIL' }
$n = python 'C:\Users\Administrator\.config\codex-dispatch\notify_exit.py' --task $task --result $result --path $exitFile --dispatcher 'Jarvis' 2>&1
"notify=$n result=$result source=$src exit=$code at $(Get-Date -Format o)" | Out-File -Encoding utf8 "$d\_notify.txt"
