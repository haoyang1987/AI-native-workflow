$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
Write-Output '=== SESSION_START ==='
if(Test-Path "$W\logs\SESSION_G1_FLAIL_r11_START.txt"){ Get-Content "$W\logs\SESSION_G1_FLAIL_r11_START.txt" -Raw }
Write-Output '=== HEADER ==='
Get-Content "$W\logs\HEADER_G1_FLAIL_r11.txt" -Raw
Write-Output '=== LOCK SHA ==='
$lock="$W\RUNNING.lock"
$h=(Get-FileHash $lock -Algorithm SHA256).Hash.ToLower()
$i=Get-Item $lock
Write-Output ("PC_LOCK size=" + $i.Length + " sha=" + $h)
Get-Content $lock -Raw
Write-Output '=== PRE.out tail ==='
if(Test-Path "$W\logs\PRE.out.log"){ Get-Content "$W\logs\PRE.out.log" }
Write-Output '=== SHAs ==='
function H($p){ if(Test-Path $p){ (Get-FileHash $p -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
Write-Output ("W_BLEND=" + (H "$W\work\K2_006A01_greybox_g1_flail.blend"))
Write-Output ("R10_BLEND=" + (H "$R10\work\K2_006A01_greybox_g1_flail.blend"))
Write-Output ("R10_EXIT=" + (H "$R10\EXIT_G1_FLAIL_r10.json"))
Write-Output ("R10_VAL=" + (H "$R10\EXIT_G1_FLAIL_r10.validation.json"))
Write-Output ("R10_ASK=" + (H "$R10\ASK_G1_FLAIL_r10.json"))
Write-Output ("BRIEF=" + (H "$W\BRIEF.md"))
Write-Output ("TASK=" + (H "$W\TASK.md"))
Write-Output ("AGENTS=" + (H "$W\_rules\AGENTS.md"))
Write-Output ("K2=" + (H "$W\_rules\K2.md"))
Write-Output ("SKILL=" + (H "$W\_rules\codex-dispatch.md"))
Write-Output ("GREY=" + (H "$W\_rules\blender-greybox-delivery.md"))
Write-Output ("G5=" + (H "$W\ref\run_live_playback.py"))
Write-Output ("DET=" + (H "$W\ref\collision_validator\r6_collision.py"))
Write-Output '=== PROCS 55048 36840 41772 leftovers ==='
foreach($id in 55048,36840,41772,36204,50288){
  $p=Get-CimInstance Win32_Process -Filter ("ProcessId=" + $id) -ErrorAction SilentlyContinue
  if($p){ Write-Output ("ALIVE id=" + $p.ProcessId + " ppid=" + $p.ParentProcessId + " name=" + $p.Name + " exe=" + $p.ExecutablePath); Write-Output ("CMD " + $p.CommandLine) } else { Write-Output ("DEAD " + $id) }
}
Write-Output '=== children of 55048 and 36840 ==='
Get-CimInstance Win32_Process | Where-Object { $_.ParentProcessId -in 55048,36840,41772 } | ForEach-Object {
  Write-Output ("CHILD id=" + $_.ProcessId + " ppid=" + $_.ParentProcessId + " name=" + $_.Name)
  Write-Output ("CMD " + $_.CommandLine)
}
Write-Output '=== codex / blender / mcp-ish ==='
Get-CimInstance Win32_Process | Where-Object {
  $_.Name -match 'codex|blender|mcp' -or ($_.CommandLine -and $_.CommandLine -match 'mcp_blender|blender-mcp|mcp-for-blender|G1_FLAIL_r11|run_codex_g1_flail_r11')
} | ForEach-Object {
  Write-Output ("PROC id=" + $_.ProcessId + " ppid=" + $_.ParentProcessId + " name=" + $_.Name)
  Write-Output ("CMD " + $_.CommandLine)
}
Write-Output '=== port 9876 owners ==='
Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue | ForEach-Object {
  Write-Output ("PORT state=" + $_.State + " addr=" + $_.LocalAddress + " pid=" + $_.OwningProcess)
}
# leftover confirm
Write-Output '=== DYN bak present, live absent ==='
Write-Output ("DYN_LIVE=" + (Test-Path "C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726\RUNNING.lock"))
$bak=Get-Item "C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726\RUNNING.lock.g1_flail_cache_dynamic_r1_collected.bak" -ErrorAction SilentlyContinue
if($bak){ Write-Output ("DYN_BAK sha=" + (Get-FileHash $bak.FullName -Algorithm SHA256).Hash.ToLower() + " size=" + $bak.Length) }
