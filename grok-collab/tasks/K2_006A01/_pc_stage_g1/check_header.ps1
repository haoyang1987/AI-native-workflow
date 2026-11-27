$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
Write-Output '=== HEADER ==='
Get-Content "$W\logs\HEADER_G1.txt" -Raw
Write-Output '=== SESSION ==='
Get-Content "$W\logs\SESSION_G1_START.txt" -Raw
Write-Output '=== PRE.out ==='
Get-Content "$W\logs\PRE.out.log" -Raw
Write-Output '=== mcp dir json ==='
Get-ChildItem "$W\_mcp" | ForEach-Object { $_.Name + ' ' + $_.Length + ' ' + $_.LastWriteTime.ToString('s') }
Write-Output '=== exec log ==='
Get-Content "$W\logs\codex_G1_exec.log" -Raw
Write-Output '=== try log tail ==='
Get-Content "$W\logs\codex_G1_try.log" -Tail 40
Write-Output '=== pid 20836 ==='
$p = Get-Process -Id 20836 -ErrorAction SilentlyContinue
if ($p) { 'HOST_ALIVE name=' + $p.ProcessName + ' start=' + $p.StartTime.ToString('s') } else { 'HOST PID 20836 NOT FOUND' }
