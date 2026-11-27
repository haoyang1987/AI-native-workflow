# S6a prestart (ASCII). Verify inputs, extract style refs, gate selftest, sandbox python, model cache.
$SEG = 'C:\Users\Administrator\echo_s6a'; $RD = "$SEG\runner"; $LD = "$RD\logs"
$PY = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$EXE = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
function F([string]$w) { Write-Output "PRESTART_FAIL $w"; exit 1 }
New-Item -ItemType Directory -Force $LD | Out-Null
if (Test-Path "$SEG\RUNNING_S6a.lock") { $lk = Get-Content "$SEG\RUNNING_S6a.lock" -Raw; if ($lk -match '(?m)^pid=(\d+)') { if (Get-Process -Id $matches[1] -ErrorAction SilentlyContinue) { F "lock_live_pid_$($matches[1])" } }; Write-Output 'PC_LOCK_STALE' } else { Write-Output 'NO_PC_LOCK_S6a' }
$live = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -match 'run_s6a\.ps1' }
if ($live) { F 's6a_proc_alive' }; Write-Output 'NO_S6a_PROCS'
if ((ShaOf "$SEG\in\box_sync_echo_S5b3.zip") -ne '383203c328090ce3eb5f29a423d9b18ec1fdd2bd3cc36e16bec2de7c9a86bbb6') { F 'base_zip_sha' }; Write-Output 'BASE_ZIP_OK 383203c3'
if ((ShaOf "$SEG\in\BRIEF_ECHO_MERGE_S6_typing.md") -ne 'd2b71dd678c39244b7ef3ac5e53530784a7d48243c46cca7469cfbc648674e0c') { F 'brief_sha' }; Write-Output 'BRIEF_OK d2b71dd6'
$bad = @(); foreach ($ln in (Get-Content "$RD\EXPECTED_SHA_S6a.txt")) { if ($ln -match '^([0-9a-f]{64}) [ *](.+)$') { if ((ShaOf (Join-Path $SEG ($matches[2] -replace '/', '\'))) -ne $matches[1]) { $bad += $matches[2] } } }
if ($bad) { F ('expected_sha ' + ($bad -join ' ')) }; Write-Output ('EXPECTED_OK ' + @(Get-Content "$RD\EXPECTED_SHA_S6a.txt").Count)
if (-not (Test-Path "$SEG\base\s5b3_ref\src\app\styles.css")) {
  & $PY -c "import zipfile,sys;from pathlib import Path;z=zipfile.ZipFile(sys.argv[1]);want=['src/app/styles.css','src/app/index.html','shots/s5b2b_ipad_portrait.png','shots/s5b2b_ipad_landscape.png','shots/s5b2b_phone_typing.png','shots/s5b2b_phone_judged.png'];n=0;names=z.namelist();[None for _ in []];out=Path(sys.argv[2]);[((out/w).parent.mkdir(parents=True,exist_ok=True),(out/w).write_bytes(z.read('out_S5b_3/'+w))) for w in want];print('REF_EXTRACTED',len(want))" "$SEG\in\box_sync_echo_S5b3.zip" "$SEG\base\s5b3_ref"
  if ($LASTEXITCODE -ne 0) { F 'extract_refs' }
}
& $PY -c "import hashlib,sys;from pathlib import Path;seg=Path(sys.argv[1]);fs=sorted(p for p in (seg/'base').rglob('*') if p.is_file());open(sys.argv[2],'w',newline='\n').write(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(seg).as_posix()+'\n' for p in fs));print('BASE_SUMS',len(fs))" $SEG "$RD\BASE_SHA256SUMS.txt"
if ($LASTEXITCODE -ne 0) { F 'base_sums' }
New-Item -ItemType Directory -Force "$SEG\out_S6a\shots" | Out-Null; Write-Output 'OUT_READY out_S6a'
$st = & $PY "$RD\gate_s6a.py" selftest 2>&1; if ($LASTEXITCODE -ne 0) { $st; F 'gate_selftest' }; Write-Output ($st | Select-Object -Last 1)
Push-Location $SEG
$sb = & $EXE sandbox -c sandbox_mode=workspace-write -- $PY "$RD\gate_s6a.py" selftest 2>&1 | Select-Object -Last 1
Pop-Location
if ("$sb" -notmatch 'SELFTEST_RESULT=PASS') { F "sandbox_python [$sb]" }; Write-Output 'SANDBOX_PYTHON_OK'
$mc = [IO.File]::ReadAllText('C:\Users\Administrator\.codex\models_cache.json'); if ($mc -notmatch '"slug"\s*:\s*"gpt-6\.1-sol"') { F 'model_not_in_cache' }; Write-Output 'MODEL_IN_CACHE gpt-6.1-sol'
Write-Output 'PRESTART_OK'
