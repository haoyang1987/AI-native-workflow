# -*- coding: utf-8 -*-
import pathlib, re, hashlib
BASE = pathlib.Path('/workspace/tasks/K2_003P01/_pc_runner_v0210_home/run_k2b_v0_2_9_home2.BASE.ps1')
OUT = pathlib.Path('/workspace/tasks/K2_003P01/_pc_runner_v0210_home')
lines = BASE.read_text(encoding='utf-8').replace('\r\n','\n').replace('\r','\n').split('\n')

# Drop unlock lines
drop_sub = ['\\thief.ts"', 'shots_v029.mjs']
kept=[]
for ln in lines:
    if any(s in ln for s in drop_sub) and 'lock_' in ln:
        print('DROP', ln[:100]); continue
    kept.append(ln)
t='\n'.join(kept)

BASE_DIST='88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1'
BUILD_SHA='27D8355F0B7C41577DD62AEDF7A2D4049A9D40D4291201F5AEA35736A00D860F'
TEST_SHA='14C07DF83B5DBBEF890DC88819B9697E347B5D97C1323E5D630E186037CC986F'
ACC_BASE='B36DE280D0D3F22F2C393DCB25DB7B6EF6B8187479D8264660F8889C104D5C64'
ACC_NEW='7055EB44E956C023C9C0C13C08EE644C5658066D0A47382E952004E164857FEC'

def rep(a,b,cnt=None):
    global t
    n=t.count(a)
    if cnt is not None: assert n==cnt,(a[:70],n,cnt)
    else: assert n>=1,(a[:70],n)
    t=t.replace(a,b)

hdr=("# K2B v0.2.10 HOME (2026-11-04 Web, Jarvis): Codex ONE phase = display-layer meat return "
     "horizontal (thief.ts drop destination toward counter, NOT route.steal) + shots_v0210.mjs 05c "
     "retarget ((horiz leave OR landed) AND (fleeAway OR leave-table)); runner then hard gate. "
     "CONFIG frozen 1C83BC65. Base dist 88314972 must not remain; dist must change vs PRE. "
     "Codex exe = npm vendor (has host). Model gpt-6-astra/max/default. Timeout 88 min; WAIT 600sx36. ASCII.\n")
t=hdr+t

reps=[
("$rd     = 'C:\\Users\\Admin\\Documents\\Codex\\k2b_v0_2_9'","$rd     = 'C:\\Users\\Admin\\Documents\\Codex\\k2b_v0_2_10'"),
("$cd     = \"$base\\k2b_v0_2_9\"","$cd     = \"$base\\k2b_v0_2_10\""),
("$tag    = 'k2b029'","$tag    = 'k2b0210'"),
('$prompt = "$rd\\prompt_${tag}_home2.txt"','$prompt = "$rd\\prompt_$tag.txt"'),
('$toolsSnap = "$rd\\tools_snapshot_${tag}_home2.txt"','$toolsSnap = "$rd\\tools_snapshot_$tag.txt"'),
("$botJs  = \"$rd\\bot_box1x_v029.mjs\"","$botJs  = \"$rd\\bot_box1x_v0210.mjs\""),
("$model  = 'gpt-6.1-sol'; $effort = 'max'","$model  = 'gpt-6-astra'; $effort = 'max'"),
("$dist      = \"$cd\\dist\\K2_003P01_K2B_v0.2.9.html\"","$dist      = \"$cd\\dist\\K2_003P01_K2B_v0.2.10.html\""),
("$shots     = \"$cd\\shots_v0_2_9\"","$shots     = \"$cd\\shots_v0_2_10\""),
("$statusF   = \"$cd\\STATUS_K2_003P01_K2B_v0.2.9.md\"","$statusF   = \"$cd\\STATUS_K2_003P01_K2B_v0.2.10.md\""),
("$progF     = \"$cd\\PROGRESS_v029.md\"","$progF     = \"$cd\\PROGRESS_v0210.md\""),
("@(\"$cd\\tools_k2b_v029\\cfg_lock_1C83BC65.ts\", $CFG_LOCK, 'cfg_lock_1C83BC65')","@(\"$cd\\tools_k2b_v0210\\cfg_lock_1C83BC65.ts\", $CFG_LOCK, 'cfg_lock_1C83BC65')"),
("@(\"$cd\\tools_k2b_v029\\cfg_base_460B7249.ts\", $CFG_SHA, 'cfg_base_460B7249')","@(\"$cd\\tools_k2b_v0210\\cfg_base_460B7249.ts\", $CFG_SHA, 'cfg_base_460B7249')"),
("@(\"$cd\\tools\\build_v12.mjs\", 'DD35CB681FE73BE3977A5A6A5F0C7245679997419D408A1D096120B8A70945BA', 'lock_build')","@(\"$cd\\tools\\build_v12.mjs\", '%s', 'lock_build')" % BUILD_SHA),
("@(\"$cd\\tools\\test_v12.mjs\", '837C60FB731960C9C12E5D3781614AEE6458D6843B062EEF06CFF9D5590D8769|2E769890D4D10378ED1A8D0B1554CDECD880E71148366AF55B587DFEA7974F61', 'lock_test_or_v029fix')","@(\"$cd\\tools\\test_v12.mjs\", '%s', 'lock_test')" % TEST_SHA),
("@(\"$cd\\tools_k2b_v029\\acc_v029_base.mjs\", '452707D1D4FED220304D043A7CA672C5B3FE2A4441E1983419F7301DD608D777', 'lock_acc_base')","@(\"$cd\\tools_k2b_v0210\\acc_v0210_base.mjs\", '%s', 'lock_acc_base')" % ACC_BASE),
("@(\"$cd\\tools_k2b_v029\\acc_v029.mjs\", '7A47ECBDA20407D8FEC0C4E6CF70B4D74C79673D147A81644BAA59A604C30D04', 'lock_acc_new')","@(\"$cd\\tools_k2b_v0210\\acc_v0210.mjs\", '%s', 'lock_acc_new')" % ACC_NEW),
("@(\"$rd\\BRIEF_v029.md\", '2952705BEF4806F95D8310C9E706DDF798535071FDEE6B53ECAA4E49C9DB5475', 'lock_brief')","@(\"$rd\\BRIEF_v0210.md\", 'BRIEF_SHA_PLACEHOLDER', 'lock_brief')"),
]
for a,b in reps: rep(a,b)

old_lock=("$lockTxt = 'task=K2_003P01_K2B_v0.2.9 state=running hop=2 stage=k2b029_home2 phase=patch_npmtest_status "
"wrapper_pid=' + $PID + ' pid=' + $PID + ' model=' + $model + ' effort=' + $effort + ' tier=default "
"host=haoyang-home-pc/' + $env:COMPUTERNAME + ' machineId=bf0da956-5960-4ecc-9262-e5ad29506691 "
"note=rerun2_patch_npmtest_status start=' + (Get-Date -Format o) + ' session=pending'")
new_lock=("$lockTxt = 'task=K2_003P01_K2B_v0.2.10 state=running hop=1 stage=k2b0210_home phase=meat_horiz_shots "
"wrapper_pid=' + $PID + ' pid=' + $PID + ' model=' + $model + ' effort=' + $effort + ' tier=default "
"host=haoyang-home-pc/' + $env:COMPUTERNAME + ' machineId=bf0da956-5960-4ecc-9262-e5ad29506691 "
"note=v0210_meat_horiz_shots start=' + (Get-Date -Format o) + ' session=pending'")
rep(old_lock,new_lock)

rep('if ((Get-Item "$rd\\BRIEF_v029.md").Length -gt 8192) { Fin \'FAIL\' \'BRIEF_over_8KB\' 3 }',
    'if ((Get-Item "$rd\\BRIEF_v0210.md").Length -gt 8192) { Fin \'FAIL\' \'BRIEF_over_8KB\' 3 }')
rep("$preDist = ShaOf $dist; L ('PRE dist_v0.2.9=' + $preDist); if ($preDist -ne '88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1') { Fin 'FAIL' ('PRE dist not frozen ' + $preDist) 3 }; if ((ShaOf $cfgPath) -ne $CFG_LOCK) { Fin 'FAIL' 'PRE config not 1C83BC65' 3 }",
    "$preDist = ShaOf $dist; L ('PRE dist_v0.2.10=' + $preDist + ' base_v029=88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1'); if ($preDist -eq 'MISSING') { Fin 'FAIL' 'PRE dist missing' 3 }; if ((ShaOf $cfgPath) -ne $CFG_LOCK) { Fin 'FAIL' 'PRE config not 1C83BC65' 3 }")

# bulk name swaps (order matters)
for a,b in [
 ('acc_v029_base.json','acc_v0210_base.json'),
 ('acc_v029.json','acc_v0210.json'),
 ('bot_v029.json','bot_v0210.json'),
 ('bot_v029_table','bot_v0210_table'),
 ('bot_v029_par1','bot_v0210_par1'),
 ("BOT_TAG = 'bot_v029'","BOT_TAG = 'bot_v0210'"),
 ('PROGRESS_v029.md','PROGRESS_v0210.md'),
 ('cta_attrib_k2b029.md','cta_attrib_k2b0210.md'),
 ('codex_k2b029.log.err','codex_k2b0210.log.err'),
 ('/workspace/_k2b_v029/','/workspace/_k2b_v0210/'),
]:
    t=t.replace(a,b)

rep("$ver = $html.Contains('content=\"K2_003P01_K2B v0.2.9\"') -and $html.Contains('<title>K2_003P01_K2B v0.2.9</title>')",
    "$ver = $html.Contains('content=\"K2_003P01_K2B v0.2.10\"') -and $html.Contains('<title>K2_003P01_K2B v0.2.10</title>')")
rep("foreach ($f in @('K2B029_05a_approach.png','K2B029_05b_roar.png','K2B029_05c_wolf_flee.png','shots_log.json')) { if (Test-Path \"$shots\\$f\") { Remove-Item \"$shots\\$f\" -Force } }",
    "foreach ($f in @('K2B0210_05a_approach.png','K2B0210_05b_roar.png','K2B0210_05c_wolf_flee.png','shots_log.json')) { if (Test-Path \"$shots\\$f\") { Remove-Item \"$shots\\$f\" -Force } }")
rep("if ($tok -and (Test-Path \"$cd\\tools_k2b_v029\\shots_v029.mjs\")) { for ($k = 1; $k -le 2 -and -not $shotsOk; $k++) { $null = Run ('shots' + $k) $node @('tools_k2b_v029\\shots_v029.mjs') 2400; $shotsOk = (Test-Path \"$shots\\K2B029_05a_approach.png\") -and (Test-Path \"$shots\\K2B029_05b_roar.png\") -and (Test-Path \"$shots\\K2B029_05c_wolf_flee.png\") -and (Test-Path \"$shots\\shots_log.json\") } } else { L 'SHOTS skipped (npm test failed or shots_v029.mjs missing)' }",
    "if ($tok -and (Test-Path \"$cd\\tools_k2b_v0210\\shots_v0210.mjs\")) { for ($k = 1; $k -le 2 -and -not $shotsOk; $k++) { $null = Run ('shots' + $k) $node @('tools_k2b_v0210\\shots_v0210.mjs') 2400; $shotsOk = (Test-Path \"$shots\\K2B0210_05a_approach.png\") -and (Test-Path \"$shots\\K2B0210_05b_roar.png\") -and (Test-Path \"$shots\\K2B0210_05c_wolf_flee.png\") -and (Test-Path \"$shots\\shots_log.json\") } } else { L 'SHOTS skipped (npm test failed or shots_v0210.mjs missing)' }")
rep("$null = Run 'acc_base' $node @('tools_k2b_v029\\acc_v029_base.mjs') 1200",
    "$null = Run 'acc_base' $node @('tools_k2b_v0210\\acc_v0210_base.mjs') 1200")
rep("if (Test-Path \"$cd\\tools_k2b_v029\\acc_v029.mjs\") { $null = Run 'acc_new' $node @('tools_k2b_v029\\acc_v029.mjs') 600 } else { L 'ACC_NEW script missing' }",
    "if (Test-Path \"$cd\\tools_k2b_v0210\\acc_v0210.mjs\") { $null = Run 'acc_new' $node @('tools_k2b_v0210\\acc_v0210.mjs') 600 } else { L 'ACC_NEW script missing' }")
rep("$driveNeed = @('K2B029_05a_approach.png','K2B029_05b_roar.png','K2B029_05c_wolf_flee.png','shots_log.json')",
    "$driveNeed = @('K2B0210_05a_approach.png','K2B0210_05b_roar.png','K2B0210_05c_wolf_flee.png','shots_log.json')")
rep("$stTxt = if (Test-Path $statusF) { [IO.File]::ReadAllText($statusF, (New-Object System.Text.UTF8Encoding($false))).TrimStart([char]0xFEFF).ToUpper() } else { '' }; $stOk = $stTxt.Contains('1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA') -and $stTxt.Contains('88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1')",
    "$stTxt = if (Test-Path $statusF) { [IO.File]::ReadAllText($statusF, (New-Object System.Text.UTF8Encoding($false))).TrimStart([char]0xFEFF).ToUpper() } else { '' }; $stOk = $stTxt.Contains('1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA') -and ($sha -ne 'MISSING') -and $stTxt.Contains($sha)")
rep("if ($sha -ne '88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1') { $fail += ('dist_not_frozen_' + $sha) }",
    "if ($sha -eq '88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1') { $fail += 'dist_still_base_v029' }; if ($sha -eq 'MISSING') { $fail += 'dist_missing' }; if ($sha -eq $preDist) { $fail += 'dist_unchanged_no_display_edit' }")
rep("New-Item -ItemType Directory -Force -Path \"$stg\\shots_K2B_v0.2.9\" | Out-Null",
    "New-Item -ItemType Directory -Force -Path \"$stg\\shots_K2B_v0.2.10\" | Out-Null")
rep("AddItem $dist 'K2_003P01_K2B_v0.2.9.html' '/workspace/playable/wos1/K2_003P01_K2B_v0.2.9.html'",
    "AddItem $dist 'K2_003P01_K2B_v0.2.10.html' '/workspace/playable/wos1/K2_003P01_K2B_v0.2.10.html'")
rep("AddItem $statusF 'STATUS_K2B_v0.2.9.md' '/workspace/playable/wos1/STATUS_K2B_v0.2.9.md'",
    "AddItem $statusF 'STATUS_K2B_v0.2.10.md' '/workspace/playable/wos1/STATUS_K2B_v0.2.10.md'")
rep("  AddItem $_.FullName ('shots_K2B_v0.2.9\\' + $r) ('/workspace/playable/wos1/shots_K2B_v0.2.9/' + $r.Replace('\\','/'))",
    "  AddItem $_.FullName ('shots_K2B_v0.2.10\\' + $r) ('/workspace/playable/wos1/shots_K2B_v0.2.10/' + $r.Replace('\\','/'))")
# box_sync foreach leftovers
t=t.replace('tools_k2b_v029\\acc_v029.mjs','tools_k2b_v0210\\acc_v0210.mjs')
t=t.replace('tools_k2b_v029\\shots_v029.mjs','tools_k2b_v0210\\shots_v0210.mjs')
# ensure thief.ts included in box_sync if not
if "thief.ts" not in t.split('box_sync')[-1] if 'box_sync' in t else '':
    t=t.replace("$cd\\tools_k2b_v0210\\shots_v0210.mjs\", $botJs",
                "$cd\\tools_k2b_v0210\\shots_v0210.mjs\", \"$cd\\src\\v12\\thief.ts\", $botJs")

rep("$man = [ordered]@{ task = 'K2_003P01_K2B v0.2.9'; created = (Get-Date -Format o); gate = 'hard_ok'; dist_sha256 = $sha.ToLower(); dist_bytes = $size; config_sha256 = $cfg.ToLower(); zip = 'xfer_k2b029.zip'; files = $items }",
    "$man = [ordered]@{ task = 'K2_003P01_K2B v0.2.10'; created = (Get-Date -Format o); gate = 'hard_ok'; dist_sha256 = $sha.ToLower(); dist_bytes = $size; config_sha256 = $cfg.ToLower(); zip = 'xfer_k2b0210.zip'; files = $items }")
rep("$zp = \"$bs\\xfer_k2b029.zip\"; if (Test-Path $zp) { Remove-Item $zp -Force }",
    "$zp = \"$bs\\xfer_k2b0210.zip\"; if (Test-Path $zp) { Remove-Item $zp -Force }")

# leftover scan
bad=[]
for i,l in enumerate(t.split('\n'),1):
    if any(x in l for x in ['k2b_v0_2_9','tools_k2b_v029','K2B029_','shots_v029','BRIEF_v029','PROGRESS_v029','bot_v029','acc_v029','k2b029','v0.2.9','gpt-6.1-sol']):
        if any(ok in l for ok in ['base_v029','88314972','v0.2.9 LOCKED','comment','HOME2','copied from','v0.2.9, 2 branch','After Codex']):
            # header comments ok-ish; still clean header later
            if 'k2b_v0_2_9' in l or 'Documents\\Codex\\k2b_v0_2_9' in l:
                bad.append((i,l[:120]))
            continue
        bad.append((i,l[:140]))
print('leftover candidates', len(bad))
for i,l in bad[:30]: print(i,l)

t=t.replace('\n','\r\n')
assert all(ord(c)<128 for c in t)
out=OUT/'run_k2b_v0_2_10.ps1'
out.write_bytes(t.encode('ascii'))
body=t.split('$prot = @(')[1].split('\n)')[0]
n=len(re.findall(r'^\s*,?@\(', body, re.M))
print('wrote',out,'bytes',out.stat().st_size,'prot',n)
assert 'gpt-6-astra' in t and 'k2b_v0_2_10' in t and 'dist_unchanged_no_display_edit' in t
assert 'lock_src_13' not in t
print('OK')
