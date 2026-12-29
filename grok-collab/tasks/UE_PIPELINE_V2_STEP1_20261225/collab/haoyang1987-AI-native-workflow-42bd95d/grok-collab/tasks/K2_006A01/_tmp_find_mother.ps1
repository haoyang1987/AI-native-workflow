$ErrorActionPreference='Continue'
function Get-Sha256($f){ if (Test-Path -LiteralPath $f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
Write-Output '=== v3e_r9_build listing ==='
$root='C:\Users\Administrator\k2_scn01'
if (Test-Path $root) { Get-ChildItem $root -Directory | ForEach-Object { Write-Output ('DIR ' + $_.Name) } } else { Write-Output 'NO_K2_SCN01' }
$b='C:\Users\Administrator\k2_scn01\v3e_r9_build'
if (Test-Path $b) { Get-ChildItem $b -Recurse -File -ErrorAction SilentlyContinue | Select-Object -First 80 | ForEach-Object { Write-Output ($_.FullName + ' ' + $_.Length) } } else { Write-Output 'NO_v3e_r9_build' }
Write-Output '=== search blend names ==='
Get-ChildItem $root -Recurse -Filter '*.blend' -ErrorAction SilentlyContinue | Where-Object { $_.Name -match 'assembl|module|SCN01|v3e' } | Select-Object -First 50 | ForEach-Object { Write-Output ($_.FullName + ' ' + $_.Length + ' ' + (Get-Sha256 $_.FullName)) }
Write-Output 'SEARCH_DONE'
