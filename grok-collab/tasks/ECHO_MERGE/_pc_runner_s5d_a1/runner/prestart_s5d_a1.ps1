# S5d A1 prestart (ASCII). Copy base zips from existing PC dirs, verify SHA, extract, gate selftest, model cache.
$SEG = 'C:\Users\Administrator\echo_s5d_a1'; $RD = "$SEG\runner"; $LD = "$RD\logs"
$PY = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$EXE = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
function F([string]$w) { Write-Output "PRESTART_FAIL $w"; exit 1 }
New-Item -ItemType Directory -Force $LD, "$SEG\in", "$SEG\out_S5d\shots", "$SEG\out_S5d\src", "$SEG\work" | Out-Null
if (Test-Path "$SEG\RUNNING_S5d.lock") { $lk = Get-Content "$SEG\RUNNING_S5d.lock" -Raw; if ($lk -match '(?m)^pid=(\d+)') { if (Get-Process -Id $matches[1] -ErrorAction SilentlyContinue) { F "lock_live_pid_$($matches[1])" } }; Write-Output 'PC_LOCK_STALE' } else { Write-Output 'NO_PC_LOCK_S5d' }
$live = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -match 'run_s5d_a1\.ps1' }
if ($live) { F 's5d_a1_proc_alive' }; Write-Output 'NO_S5d_A1_PROCS'
# refuse to run inside other echo segments
foreach ($n in @('echo_s5c','echo_s6a','echo_s6a_r2','echo_s6a_r3','echo_s6a_r3b')) { if ($SEG -like "*\$n") { F 'refuses_other_echo_path' } }
# copy base zips from already-verified PC copies (do not touch their contents)
$src5c = 'C:\Users\Administrator\echo_s5c\box_sync_echo_S5c.zip'
$src6a = 'C:\Users\Administrator\echo_s6a_r3b\box_sync_echo_S6a_r3b.zip'
if (-not (Test-Path $src5c)) { F 'missing_src_s5c_zip' }
if (-not (Test-Path $src6a)) { F 'missing_src_s6a_zip' }
if ((ShaOf $src5c) -ne '3a2cb38a6d2d7d52ee328ae0425c79bb05cb259d35ec7dd85bd3c90ae1c75ba5') { F 'src_s5c_zip_sha' }
if ((ShaOf $src6a) -ne '21b93b5b7b4e6cc6d88507326b8789a0817291a06e01ce7128b23c4a81a20945') { F 'src_s6a_zip_sha' }
Copy-Item -Force $src5c "$SEG\in\box_sync_echo_S5c.zip"
Copy-Item -Force $src6a "$SEG\in\box_sync_echo_S6a_r3b.zip"
if ((ShaOf "$SEG\in\box_sync_echo_S5c.zip") -ne '3a2cb38a6d2d7d52ee328ae0425c79bb05cb259d35ec7dd85bd3c90ae1c75ba5') { F 's5c_zip_sha' }; Write-Output 'S5C_ZIP_OK 3a2cb38a'
if ((ShaOf "$SEG\in\box_sync_echo_S6a_r3b.zip") -ne '21b93b5b7b4e6cc6d88507326b8789a0817291a06e01ce7128b23c4a81a20945') { F 's6a_zip_sha' }; Write-Output 'S6A_ZIP_OK 21b93b5b'
if ((ShaOf "$SEG\in\BRIEF_S5d_TOPICS_DEPLOY.md") -ne 'cd4fe06beb083a9787c60d6c77cb3268e0b41c89df57753b84c5b4479e9d0123') { F 'brief_sha' }; Write-Output 'BRIEF_OK cd4fe06b'
if ((ShaOf "$SEG\in\EXIT_S5c.json") -ne '25916601d612a851719a3b240a0d31814a4e4748f8f5a8407fc2bf744a2d9c77') { F 'exit_s5c_sha' }; Write-Output 'EXIT_S5c_OK 25916601'
if ((ShaOf "$SEG\in\EXIT_S6a_r3b_fin_combined.json") -ne '5e7837fe0dc704b95eee634440d8349c2fb21e251a536fe2a0ca6996996860f0') { F 'exit_s6a_sha' }; Write-Output 'EXIT_S6a_OK 5e7837fe'
$bad = @(); foreach ($ln in (Get-Content "$RD\EXPECTED_SHA_S5d_A1.txt")) { if ($ln -match '^([0-9a-f]{64}) [ *](.+)$') { if ((ShaOf (Join-Path $SEG ($matches[2] -replace '/', '\'))) -ne $matches[1]) { $bad += $matches[2] } } }
if ($bad) { F ('expected_sha ' + ($bad -join ' ')) }; Write-Output ('EXPECTED_OK ' + @(Get-Content "$RD\EXPECTED_SHA_S5d_A1.txt").Count)
# extract S5c into work\ (zip already has work\ prefix)
Write-Output 'EXTRACT_S5c_START'
& $PY -c @"
import zipfile, shutil, sys
from pathlib import Path
seg=Path(r'$SEG')
zpath=seg/'in'/'box_sync_echo_S5c.zip'
dest=seg/'work'
# extract into a temp then move work/ if present
tmp=seg/'tmp_extract_s5c'
if tmp.exists(): shutil.rmtree(tmp)
tmp.mkdir(parents=True)
with zipfile.ZipFile(zpath) as z: z.extractall(tmp)
src=tmp/'work' if (tmp/'work').is_dir() else tmp
if dest.exists():
    # keep dest if already extracted with same size marker; else refresh
    shutil.rmtree(dest)
shutil.copytree(src, dest)
shutil.rmtree(tmp, ignore_errors=True)
site=dest/'out_S5b_3'
print('EXTRACT_S5C_OK site=', site.exists(), 'package', (site/'package.json').is_file())
if not (site/'package.json').is_file():
    sys.exit(4)
"@
if ($LASTEXITCODE -ne 0) { F 'extract_s5c' }; Write-Output 'EXTRACT_S5C_OK'
Write-Output 'EXTRACT_S6a_START'
& $PY -c @"
import zipfile, shutil, sys
from pathlib import Path
seg=Path(r'$SEG')
zpath=seg/'in'/'box_sync_echo_S6a_r3b.zip'
dest=seg/'ref_s6a_r3b'
if dest.exists(): shutil.rmtree(dest)
dest.mkdir(parents=True)
with zipfile.ZipFile(zpath) as z: z.extractall(dest)
shots=list(dest.rglob('s6a_r3b_spell_portrait.png'))
print('EXTRACT_S6A_OK shots', len(list(dest.rglob('*.png'))), 'spec', any(p.name=='layout_spec_S6a_r3b.json' for p in dest.rglob('*.json')))
if not shots:
    sys.exit(5)
"@
if ($LASTEXITCODE -ne 0) { F 'extract_s6a' }; Write-Output 'EXTRACT_S6A_OK'
$st = & $PY "$RD\gate_s5d_a1.py" selftest 2>&1; if ($LASTEXITCODE -ne 0) { $st; F 'gate_selftest' }; Write-Output ($st | Select-Object -Last 3)
if (-not (Test-Path $EXE)) { F 'codex_missing' }
$mc = [IO.File]::ReadAllText('C:\Users\Administrator\.codex\models_cache.json'); if ($mc -notmatch '"slug"\s*:\s*"gpt-6-astra"') { F 'model_not_in_cache' }; Write-Output 'MODEL_IN_CACHE gpt-6-astra'
Get-ChildItem $SEG -Directory -Filter 'tmp_*' -ErrorAction SilentlyContinue | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
Write-Output 'PRESTART_OK'
