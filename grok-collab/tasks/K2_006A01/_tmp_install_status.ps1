$ErrorActionPreference='Continue'
Write-Output ('NOW=' + (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'))
$partial='C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip.partial'
$zip='C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip'
$log='C:\Users\Administrator\blender\install_5.2.4.log'
if (Test-Path $log) { Get-Content $log -Raw }
if (Test-Path $partial) { $i=Get-Item $partial; Write-Output ('PARTIAL bytes=' + $i.Length + ' mtime=' + $i.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz')) } else { Write-Output 'NO_PARTIAL' }
if (Test-Path $zip) { $i=Get-Item $zip; Write-Output ('ZIP bytes=' + $i.Length + ' mtime=' + $i.LastWriteTime.ToString('yyyy-MM-ddTHH:mm:sszzz')) } else { Write-Output 'NO_ZIP' }
Get-Process | Where-Object { $_.Name -match '^(curl|powershell)$' } | ForEach-Object { Write-Output ('PROC name=' + $_.Name + ' id=' + $_.Id + ' start=' + $_.StartTime) }
Get-CimInstance Win32_Process | Where-Object { $_.Name -match '^(curl|powershell).exe$' -and $_.CommandLine -match 'blender|install_blender|524' } | ForEach-Object { Write-Output ('CIM name=' + $_.Name + ' pid=' + $_.ProcessId + ' parent=' + $_.ParentProcessId + ' line=' + $_.CommandLine) }
Write-Output 'STATUS_DONE'
