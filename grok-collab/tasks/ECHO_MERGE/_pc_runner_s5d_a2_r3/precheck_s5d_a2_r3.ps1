# S5d A2 r3 precheck (ASCII). Read-only: locks, procs, MCP, tree, key SHAs. Do not kill anything.
$ErrorActionPreference = 'Continue'
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
Write-Output '=== LOCKS ==='
Get-ChildItem -Path 'C:\Users\Administrator' -Filter 'RUNNING_S5d.lock*' -Recurse -ErrorAction SilentlyContinue | ForEach-Object {
  Write-Output ($_.FullName + ' ' + $_.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss') + ' ' + $_.Length)
}
$paths = @(
  'C:\Users\Administrator\echo_s5d_a2_r2\RUNNING_S5d.lock',
  'C:\Users\Administrator\echo_s5d_a1\RUNNING_S5d.lock',
  'C:\Users\Administrator\echo_s5d_a2\RUNNING_S5d.lock'
)
foreach ($p in $paths) {
  if (Test-Path $p) { Write-Output ('EXISTS ' + $p); Write-Output (Get-Content $p -Raw) } else { Write-Output ('MISSING ' + $p) }
}
Write-Output '=== A1 BAK LOCK ==='
Get-ChildItem 'C:\Users\Administrator\echo_s5d_a1\RUNNING_S5d.lock*' -ErrorAction SilentlyContinue | ForEach-Object {
  Write-Output ($_.FullName + ' ' + $_.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss'))
}
Write-Output '=== S5D-RELATED PROCS ==='
Get-CimInstance Win32_Process | Where-Object {
  $_.Name -match 'codex|powershell|cmd|python|blender' -and
  $_.CommandLine -and
  $_.CommandLine -match 'echo_s5d|S5d|run_s5d|prompt_S5d|RUNNING_S5d|gate_s5d|_runner_exec\\echo_S5d'
} | ForEach-Object {
  Write-Output ('PID=' + $_.ProcessId + ' PPID=' + $_.ParentProcessId + ' NAME=' + $_.Name + ' CMD=' + $_.CommandLine)
}
Write-Output '=== ALL CODEX ==='
Get-CimInstance Win32_Process -Filter "Name='codex.exe'" | ForEach-Object {
  Write-Output ('PID=' + $_.ProcessId + ' PPID=' + $_.ParentProcessId + ' CMD=' + $_.CommandLine)
}
Write-Output '=== MCP 9876 ==='
try {
  Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue | ForEach-Object {
    Write-Output ('9876 state=' + $_.State + ' pid=' + $_.OwningProcess + ' local=' + $_.LocalAddress)
  }
} catch { Write-Output ('mcp_check_err ' + $_.Exception.Message) }
Write-Output '=== TREE EXISTS ==='
@(
  'C:\Users\Administrator\echo_s5d_a2_r2',
  'C:\Users\Administrator\echo_s5d_a2_r2\runner',
  'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d',
  'C:\Users\Administrator\echo_s5d_a2_r2\box_sync_echo_S5d_A2_r2.zip',
  'C:\Users\Administrator\_runner_exec\echo_S5d_A2_r2',
  'C:\Users\Administrator\_runner_exec\echo_S5d_A2_r3'
) | ForEach-Object { Write-Output ($_ + ' exists=' + (Test-Path $_)) }
Write-Output '=== KEY SHA ==='
$shaItems = @(
  'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\EXIT_S5d_A2.json',
  'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\STATUS_ECHO_MERGE_S5d_A2.md',
  'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\EXIT_S5d_A1.json',
  'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\STATUS_ECHO_MERGE_S5d_A1.md',
  'C:\Users\Administrator\echo_s5d_a2_r2\runner\EXIT_runner_echo_S5d_A2_r2.flag',
  'C:\Users\Administrator\echo_s5d_a2_r2\runner\logs\gate_full_echo_S5d_A2_r2.log',
  'C:\Users\Administrator\echo_s5d_a2_r2\box_sync_echo_S5d_A2_r2.zip',
  'C:\Users\Administrator\echo_s5d_a1\box_sync_echo_S5d_A1.zip',
  'C:\Users\Administrator\echo_s5d_a1\out_S5d\EXIT_S5d_A1.json',
  'C:\Users\Administrator\echo_s5d_a1\out_S5d\STATUS_ECHO_MERGE_S5d_A1.md',
  'C:\Users\Administrator\echo_s5d_a2\box_sync_echo_S5d_A2.zip',
  'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\shots\s5d_spell.png',
  'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\shots\s5d_dictation.png',
  'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\src\s5d_spell.html',
  'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\src\s5d_dictation.html',
  'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\shots\s5d_topics_desktop.png',
  'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\shots\s5d_topics_phone.png',
  'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\shots\s5d_topic_list.png',
  'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\shots\s5d_wordcard_comic.png'
)
foreach ($p in $shaItems) { Write-Output ((ShaOf $p) + '  ' + $p) }
Write-Output '=== RUNNER DIR ==='
Get-ChildItem 'C:\Users\Administrator\echo_s5d_a2_r2\runner' -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ($_.Name + ' ' + $_.Length) }
Write-Output '=== OUT_S5d TOP ==='
Get-ChildItem 'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d' -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ($_.Name + ' ' + $_.Length + ' ' + $_.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss')) }
Write-Output '=== LOGS ==='
Get-ChildItem 'C:\Users\Administrator\echo_s5d_a2_r2\runner\logs' -ErrorAction SilentlyContinue | ForEach-Object { Write-Output ($_.Name + ' ' + $_.Length + ' ' + $_.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss')) }
Write-Output 'PRECHECK_DONE'
