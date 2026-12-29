$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6'
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output '=== HEADER ==='
Get-Content "$W\logs\HEADER_G1_FLAIL_r6.txt" -Raw
Write-Output '=== LOCK ==='
Get-Content "$W\RUNNING.lock" -Raw
Write-Output '=== launch ==='
Get-Content "$W\logs\runner_launch.txt" -Raw
Write-Output '=== SESSION_START ==='
if (Test-Path "$W\logs\SESSION_G1_FLAIL_r6_START.txt") { Get-Content "$W\logs\SESSION_G1_FLAIL_r6_START.txt" -Raw }
Write-Output '=== host_ready ==='
if (Test-Path "$W\_mcp\state\host_ready.json") { Get-Content "$W\_mcp\state\host_ready.json" -Raw }
Write-Output '=== blender_version ==='
if (Test-Path "$W\qa\blender_version.json") { Get-Content "$W\qa\blender_version.json" -Raw }
Write-Output '=== PRE.out ==='
if (Test-Path "$W\logs\PRE.out.log") { Get-Content "$W\logs\PRE.out.log" -Raw }
Write-Output '=== runner_input_sha ==='
if (Test-Path "$W\qa\runner_input_sha.json") { Get-Content "$W\qa\runner_input_sha.json" -Raw }
Write-Output '=== work blend sha ==='
Write-Output ('WORK_BLEND=' + (Get-Sha256 "$W\work\K2_006A01_greybox_g1_flail.blend"))
Write-Output ('R2_BLEND=' + (Get-Sha256 "C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\work\K2_006A01_greybox_g1_flail.blend"))
Write-Output ('MOTHER_A=' + (Get-Sha256 "C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend"))
Write-Output ('MOTHER_M=' + (Get-Sha256 "C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_modules_v3e_r9.blend"))
Write-Output ('AGENTS=' + (Get-Sha256 "$W\_rules\AGENTS.md"))
Write-Output ('K2=' + (Get-Sha256 "$W\_rules\K2.md"))
Write-Output ('BRIEF=' + (Get-Sha256 "$W\BRIEF.md"))
Write-Output ('G5SCRIPT=' + (Get-Sha256 "$W\ref\run_live_playback.py"))
Write-Output '=== C18 ==='
Write-Output ('C18=' + (Test-Path "$W\work\assets\C18"))
Write-Output '=== process tree ==='
$runner=49588
$lockCodex=46016
$hostPid=46996
foreach ($procId in @($runner,$lockCodex,$hostPid)) {
  $p=Get-CimInstance Win32_Process -Filter ("ProcessId=" + $procId) -ErrorAction SilentlyContinue
  if ($p) { Write-Output ("ALIVE name={0} pid={1} parent={2} exe={3} line={4}" -f $p.Name,$p.ProcessId,$p.ParentProcessId,$p.ExecutablePath,$p.CommandLine) } else { Write-Output ("DEAD " + $procId) }
}
# children of runner and lockCodex
$all=Get-CimInstance Win32_Process
function Show-Kids($parent) {
  $all | Where-Object { $_.ParentProcessId -eq $parent } | ForEach-Object {
    Write-Output ("CHILD_OF_{0} name={1} pid={2} exe={3} line={4}" -f $parent,$_.Name,$_.ProcessId,$_.ExecutablePath,$_.CommandLine)
  }
}
Show-Kids $runner
Show-Kids $lockCodex
Show-Kids 46996
# look for real codex.exe exec and mcp-for-blender related to this W
$all | Where-Object {
  ($_.Name -match '^(codex|blender|cmd|powershell|mcp-for-blender)') -or
  ($_.CommandLine -and $_.CommandLine -match 'G1_FLAIL_r6|greybox_g1_flail_r6|mcp-for-blender')
} | ForEach-Object {
  Write-Output ("REL name={0} pid={1} parent={2} exe={3} line={4}" -f $_.Name,$_.ProcessId,$_.ParentProcessId,$_.ExecutablePath,$_.CommandLine)
}
Write-Output '=== leftover foreign ==='
foreach ($procId in @(20640,36816)) {
  $p=Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($p) { Write-Output ("FOREIGN_ALIVE " + $procId) } else { Write-Output ("FOREIGN_ABSENT " + $procId) }
}
Write-Output '=== stdout more ==='
if (Test-Path "$W\logs\runner_stdout.log") { Get-Content "$W\logs\runner_stdout.log" }
Write-Output '=== port ==='
$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { $busy | ForEach-Object { Write-Output ('PORT9876 state={0} addr={1} pid={2}' -f $_.State,$_.LocalAddress,$_.OwningProcess) } }
Write-Output 'INSPECT_HEADER_DONE'
