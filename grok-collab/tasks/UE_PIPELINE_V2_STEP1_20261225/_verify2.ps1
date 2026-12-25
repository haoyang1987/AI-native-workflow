$ErrorActionPreference='Continue'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$d='D:\orca\playable-studio\ue_pipeline_v2_20261225'
'NOW: ' + (Get-Date -Format o)
'runner alive: ' + [bool](Get-Process -Id 27280 -ErrorAction SilentlyContinue)
'codex alive: ' + [bool](Get-Process -Id 20844 -ErrorAction SilentlyContinue)
Get-Content "$d\RUNNING.lock" -Encoding UTF8
'UNREAL count: ' + @(Get-Process | Where-Object { $_.ProcessName -like 'Unreal*' }).Count
'== err head'
Get-Content "$d\_exec.err" -Encoding UTF8 -TotalCount 25
'== session lines'
Select-String -Path "$d\_exec.err" -Pattern 'session id|model:|reasoning' | Select-Object -First 6 | ForEach-Object { $_.Line }
'== err tail'
Get-Content "$d\_exec.err" -Encoding UTF8 -Tail 12
'== dir'
Get-ChildItem $d | Select-Object Name,LastWriteTime | Format-Table -Auto | Out-String
