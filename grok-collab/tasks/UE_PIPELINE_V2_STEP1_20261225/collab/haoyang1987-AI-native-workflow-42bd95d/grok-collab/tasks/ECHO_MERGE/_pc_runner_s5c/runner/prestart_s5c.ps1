# S5c prestart (ASCII). Verify inputs, extract webp, gate selftest, chrome render selftest (host + codex sandbox), model cache.
$SEG = 'C:\Users\Administrator\echo_s5c'; $RD = "$SEG\runner"; $LD = "$RD\logs"
$PY = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$EXE = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$MAT = 'C:\Users\Administrator\materials_purchased\comics_webp'
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
function F([string]$w) { Write-Output "PRESTART_FAIL $w"; exit 1 }
New-Item -ItemType Directory -Force $LD, "$SEG\in", "$SEG\out_S5c\shots", "$SEG\out_S5c\src", "$SEG\work" | Out-Null
if (Test-Path "$SEG\RUNNING_S5c.lock") { $lk = Get-Content "$SEG\RUNNING_S5c.lock" -Raw; if ($lk -match '(?m)^pid=(\d+)') { if (Get-Process -Id $matches[1] -ErrorAction SilentlyContinue) { F "lock_live_pid_$($matches[1])" } }; Write-Output 'PC_LOCK_STALE' } else { Write-Output 'NO_PC_LOCK_S5c' }
$live = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -match 'run_s5c\.ps1' }
if ($live) { F 's5c_proc_alive' }; Write-Output 'NO_S5c_PROCS'
# never touch echo_s6a*
foreach ($n in @('echo_s6a','echo_s6a_r2','echo_s6a_r3','echo_s6a_r3b')) { if ($SEG -like "*$n*") { F 'refuses_s6a_path' } }
if ((ShaOf "$SEG\in\box_sync_echo_S5b3.zip") -ne '383203c328090ce3eb5f29a423d9b18ec1fdd2bd3cc36e16bec2de7c9a86bbb6') { F 'base_zip_sha' }; Write-Output 'BASE_ZIP_OK 383203c3'
if ((ShaOf "$SEG\in\BRIEF_S5c_COMICS_LOCAL.md") -ne '8b65e254c265e1eb919a976d6ddd1b59a672bf36119fbe2387550150f4a7c4c1') { F 'brief_sha' }; Write-Output 'BRIEF_OK 8b65e254'
if ((ShaOf "$SEG\in\comics_webp.zip") -ne '9d0042446b8b4d585c6344fb8b452ae9ecdfd0a85fe72d043e6ba73e0db3c4b5') { F 'webp_zip_sha' }; Write-Output 'WEBP_ZIP_OK 9d004244'
$bad = @(); foreach ($ln in (Get-Content "$RD\EXPECTED_SHA_S5c.txt")) { if ($ln -match '^([0-9a-f]{64}) [ *](.+)$') { if ((ShaOf (Join-Path $SEG ($matches[2] -replace '/', '\'))) -ne $matches[1]) { $bad += $matches[2] } } }
if ($bad) { F ('expected_sha ' + ($bad -join ' ')) }; Write-Output ('EXPECTED_OK ' + @(Get-Content "$RD\EXPECTED_SHA_S5c.txt").Count)
# extract webp into in\comics_webp and materials_purchased
& $PY -c @"
import zipfile, hashlib, shutil, sys
from pathlib import Path
seg=Path(r'$SEG'); zpath=seg/'in'/'comics_webp.zip'; dest=seg/'in'/'comics_webp'; dest.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(zpath) as z: z.extractall(dest)
sumf=seg/'in'/'SHA256SUMS_webp.txt'
bad=[]
for line in sumf.read_text(encoding='utf-8').splitlines():
    line=line.strip()
    if not line or line.startswith('#'): continue
    h, name = line.split(None,1)
    name=name[1:] if name.startswith('*') else name
    p=dest/name.replace('/', '\\\\') if False else dest.joinpath(*name.replace('\\\\','/').split('/'))
    if not p.is_file():
        bad.append('missing:'+name); continue
    got=hashlib.sha256(p.read_bytes()).hexdigest()
    if got!=h.lower(): bad.append('mismatch:'+name)
# long side
from struct import unpack
n_webp=0; too_long=[]
for p in dest.rglob('*.webp'):
    n_webp+=1
    b=p.read_bytes()
    # vp8x/vp8l/vp8 width not always easy; use PIL if present
print('EXTRACTED_WEBP', n_webp, 'BAD', len(bad))
if bad:
    print('BAD_LIST', ' '.join(bad[:20]))
    sys.exit(2)
open(r'$LD\\webp_extract_s5c.log','w',encoding='utf-8').write('ok n=%d bad=0\\n'%n_webp)
"@
if ($LASTEXITCODE -ne 0) { F 'webp_extract_or_sha' }; Write-Output 'WEBP_EXTRACT_SHA_OK'
# copy to materials (read-only source for relative paths)
New-Item -ItemType Directory -Force 'C:\Users\Administrator\materials_purchased' | Out-Null
& $PY -c @"
import shutil, hashlib, sys
from pathlib import Path
src=Path(r'$SEG')/'in'/'comics_webp'
dst=Path(r'$MAT')
if dst.exists():
    # verify or refresh files
    pass
dst.mkdir(parents=True, exist_ok=True)
n=0
for p in src.rglob('*'):
    if p.is_file():
        rel=p.relative_to(src)
        t=dst/rel
        t.parent.mkdir(parents=True, exist_ok=True)
        if (not t.exists()) or (t.stat().st_size!=p.stat().st_size) or (hashlib.sha256(t.read_bytes()).digest()!=hashlib.sha256(p.read_bytes()).digest()):
            shutil.copy2(p,t)
        n+=1
# check long side with PIL
from PIL import Image
long_bad=[]
wc=0
for p in dst.rglob('*.webp'):
    wc+=1
    im=Image.open(p)
    if max(im.size)>1600: long_bad.append(str(p.name)+':%dx%d'%im.size)
print('MATERIALS_COPY', n, 'WEBP', wc)
if wc!=390:
    print('WEBP_COUNT', wc); sys.exit(3)
print('LONG_SIDE_SOURCE_GT1600', len(long_bad), ' '.join(long_bad[:8]))
print('NOTE Codex must resize work copies to long_side<=1600; do not modify in/ or materials source')
"@
if ($LASTEXITCODE -ne 0) { F 'materials_copy_or_size' }; Write-Output 'MATERIALS_WEBP_OK 390 (source may have long_side>1600; Codex resizes work copies)'
# copy titles into runner if needed
if (-not (Test-Path "$RD\text_layer_titles.json")) { Copy-Item "$SEG\in\text_layer_titles.json" "$RD\text_layer_titles.json" }
$st = & $PY "$RD\gate_s5c.py" selftest 2>&1; if ($LASTEXITCODE -ne 0) { $st; F 'gate_selftest' }; Write-Output ($st | Select-Object -Last 3)
$rs = & $PY "$RD\gate_s5c.py" render_selftest $SEG 2>&1; $rs | Select-String 'RENDER' | ForEach-Object { $_.Line.Substring(0, [Math]::Min(200, $_.Line.Length)) }; if ($LASTEXITCODE -ne 0) { $rs; F 'render_selftest_host' }
Push-Location $SEG
$sb = & $EXE sandbox -c sandbox_mode=workspace-write -- $PY "$RD\gate_s5c.py" selftest 2>&1 | Select-Object -Last 2
if ("$sb" -notmatch 'SELFTEST_RESULT=PASS') { Pop-Location; $sb; F "sandbox_python [$sb]" }; Write-Output 'SANDBOX_PYTHON_OK'
$sr = & $EXE sandbox -c sandbox_mode=workspace-write -- $PY "$RD\gate_s5c.py" render_selftest $SEG 2>&1 | Select-String 'RENDER_SELFTEST='
Pop-Location
if ("$sr" -notmatch 'RENDER_SELFTEST=PASS') { $sr; F "sandbox_render [$sr]" }; Write-Output 'SANDBOX_CHROME_RENDER_OK'
$mc = [IO.File]::ReadAllText('C:\Users\Administrator\.codex\models_cache.json'); if ($mc -notmatch '"slug"\s*:\s*"gpt-6-astra"') { F 'model_not_in_cache' }; Write-Output 'MODEL_IN_CACHE gpt-6-astra'
Get-ChildItem $SEG -Directory -Filter 'tmp_*' -ErrorAction SilentlyContinue | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
Get-ChildItem $SEG -Directory -Filter 's5c_*' -ErrorAction SilentlyContinue | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
Write-Output 'PRESTART_OK'
