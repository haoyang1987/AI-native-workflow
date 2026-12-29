import re,hashlib,pathlib
H=pathlib.Path('/workspace/tasks/K2_003P01/_pc_runner_v029_home/home_stage/k2b_v0_2_9')
O=pathlib.Path('/workspace/tasks/K2_003P01/_pc_runner_v029_home2/stage')
t=(H/'run_k2b_v0_2_9.ps1').read_text()
def rep(a,b,cnt=1):
  global t
  assert t.count(a)==cnt,(a,t.count(a)); t=t.replace(a,b)
DIST='88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1'
TEST_OLD='837C60FB731960C9C12E5D3781614AEE6458D6843B062EEF06CFF9D5590D8769'
TEST_NEW='2E769890D4D10378ED1A8D0B1554CDECD880E71148366AF55B587DFEA7974F61'
# header
t='# HOME2 rerun (2026-11-04 Web, Jarvis decision): Codex phase = only fix npm test (tools\\test_v12.mjs version string v0.2.6->v0.2.9, exact-replacement SHA allowed) + write STATUS. No game code change; dist must stay '+DIST+'; CONFIG frozen 1C83BC65. Full protected list restored from company PC (68 = 67 company + v0.2.1 dist). Codex exe = npm vendor codex.exe (has codex-code-mode-host.exe; .sandbox-bin lacked it -> r1 of prev run could not run tools). Timeout 88 min.\r\n'+t
rep("$exe    = 'C:\\Users\\Admin\\.codex\\.sandbox-bin\\codex.exe'","$exe    = 'C:\\Users\\Admin\\AppData\\Roaming\\npm\\node_modules\\@openai\\codex\\node_modules\\@openai\\codex-win32-x64\\vendor\\x86_64-pc-windows-msvc\\bin\\codex.exe'")
rep('$prompt = "$rd\\prompt_$tag.txt"','$prompt = "$rd\\prompt_${tag}_home2.txt"')
rep('$toolsSnap = "$rd\\tools_snapshot_$tag.txt"','$toolsSnap = "$rd\\tools_snapshot_${tag}_home2.txt"')
rep('$timeoutMin = 110','$timeoutMin = 88')
# protected additions: company entries missing at home
miss=[l.split('|') for l in open('/tmp/missing.txt').read().splitlines()]
add=[]
for n,p,s in miss:
  p=p.replace('C:\\Users\\Administrator\\playable_k2','$base').replace('C:\\Users\\Administrator\\k2b_','C:\\Users\\Admin\\Documents\\Codex\\k2b_')
  add.append('  ,@("%s", \'%s\', \'%s\')'%(p,s,n))
add.append('  ,@("$base\\k2b_v0_2_1\\dist\\K2_003P01_K2B_v0.2.1.html", \'C0649925B343BE55FD095DB5E674E9FEB94410EE80535B637EF483F79E22D310\', \'v021_dist_acc41\')')
add.append('  ,@("$cd\\tools_k2b_v029\\shots_v029.mjs", \'93EE579A7E2A452B02C808B37472D2900E41594D6546AA44016BFF36DEDF230C\', \'lock_shots_v029_home_r1\')')
rep("'lock_src_14')\r\n)" if "'lock_src_14')\r\n)" in t else "'lock_src_14')\n)", "'lock_src_14')\n"+"\n".join(add)+"\n)")
rep("@(\"$cd\\tools\\test_v12.mjs\", '%s', 'lock_test')"%TEST_OLD, "@(\"$cd\\tools\\test_v12.mjs\", '%s|%s', 'lock_test_or_v029fix')"%(TEST_OLD,TEST_NEW))
# Watch supports A|B
rep("$h = ShaOf $e[0]; if ($h -ne $e[1]) {","$h = ShaOf $e[0]; if (($e[1] -split '\\|') -notcontains $h) {")
# tools snapshot excludes test_v12.mjs (covered by lock_test_or_v029fix)
rep('Get-ChildItem "$cd\\tools\\*" -File | Sort-Object Name |','Get-ChildItem "$cd\\tools\\*" -File | Where-Object { $_.Name -ne \'test_v12.mjs\' } | Sort-Object Name |')
# lock text
i=t.index("$lockTxt = 'task="); j=t.index('\n',i)
t=t[:i]+"$lockTxt = 'task=K2_003P01_K2B_v0.2.9 state=running hop=2 stage=k2b029_home2 phase=patch_npmtest_status wrapper_pid=' + $PID + ' pid=' + $PID + ' model=' + $model + ' effort=' + $effort + ' tier=default host=haoyang-home-pc/' + $env:COMPUTERNAME + ' machineId=bf0da956-5960-4ecc-9262-e5ad29506691 note=rerun2_patch_npmtest_status start=' + (Get-Date -Format o) + ' session=pending'\r"+t[j:]
# extra BOM selftests: BOM PASS 41 must be OK, BOM pass=true total=40 must NG
k=t.index("if (-not ($okA -and $okB))")
extra='''$st2 = "$rd\\_gate_selftest2"; if (Test-Path $st2) { Remove-Item $st2 -Recurse -Force }; New-Item -ItemType Directory -Force -Path $st2 | Out-Null
[IO.File]::WriteAllText("$st2\\acc_v029_base.json", '{"pass":true,"total":41,"passed":41,"failed":[]}', $utf8bom); [IO.File]::WriteAllText("$st2\\acc_v029.json", '{"pass":true,"total":33,"passed":33,"failed":[]}', $utf8bom); [IO.File]::WriteAllText("$st2\\bot_v029.json", $botOk5, $utf8bom)
$null = & node $gateJs $st2 2>&1; $c2 = $LASTEXITCODE; $okC = (($c2 -band 7) -eq 0)
[IO.File]::WriteAllText("$st2\\acc_v029_base.json", '{"pass":true,"total":40,"passed":40,"failed":[]}', $utf8bom)
$null = & node $gateJs $st2 2>&1; $c3 = $LASTEXITCODE; $okD = (($c3 -band 1) -ne 0)
$fy = "$st2\\flag_bom_pass.flag"; [IO.File]::WriteAllText($fy, "EXIT PASS selftest`r`n", $utf8bom)
$fl2 = ([IO.File]::ReadAllText($fy, (New-Object System.Text.UTF8Encoding($false)))).TrimStart([char]0xFEFF, ' ', "`t", "`r", "`n").Split("`n")[0].Trim().Trim([char]0xFEFF).Trim(); $okE = ($fl2 -match '^EXIT PASS(\\s|$)')
$rb = [IO.File]::ReadAllBytes($fx); $okF = ($rb[0] -eq 0xEF) -and ($rb[1] -eq 0xBB) -and ($rb[2] -eq 0xBF)
L ('GATE_SELFTEST2 bom_pass41_bits=' + $c2 + ' ok=' + $okC + ' bom_total40_bits=' + $c3 + ' ok=' + $okD + ' bom_flag_pass_first=[' + $fl2 + '] ok=' + $okE + ' fixture_has_bom_bytes=' + $okF)
if (-not ($okC -and $okD -and $okE -and $okF)) { Fin 'FAIL' ('GATE_SELFTEST2_FAIL ' + $okC + $okD + $okE + $okF) 3 }
'''
t=t[:k]+extra+t[k:]
# gate: dist must equal frozen SHA; status must exist and mention CONFIG + dist
rep("if ($sha -eq 'MISSING' -or $sha -eq $preDist) { $fail += 'no_new_dist_v0.2.9' }","if ($sha -ne '%s') { $fail += ('dist_not_frozen_' + $sha) }"%DIST)
rep("$stOk = (Test-Path $statusF) -and ([IO.File]::ReadAllText($statusF).ToUpper().Contains('1C83BC65'))","$stTxt = if (Test-Path $statusF) { [IO.File]::ReadAllText($statusF, (New-Object System.Text.UTF8Encoding($false))).TrimStart([char]0xFEFF).ToUpper() } else { '' }; $stOk = $stTxt.Contains('1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA') -and $stTxt.Contains('%s')"%DIST)
rep("if (-not $accBaseOk) { $fail += 'acc_base_41' }","if (-not $stOk) { $fail += 'status_missing_or_no_sha' }; if (-not $accBaseOk) { $fail += 'acc_base_41' }")
rep("$preDist = ShaOf $dist; L ('PRE dist_v0.2.9=' + $preDist)","$preDist = ShaOf $dist; L ('PRE dist_v0.2.9=' + $preDist); if ($preDist -ne '%s') { Fin 'FAIL' ('PRE dist not frozen ' + $preDist) 3 }; if ((ShaOf $cfgPath) -ne $CFG_LOCK) { Fin 'FAIL' 'PRE config not 1C83BC65' 3 }"%DIST)
t=t.replace('\r\n','\n').replace('\n','\r\n')
assert all(ord(c)<128 for c in t)
(O/'run_k2b_v0_2_9_home2.ps1').write_bytes(t.encode('ascii'))
s=(H/'start_k2b_v0_2_9.ps1').read_text().replace('run_k2b_v0_2_9.ps1','run_k2b_v0_2_9_home2.ps1').replace('for run_k2b','for run_k2b')
s=s.replace('\r\n','\n').replace('\n','\r\n'); (O/'start_k2b_v0_2_9_home2.ps1').write_bytes(s.encode('ascii'))
n=len(re.findall(r"^\s*,?@\(", t.split('$prot = @(')[1].split('\n)')[0], re.M)); print('prot entries',n)
