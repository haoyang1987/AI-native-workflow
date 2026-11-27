$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
function Get-FileSha([string]$p){ if(Test-Path -LiteralPath $p){ (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
Write-Output ("W_BLEND=" + (Get-FileSha "$W\work\K2_006A01_greybox_g1_flail.blend"))
Write-Output ("R10_BLEND=" + (Get-FileSha "$R10\work\K2_006A01_greybox_g1_flail.blend"))
Write-Output ("R10_EXIT=" + (Get-FileSha "$R10\EXIT_G1_FLAIL_r10.json"))
Write-Output ("R10_VAL=" + (Get-FileSha "$R10\EXIT_G1_FLAIL_r10.validation.json"))
Write-Output ("R10_ASK=" + (Get-FileSha "$R10\ASK_G1_FLAIL_r10.json"))
Write-Output ("BRIEF=" + (Get-FileSha "$W\BRIEF.md"))
Write-Output ("TASK=" + (Get-FileSha "$W\TASK.md"))
Write-Output ("AGENTS=" + (Get-FileSha "$W\_rules\AGENTS.md"))
Write-Output ("K2=" + (Get-FileSha "$W\_rules\K2.md"))
Write-Output ("SKILL=" + (Get-FileSha "$W\_rules\codex-dispatch.md"))
Write-Output ("GREY=" + (Get-FileSha "$W\_rules\blender-greybox-delivery.md"))
Write-Output ("G5=" + (Get-FileSha "$W\ref\run_live_playback.py"))
Write-Output ("DET=" + (Get-FileSha "$W\ref\collision_validator\r6_collision.py"))
Write-Output '=== KEY PROCS ==='
foreach($id in 55048,36840,41772,36204,50288){
  $p=Get-CimInstance Win32_Process -Filter ("ProcessId=" + $id) -ErrorAction SilentlyContinue
  if($p){ Write-Output ("ALIVE id=" + $p.ProcessId + " ppid=" + $p.ParentProcessId + " name=" + $p.Name); Write-Output ("CMD " + $p.CommandLine) } else { Write-Output ("DEAD " + $id) }
}
Write-Output '=== TREE FROM 55048 ==='
function Show-Tree([int]$root){
  Get-CimInstance Win32_Process | Where-Object { $_.ParentProcessId -eq $root } | ForEach-Object {
    Write-Output ("CHILD id=" + $_.ProcessId + " ppid=" + $_.ParentProcessId + " name=" + $_.Name)
    Write-Output ("CMD " + $_.CommandLine)
    Show-Tree $_.ProcessId
  }
}
Show-Tree 55048
Show-Tree 36840
Write-Output '=== CODEX EXEC LINES ==='
Get-CimInstance Win32_Process | Where-Object { $_.Name -eq 'codex.exe' -or ($_.CommandLine -and $_.CommandLine -match 'codex.exe exec') } | ForEach-Object {
  Write-Output ("CODX id=" + $_.ProcessId + " ppid=" + $_.ParentProcessId + " name=" + $_.Name)
  Write-Output ("CMD " + $_.CommandLine)
}
Write-Output '=== MCP ROOT ==='
Write-Output ("MCP_CMD=51568 mcp-for-blender=50916 python=51688/48972")
