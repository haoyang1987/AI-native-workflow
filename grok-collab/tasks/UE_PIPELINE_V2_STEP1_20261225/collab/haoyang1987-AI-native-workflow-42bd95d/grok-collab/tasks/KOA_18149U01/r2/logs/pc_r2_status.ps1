$ErrorActionPreference='Continue'
$root='C:\Users\Administrator\koa_18149u01\r2'
Write-Host '=== procs ==='
Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'codex|blender|ffmpeg' } | ForEach-Object {
  $cl = $_.CommandLine
  if ($cl -and $cl.Length -gt 160) { $cl = $cl.Substring(0,160) }
  Write-Host ($_.Name + ' pid=' + $_.ProcessId + ' ppid=' + $_.ParentProcessId + ' ' + $cl)
}
Write-Host '=== latest files ==='
Get-ChildItem $root -Recurse -File -ErrorAction SilentlyContinue | Where-Object { $_.FullName -notmatch '\\frames\\' } | Sort-Object LastWriteTime -Descending | Select-Object -First 40 | ForEach-Object {
  Write-Host ($_.LastWriteTime.ToString('HH:mm:ss') + ' ' + $_.Length + ' ' + $_.FullName.Substring($root.Length))
}
Write-Host '=== frame dirs ==='
Get-ChildItem $root -Recurse -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -eq 'frames' } | ForEach-Object {
  $f = Get-ChildItem $_.FullName -Filter '*.png' | Sort-Object LastWriteTime -Descending
  if ($f) { Write-Host ($_.FullName.Substring($root.Length) + ' count=' + $f.Count + ' last=' + $f[0].LastWriteTime.ToString('HH:mm:ss')) }
}
Write-Host '=== exec log tail ==='
Get-Content (Join-Path $root 'logs\codex_r2_exec.log') -Tail 30 -ErrorAction SilentlyContinue
Write-Host ('NOW ' + (Get-Date).ToString('HH:mm:ss'))
