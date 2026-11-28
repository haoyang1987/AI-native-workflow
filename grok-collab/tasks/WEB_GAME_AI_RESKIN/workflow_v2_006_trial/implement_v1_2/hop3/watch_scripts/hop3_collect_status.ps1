$ErrorActionPreference = 'Continue'
$wd = 'C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_2'
Write-Output ('NOW=' + (Get-Date -Format 'yyyy-MM-ddTHH:mm:ssK'))
Write-Output '======= PROCESSES ======='
foreach ($procId in @(59368,58580,9136,13572)) {
  $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
  if ($proc) {
    Write-Output ('ALIVE pid=' + $proc.Id + ' name=' + $proc.ProcessName + ' start=' + $proc.StartTime.ToString('yyyy-MM-ddTHH:mm:ss') + ' cpu=' + [math]::Round($proc.CPU,1) + ' wsMB=' + [math]::Round($proc.WorkingSet64/1MB,1))
  } else {
    Write-Output ('GONE pid=' + $procId)
  }
}
Write-Output '======= RELATED PROCESSES ======='
Get-CimInstance Win32_Process | Where-Object {
  $_.CommandLine -and (
    $_.CommandLine -match '006_workflow_v2_impl_v1_2' -or
    $_.CommandLine -match '01a221c5-9595-71e1-b190-5009f74b976e' -or
    $_.CommandLine -match 'run_implement_hop3'
  )
} | ForEach-Object {
  Write-Output ('pid=' + $_.ProcessId + ' ppid=' + $_.ParentProcessId + ' name=' + $_.Name + ' cmd=' + $_.CommandLine)
}
Write-Output '======= EXIT AND KEY FILES ======='
$names = @(
  'EXIT_IMPLEMENT.json',
  'EXIT_IMPLEMENT.json.hop2_fail_',
  'EXIT_IMPLEMENT.json.prev_',
  'EXIT_IMPLEMENT.json.session_written',
  'EXIT_IMPLEMENT.json.session_written_20261128_183142',
  'POLICY_BLOCK_IMPLEMENT.json',
  'POLICY_BLOCK_IMPLEMENT.json.hop2_',
  'STATUS_IMPLEMENT.md',
  'NOTIFICATION_PENDING_IMPLEMENT.json',
  'RUNNING.lock',
  'HEADER_IMPLEMENT.json',
  'BRIEF_IMPLEMENT_v1_2.md',
  'BRIEF_IMPLEMENT_v1_2_hop3.md',
  'BRIEF_IMPLEMENT_v1_2_hop3.md.pre_deadline_backup'
)
Get-ChildItem -LiteralPath $wd -Force | Where-Object {
  $_.Name -like 'EXIT*' -or $_.Name -like 'POLICY*' -or $_.Name -like 'STATUS*' -or $_.Name -like 'NOTIFICATION*' -or $_.Name -like 'RUNNING*'
} | Sort-Object Name | ForEach-Object {
  $hash = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLower()
  Write-Output ($_.Name + ' bytes=' + $_.Length + ' mtime=' + $_.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss') + ' sha=' + $hash)
}
Write-Output '======= RUNNER_HOP3 ======='
$rd = Join-Path $wd 'runner_hop3'
if (Test-Path -LiteralPath $rd) {
  Get-ChildItem -LiteralPath $rd -Force -Recurse | Sort-Object FullName | ForEach-Object {
    $rel = $_.FullName.Substring($wd.Length+1)
    if (-not $_.PSIsContainer) {
      $hash = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLower()
      Write-Output ($rel + ' bytes=' + $_.Length + ' mtime=' + $_.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss') + ' sha=' + $hash)
    } else {
      Write-Output ('DIR ' + $rel)
    }
  }
}
