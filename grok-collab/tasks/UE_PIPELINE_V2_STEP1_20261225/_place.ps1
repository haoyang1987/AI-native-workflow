$ErrorActionPreference='Stop'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$n='D:\orca\playable-studio\ue_pipeline_v2_20261225'
if (-not (Test-Path -LiteralPath $n)) { New-Item -ItemType Directory -Path $n | Out-Null }
New-Item -ItemType Directory -Path "$n\inputs" -Force | Out-Null
New-Item -ItemType Directory -Path "$n\review" -Force | Out-Null
New-Item -ItemType Directory -Path "$n\tools" -Force | Out-Null
foreach ($f in @('BRIEF.md','_prompt.txt','_launch.ps1','_run_codex.ps1')) { Copy-Item -LiteralPath "C:\Users\Administrator\Temp\pv2_$f" -Destination "$n\$f" -Force }
Expand-Archive -LiteralPath 'C:\Users\Administrator\Temp\pv2_inputs.zip' -DestinationPath "$n\inputs" -Force
Get-ChildItem $n -Recurse -File | Select-Object FullName,Length | Format-Table -Auto | Out-String -Width 250
