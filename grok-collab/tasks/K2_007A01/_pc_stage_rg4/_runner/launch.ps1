$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg4'
$root=Split-Path $W
$locks=@(Get-ChildItem $root -Directory -Filter 'K2_007A01*'|ForEach-Object {Get-ChildItem $_.FullName -File -Filter RUNNING.lock -Recurse})
if($locks.Count){throw ('007 lock exists: '+($locks.FullName -join ','))}
$live=@(Get-CimInstance Win32_Process|Where-Object {$_.ProcessId -ne $PID -and $_.Name -match '^(python|pythonw|powershell|pwsh|codex|blender)(\.exe)?$' -and $_.CommandLine -match 'K2_007A01'})
if($live.Count){throw ('007 active process exists: '+($live.ProcessId -join ','))}
if(Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue){throw '9876 busy; will not kill owner'}
$manifest=[IO.File]::ReadAllText("$W\DISPATCH_SHA.json")|ConvertFrom-Json
foreach($f in $manifest.PSObject.Properties){$got=(Get-FileHash (Join-Path $W $f.Name)).Hash.ToLower();if($got -ne $f.Value){throw "dispatch SHA mismatch $($f.Name)"}}
$inputs=[IO.File]::ReadAllText("$W\INPUT_LOCKS_RG4.json")|ConvertFrom-Json
foreach($f in $inputs.PSObject.Properties){$got=(Get-FileHash $f.Value.path).Hash.ToLower();if($got -ne $f.Value.sha256){throw "input SHA mismatch $($f.Name)"}}
$a=@('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"$W\_runner\run_codex_rg4.ps1",'-Phase','RG4','-Prompt',"$W\logs\prompt_RG4.txt",'-Model','gpt-6.2-astra','-Effort','ultra','-Speed','default','-Root',$W,'-Hop','1','-MaxTries','1','-HeartbeatSec','60','-McpCommand',"$W\_mcp\mcp_blender.cmd",'-Validator',"$W\_runner\gate_exit.ps1")
$p=Start-Process -FilePath powershell.exe -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput "$W\logs\runner_stdout.log" -RedirectStandardError "$W\logs\runner_stderr.log"
[IO.File]::WriteAllText("$W\logs\runner_launch.txt",("launch={0} pid={1} model=gpt-6.2-astra effort=ultra speed=default new_session=true" -f (Get-Date -Format o),$p.Id))
Write-Output "RUNNER_PID=$($p.Id)"
