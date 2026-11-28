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
    $_.CommandLine -match '01a221c5-9595-71e1-b190-5009f74b976e'
  )
} | ForEach-Object {
  Write-Output ('pid=' + $_.ProcessId + ' ppid=' + $_.ParentProcessId + ' name=' + $_.Name + ' cmd=' + $_.CommandLine)
}
Write-Output '======= EXIT CANDIDATES ======='
if (Test-Path -LiteralPath $wd) {
  Get-ChildItem -LiteralPath $wd -Force | Where-Object { $_.Name -like 'EXIT*' -or $_.Name -like 'STATUS*' -or $_.Name -like 'HEADER*' } | ForEach-Object {
    $hash = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLower()
    Write-Output ($_.Name + ' bytes=' + $_.Length + ' mtime=' + $_.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss') + ' sha=' + $hash)
  }
} else {
  Write-Output 'WORKDIR_MISSING'
}
Write-Output '======= DIR LISTING (top) ======='
if (Test-Path -LiteralPath $wd) {
  Get-ChildItem -LiteralPath $wd -Force | Sort-Object Name | ForEach-Object {
    $kind = if ($_.PSIsContainer) { 'DIR' } else { 'FILE' }
    Write-Output ($kind + ' ' + $_.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss') + ' ' + $_.Length + ' ' + $_.Name)
  }
}
