$ErrorActionPreference='Stop'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$n='D:\orca\playable-studio\ue_koa_19136_truck_audio_v4_20261225'
if (Test-Path -LiteralPath $n) { 'EXISTS already: ' + $n; Get-ChildItem $n | ForEach-Object Name; exit 4 }
New-Item -ItemType Directory -Path $n | Out-Null
New-Item -ItemType Directory -Path "$n\review" -Force | Out-Null
New-Item -ItemType Directory -Path "$n\work" -Force | Out-Null
New-Item -ItemType Directory -Path "$n\stems" -Force | Out-Null
New-Item -ItemType Directory -Path "$n\src" -Force | Out-Null
foreach ($f in @('BRIEF.md','_prompt.txt','_launch.ps1','_run_codex.ps1')) { Copy-Item -LiteralPath "C:\Users\Administrator\Temp\av4_$f" -Destination "$n\$f" -Force }
Get-ChildItem $n -Recurse -File | Select-Object FullName,Length | Format-Table -Auto | Out-String -Width 250
foreach ($f in @('BRIEF.md','_prompt.txt','_launch.ps1','_run_codex.ps1')) { (Get-FileHash "$n\$f" -Algorithm SHA256).Hash + '  ' + $f }
