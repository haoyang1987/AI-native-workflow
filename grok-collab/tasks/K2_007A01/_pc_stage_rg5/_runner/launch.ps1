$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5'
$root=Split-Path $W
if(Get-NetTCPConnection -LocalPort 9876 -State Listen -ErrorAction SilentlyContinue){throw '9876 busy; will not kill owner'}
if(Get-Process -Name blender -ErrorAction SilentlyContinue){throw 'blender running; will not kill owner'}
$locks=@(Get-ChildItem $root -Directory -Filter 'K2_007A01*'|ForEach-Object {Get-ChildItem $_.FullName -File -Filter RUNNING.lock -Recurse -ErrorAction SilentlyContinue})
if($locks.Count){throw ('007 lock exists: '+($locks.FullName -join ','))}
# Match real 006/007 workdir processes only. Do not treat Temp helper scripts
# (e.g. k2_007_rg5_go.ps1) as live instances, and do not treat this new W's
# own launch command line as a leftover. Never kill owners.
$live=@(Get-CimInstance Win32_Process|Where-Object {
  $_.ProcessId -ne $PID -and $_.ParentProcessId -ne $PID -and $_.CommandLine -and
  $_.CommandLine -match 'k2_replica\\K2_006|K2_006A01|k2_replica\\K2_007|K2_007A01' -and
  $_.CommandLine -notmatch 'AppData\\Local\\Temp\\k2_007_rg5_' -and
  $_.CommandLine -notmatch [regex]::Escape((Join-Path $W 'launch.ps1'))
})
if($live.Count){throw ('006/007 active process exists: '+((($live|ForEach-Object{$_.ProcessId}) -join ',')) + '; will not kill')}
$manifest=[IO.File]::ReadAllText("$W\DISPATCH_SHA.json")|ConvertFrom-Json
foreach($f in $manifest.PSObject.Properties){$got=(Get-FileHash (Join-Path $W $f.Name)).Hash.ToLower();if($got -ne $f.Value){throw "dispatch SHA mismatch $($f.Name)"}}
$inputs=[IO.File]::ReadAllText("$W\INPUT_LOCKS_RG5.json")|ConvertFrom-Json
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
$a=@('-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File',"$W\_runner\run_codex_rg5.ps1",'-Phase','RG5','-Prompt',"$W\logs\prompt_RG5.txt",'-Model','gpt-6.2-astra','-Effort','ultra','-Speed','default','-Root',$W,'-Hop','1','-MaxTries','6','-RetryWaitSec','600','-HeartbeatSec','60','-McpCommand',"$W\_mcp\mcp_blender.cmd",'-Validator',"$W\_runner\gate_exit.ps1")
$p=Start-Process -FilePath powershell.exe -ArgumentList $a -WorkingDirectory $W -WindowStyle Hidden -PassThru -RedirectStandardOutput "$W\logs\runner_stdout.log" -RedirectStandardError "$W\logs\runner_stderr.log"
[IO.File]::WriteAllText("$W\logs\runner_launch.txt",("launch={0} pid={1} model=gpt-6.2-astra effort=ultra speed=default new_session=true maxtries=6" -f (Get-Date -Format o),$p.Id))
Write-Output "RUNNER_PID=$($p.Id)"
