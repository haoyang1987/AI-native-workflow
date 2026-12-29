import re, pathlib, hashlib
H=pathlib.Path('/workspace/tasks/K2_003P01/_pc_runner_v029_home'); RD=H/'home_stage/k2b_v0_2_9'; CD=H/'home_stage/playable_k2/k2b_v0_2_9'
sha=lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest().upper()
t=(RD/'run_k2b_v0_2_9.ps1').read_text(encoding='ascii')
RDW=r'C:\Users\Admin\Documents\Codex\k2b_v0_2_9'
t=t.replace(r"$env:PATH = 'C:\Users\Administrator\tools\node-v24.22.0-win-x64;' + $env:PATH", r"$env:PATH = 'C:\Program Files\nodejs;C:\Users\Admin\AppData\Roaming\npm;' + $env:PATH")
t=t.replace(r"$rd     = 'C:\Users\Administrator\k2b_v0_2_9'", "$rd     = '"+RDW+"'")
t=t.replace(r"C:\Users\Administrator\.codex\.sandbox-bin\codex.exe", r"C:\Users\Admin\.codex\.sandbox-bin\codex.exe")
t=t.replace(r"'C:\Users\Administrator\playable_k2'", r"'C:\Users\Admin\playable_k2'")
# prune protected entries absent on home PC
keep=[]; drop=[]
lines=t.split('\n')
s=lines.index(next(l for l in lines if l.startswith('$prot = @(')))
e=next(i for i in range(s,len(lines)) if lines[i].strip()==')')
out=[]
for l in lines[s+1:e]:
  m=re.search(r'@\(([^,]+),',l)
  p=m.group(1)
  ok = p.startswith('"$cd') or p in ('$botJs','$gateJs','$attrJs','"$rd\\BRIEF_v029.md"','$V024DIST') or 'k2b_v0_2_7' in p
  (keep if ok else drop).append(l)
keep[0]=keep[0].lstrip().lstrip(',').join(['  ','']) if False else '  '+keep[0].strip().lstrip(',')
for i in range(1,len(keep)): keep[i]='  ,'+keep[i].strip().lstrip(',')
lines=lines[:s+1]+keep+lines[e:]
t='\n'.join(lines)
rep={'39BFB3864E94C5A0E0DE8B668F7366C39DE97870C08186ED69E7727B25B09AC9':sha(CD/'tools/runtime_v12.mjs'),
     'C12A67BCE3F9DD3578F31C72C049FA957ADDD27DCDFEE1755E6EC442A6E0E398':sha(CD/'tools_k2b_v029/acc_v029_base.mjs'),
     '5A7621035D8FD7EE0F9CD99018111EE2BC1AE588FC21A6143B7F98E03F10C97C':sha(RD/'bot_box1x_v029.mjs')}
for a,b in rep.items(): assert a in t; t=t.replace(a,b)
assert sha(CD/'tools_k2b_v029/acc_v029.mjs') in t and sha(RD/'gate_json_k2b029.cjs') in t and sha(RD/'cta_attrib_k2b029.cjs') in t and sha(RD/'BRIEF_v029.md') in t
# lock text: home host + note
t=t.replace("' host=' + $env:COMPUTERNAME + '", "' host=haoyang-home-pc/' + $env:COMPUTERNAME + ' note=rerun_after_companypc_capacity_fail")
# BOM gate selftest before Codex (must-FAIL BOM case), inserted before PREFLIGHT log line
st = r'''# ---- BOM gate selftest (utf-8-sig+strip; BOM+FAIL must judge FAIL) - no Codex unless PASS ----
$stDir = "$rd\_gate_selftest"; if (Test-Path $stDir) { Remove-Item $stDir -Recurse -Force }; New-Item -ItemType Directory -Force -Path $stDir | Out-Null
$utf8bom = New-Object System.Text.UTF8Encoding($true)
$botOk5 = '{"par":1,"runs":[' + ((1..5 | ForEach-Object { '{"branch":"guard","reachedCta":true,"d2ToSettle":true,"configOk":true,"ctaSec":100},{"branch":"cutter","reachedCta":true,"d2ToSettle":true,"configOk":true,"ctaSec":100}' }) -join ',') + ']}'
[IO.File]::WriteAllText("$stDir\acc_v029_base.json", '{"pass":false,"total":41,"passed":40,"failed":["x"]}', $utf8bom)
[IO.File]::WriteAllText("$stDir\acc_v029.json", '{"pass":true,"total":20,"passed":20,"failed":[]}', $utf8bom)
[IO.File]::WriteAllText("$stDir\bot_v029.json", $botOk5, $utf8bom)
$null = & node $gateJs $stDir 2>&1; $c1 = $LASTEXITCODE
$okA = (($c1 -band 1) -ne 0) -and (($c1 -band 2) -eq 0) -and (($c1 -band 4) -eq 0)
$fx = "$stDir\flag_bom_fail.flag"; [IO.File]::WriteAllText($fx, "EXIT FAIL selftest`r`n", $utf8bom)
$fl = ([IO.File]::ReadAllText($fx, (New-Object System.Text.UTF8Encoding($false)))).TrimStart([char]0xFEFF, ' ', "`t", "`r", "`n").Split("`n")[0].Trim().Trim([char]0xFEFF).Trim()
$okB = -not ($fl -match '^EXIT PASS(\s|$)') -and ($fl -match '^EXIT FAIL')
L ('GATE_SELFTEST bom_json_fail_bits=' + $c1 + ' json_ok=' + $okA + ' bom_flag_first=[' + $fl + '] flag_ok=' + $okB)
if (-not ($okA -and $okB)) { Fin 'FAIL' ('GATE_SELFTEST_FAIL json=' + $okA + ' flag=' + $okB) 3 }
'''
anchor="L ('PREFLIGHT model "
assert anchor in t; t=t.replace(anchor, st+anchor,1)
t=t.replace("# K2_003P01_K2B v0.2.9 05c shot-retiming Codex runner (", "# HOME PC (Haoyang) adaptation 2026-11-04 Web: paths Admnistr->Admin (company user dir -> home user dir), runner dir Documents\\Codex\\k2b_v0_2_9, protected list pruned to files present on home PC, puppeteer path hashes recomputed, BOM gate selftest added. Gates otherwise identical to company PC.\r\n# K2_003P01_K2B v0.2.9 05c shot-retiming Codex runner (",1)
assert 'Administrator' not in t, [l for l in t.split('\n') if 'Administrator' in l]
t.encode('ascii')
(RD/'run_k2b_v0_2_9.ps1').write_text(t,encoding='ascii',newline='')
# tools snapshot
ts=(RD/'tools_snapshot_k2b029.txt').read_text().replace('39BFB3864E94C5A0E0DE8B668F7366C39DE97870C08186ED69E7727B25B09AC9',sha(CD/'tools/runtime_v12.mjs'))
(RD/'tools_snapshot_k2b029.txt').write_text(ts)
p=(RD/'prompt_k2b029.txt').read_text(encoding='utf8')
p=p.replace('You are Codex on company PC BJQJPC-0853.','You are Codex on home PC Haoyang (rerun of the same BRIEF after company-PC capacity failure; brand-new session).')
p=p.replace(r'C:\Users\Administrator\k2b_v0_2_9', RDW)
p=p.replace('3. '+RDW+r'\BRIEF_v029.md   <- the full task spec; follow it exactly.', '3. '+RDW+r'\BRIEF_v029.md   <- the full task spec; follow it exactly.'+'\r\nPATH MAPPING (home PC): wherever BRIEF/RULES say C:\\Users\\Administrator\\k2b_v0_2_9\\ read '+RDW+'\\ ; wherever they say C:\\Users\\Administrator\\playable_k2\\ read C:\\Users\\Admin\\playable_k2\\ (project = C:\\Users\\Admin\\playable_k2\\k2b_v0_2_9). Puppeteer-core: C:/Users/Admin/playable_k2/k2_three/node_modules/puppeteer-core.')
assert 'Administrator\\k2b' not in p.split('PATH MAPPING')[0]
(RD/'prompt_k2b029.txt').write_text(p,encoding='utf8',newline='')
print('kept',len(keep),'dropped',len(drop)); print(open(RD/'prompt_k2b029.txt').read()[:900])
