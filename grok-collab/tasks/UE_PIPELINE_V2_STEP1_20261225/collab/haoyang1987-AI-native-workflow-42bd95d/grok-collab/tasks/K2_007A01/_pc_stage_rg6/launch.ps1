$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg6'
$root=Split-Path $W
if(Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue){throw '9876 busy; will not kill owner'}
if(Get-Process -Name blender -ErrorAction SilentlyContinue){throw 'blender running; will not kill owner'}
$locks=@(Get-ChildItem $root -Directory -Filter 'K2_007A01*'|ForEach-Object {Get-ChildItem $_.FullName -File -Filter RUNNING.lock -Recurse -ErrorAction SilentlyContinue})
if($locks.Count){throw ('007 lock exists: '+($locks.FullName -join ','))}

# Live 007 workdir processes only. Do not treat this launch command, Temp helper scripts,
# or desktop leftover Codex (app-server/exec-server/sandbox-service/ChatGPT.exe) as a live task.
# Never kill owners.
$live=@(Get-CimInstance Win32_Process|Where-Object {
  $_.ProcessId -ne $PID -and $_.ParentProcessId -ne $PID -and $_.CommandLine -and
  $_.CommandLine -match 'k2_replica\\K2_007A01' -and
  $_.CommandLine -notmatch 'AppData\\Local\\Temp\\k2_007_rg6_' -and
  $_.CommandLine -notmatch [regex]::Escape((Join-Path $W 'launch.ps1'))
})
if($live.Count){throw ('007 active process exists: '+((($live|ForEach-Object{$_.ProcessId}) -join ',')) + '; will not kill')}

# Unrelated Codex *task* sessions (exec without app-server/exec-server) block start.
$taskCodex=@(Get-CimInstance Win32_Process|Where-Object {
  $_.Name -eq 'codex.exe' -and $_.CommandLine -and
  ($_.CommandLine -match ' codex\.exe"? exec ' -or $_.CommandLine -match 'resources\\codex\.exe" exec' -or $_.CommandLine -match 'resources\\codex\.exe exec') -and
  $_.CommandLine -notmatch 'exec-server' -and
  $_.CommandLine -notmatch 'app-server'
})
if($taskCodex.Count){throw ('unrelated Codex exec task alive: '+((($taskCodex|ForEach-Object{$_.ProcessId}) -join ',')) + '; will not kill')}

$blend=Join-Path $W 'work\K2_007A01_rerender_rg6.blend'
if(-not (Test-Path -LiteralPath $blend)){throw "missing blend copy $blend"}
$bsha=(Get-FileHash -LiteralPath $blend -Algorithm SHA256).Hash.ToLower()
if($bsha -ne 'a608ae64e2d1911f31e26c4a669ea439a16cc44a73ec3740a071033fe38073da'){throw "RG6 blend copy SHA $bsha"}

$manifest=[IO.File]::ReadAllText("$W\DISPATCH_SHA.json")|ConvertFrom-Json
foreach($f in $manifest.PSObject.Properties){$got=(Get-FileHash (Join-Path $W $f.Name)).Hash.ToLower();if($got -ne $f.Value){throw "dispatch SHA mismatch $($f.Name)"}}
$inputs=[IO.File]::ReadAllText("$W\INPUT_LOCKS_RG6.json")|ConvertFrom-Json
foreach($f in $inputs.PSObject.Properties){
  if($f.Name -eq 'note'){continue}
  $item=$f.Value
  if(-not $item -or ($item -is [string])){continue}
  $p=$null
  if($item.pc_path -and ($item.pc_path -like 'C:\*')){$p=$item.pc_path}
  elseif($item.path -and ($item.path -like 'C:\*')){$p=$item.path}
  if(-not $p){continue}
  $got=(Get-FileHash -LiteralPath $p).Hash.ToLower(); if($got -ne $item.sha256){throw "input SHA mismatch $($f.Name)"}
}
New-Item -ItemType Directory -Force (Join-Path $W 'logs') | Out-Null
$a=@('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"$W\_runner\run_codex_rg6.ps1",'-Phase','RG6','-Prompt',"$W\logs\prompt_RG6.txt",'-Model','gpt-6.2-astra','-Effort','ultra','-Speed','default','-Root',$W,'-Hop','1','-MaxTries','6','-RetryWaitSec','600','-HeartbeatSec','60','-McpCommand',"$W\_mcp\mcp_blender.cmd",'-Validator',"$W\_runner\gate_exit.ps1")
$p=Start-Process -FilePath powershell.exe -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput "$W\logs\runner_stdout.log" -RedirectStandardError "$W\logs\runner_stderr.log"
[IO.File]::WriteAllText("$W\logs\runner_launch.txt",("launch={0} pid={1} model=gpt-6.2-astra effort=ultra speed=default new_session=true maxtries=6 hop=1" -f (Get-Date -Format o),$p.Id))
Write-Output "RUNNER_PID=$($p.Id)"
