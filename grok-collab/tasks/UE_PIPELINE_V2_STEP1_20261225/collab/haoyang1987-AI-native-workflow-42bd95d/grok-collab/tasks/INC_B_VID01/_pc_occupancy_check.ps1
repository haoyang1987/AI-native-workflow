$ErrorActionPreference = 'SilentlyContinue'
Write-Output '=== dirs ==='
Get-ChildItem 'C:\Users\Administrator' -Directory | Where-Object { $_.Name -match 'k2|K2|inc_b|002|knock|v3_7|v37' } | ForEach-Object { $_.FullName }
Write-Output '=== playable_k2 dirs ==='
if (Test-Path 'C:\Users\Administrator\playable_k2') {
  Get-ChildItem 'C:\Users\Administrator\playable_k2' -Directory | Where-Object { $_.Name -match 'k2|inc_b|002|knock|v3_7|v37' } | ForEach-Object { $_.FullName }
}
Write-Output '=== pid files ==='
Get-ChildItem 'C:\Users\Administrator' -Recurse -Include '*wrapper.pid','*cmd.pid','RUNNING.lock' -ErrorAction SilentlyContinue |
  Where-Object { $_.FullName -match 'inc_b|k2|K2|knock|v3_7|codex' } |
  Select-Object -First 40 |
  ForEach-Object { Write-Output ($_.FullName + ' mtime=' + $_.LastWriteTime.ToString('o') + ' content=' + ((Get-Content $_.FullName -Raw) -replace "`r|`n",' ').Trim()) }
Write-Output '=== live processes ==='
Get-CimInstance Win32_Process |
  Where-Object { $_.CommandLine -and ($_.CommandLine -match 'codex|inc_b|k2_|runner|wrapper|knockback|v3_7|v3\.7|playable_k2') } |
  ForEach-Object {
    $cmd = $_.CommandLine
    if ($cmd.Length -gt 240) { $cmd = $cmd.Substring(0,240) }
    Write-Output ('PID=' + $_.ProcessId + ' NAME=' + $_.Name + ' CMD=' + $cmd)
  }
Write-Output '=== specific path exists ==='
@(
  'C:\Users\Administrator\inc_b_v0_2_3',
  'C:\Users\Administrator\inc_b_v0_2_4',
  'C:\Users\Administrator\playable_k2\inc_b_v0_2_3',
  'C:\Users\Administrator\playable_k2\inc_b_v0_2_4',
  'C:\Users\Administrator\playable_k2\k2_phaser_v3_7',
  'C:\Users\Administrator\k2_v3_7',
  'C:\Users\Administrator\k2_002_v3_7'
) | ForEach-Object { if (Test-Path $_) { 'EXISTS ' + $_ } else { 'MISS ' + $_ } }
Write-Output 'DONE'
