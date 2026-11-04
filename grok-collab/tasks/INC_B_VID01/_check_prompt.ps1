$rd='C:\Users\Administrator\inc_b_v0_2_4_gate'
Write-Host '=== prompt has 相对? ==='
Select-String -Path "$rd\prompt_incb024_gate.txt","$rd\TASK_GATE_incb024.md" -Pattern '相对开局|相对出单|STATUS' -Encoding UTF8 | ForEach-Object { $_.Path + ':' + $_.LineNumber + ':' + $_.Line }
Write-Host '=== codex exe ==='
$exe='C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
if (Test-Path $exe) { Write-Host "EXE_OK $exe"; & $exe --version 2>&1 | Out-String } else { Write-Host 'EXE_MISSING' }
Write-Host '=== models_cache gpt-6.1-sol ==='
$mc='C:\Users\Administrator\.codex\models_cache.json'
if (Test-Path $mc) { if ((Get-Content $mc -Raw) -match '"slug"\s*:\s*"gpt-6\.1-sol"') { Write-Host 'MODEL_OK' } else { Write-Host 'MODEL_MISSING' } } else { Write-Host 'CACHE_MISSING' }
Write-Host '=== ChatGPT desktop ==='
Get-Process ChatGPT -ErrorAction SilentlyContinue | Select-Object Id,ProcessName,StartTime | Format-Table -AutoSize | Out-String
Write-Host '=== dist/config SHA ==='
function ShaOf($p){ if(Test-Path $p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash} else {'MISSING'} }
Write-Host ('dist=' + (ShaOf 'C:\Users\Administrator\playable_k2\inc_b_v0_2_4\dist\INC_B_P01_v0.2.4.html'))
Write-Host ('cfg=' + (ShaOf 'C:\Users\Administrator\playable_k2\inc_b_v0_2_4\src\config.ts'))
