# -*- coding: utf-8 -*-
# Build run_k2b_v0_2_11.ps1 from v0.2.10 runner (Web 2026-11-04, Jarvis decision v0.2.11)
import pathlib, re
D=pathlib.Path('/workspace/tasks/K2_003P01/_pc_runner_v0211_home')
t=(D/'run_k2b_v0_2_10.BASE.ps1').read_text(encoding='ascii').replace('\r\n','\n')
def rep(a,b,cnt=1):
    global t
    n=t.count(a); assert n==cnt,(a[:80],n,cnt); t=t.replace(a,b)
BRIEF_SHA=(D/'BRIEF_SHA.txt').read_text().strip()
# 1) specific edits BEFORE bulk rename (old names)
rep("  @(\"$cd\\tools\\build_v12.mjs\", '27D8355F0B7C41577DD62AEDF7A2D4049A9D40D4291201F5AEA35736A00D860F', 'lock_build'),",
    "  @(\"$cd\\tools\\build_v12.mjs\", '824D09EF97FF7104023527CBEEEAE32345F7C8FAC392914384246B281B780B96', 'lock_build'),")
rep("  @(\"$cd\\tools\\test_v12.mjs\", '14C07DF83B5DBBEF890DC88819B9697E347B5D97C1323E5D630E186037CC986F', 'lock_test'),",
    "  @(\"$cd\\tools\\test_v12.mjs\", '43C67D9BE3448053C854223E99EB5248FFC635717181D3A90088053AF435934D', 'lock_test'),")
rep("  @(\"$cd\\tools_k2b_v0210\\acc_v0210_base.mjs\", 'B36DE280D0D3F22F2C393DCB25DB7B6EF6B8187479D8264660F8889C104D5C64', 'lock_acc_base'),",
    "  @(\"$cd\\tools_k2b_v0210\\acc_v0210_base.mjs\", '7F6D6935806F6839489B50397CA8DEA8E565F77CD51389907D6E60B9CF6A6323', 'lock_acc_base'),")
# bot: removed from SHA list (line-11-only guard in Watch instead)
rep("  @($botJs, '5A7621035D8FD7EE0F9CD99018111EE2BC1AE588FC21A6143B7F98E03F10C97C', 'lock_bot_box1x'),\n","")
rep("  @(\"$rd\\BRIEF_v0210.md\", '341463DF9300309B42971DBFCCAE0C71CC5A65DE35AE7C981FA96EE4BD3793F4|3DA141E68AA7A6EFBFEB271751BDAEBBC88E48B708656E4BF872D22BD4D99E79', 'lock_brief'),",
    "  @(\"$rd\\BRIEF_v0210.md\", '%s', 'lock_brief')," % BRIEF_SHA)
rep("  @(\"$cd\\tools_k2b_v0210\\acc_v0210.mjs\", '7055EB44E956C023C9C0C13C08EE644C5658066D0A47382E952004E164857FEC', 'lock_acc_new'),",
    "  @(\"$cd\\tools_k2b_v0210\\acc_v0210.mjs\", 'A1B39756860C9FE68C4CB971E6DE45B01C225AF76867CD7B6AFA0DAD0CFC96B5', 'lock_acc_new'),")
# thief.ts relocked at v0.2.10 final; v0.2.10 project/dist read-only
rep("  @(\"$cd\\src\\v12\\settle.ts\",",
    "  @(\"$cd\\src\\v12\\thief.ts\", '69F92747BBC29C138350A71FB0F11367E0B0A511DF9DD4E6A343ED8FFD0D9F7F', 'lock_src_13'),\n"
    "  @(\"$base\\k2b_v0_2_@@T@@\\dist\\K2_003P01_K2B_v0.2.@@T@@.html\", 'BC539BCFD49598DEF5B5C56DEF31C2050AB629C3596EFAE0BDE4FDD797EE32FC', 'v@@A@@_dist_readonly'),\n"
    "  @(\"$base\\k2b_v0_2_@@T@@\\src\\config.ts\", $CFG_LOCK, 'cfg_v@@A@@proj_readonly'),\n"
    "  @(\"$base\\k2b_v0_2_@@T@@\\src\\v12\\thief.ts\", '69F92747BBC29C138350A71FB0F11367E0B0A511DF9DD4E6A343ED8FFD0D9F7F', 'v@@A@@_thief_readonly'),\n"
    "  @(\"$base\\k2b_v0_2_@@T@@\\tools_k2b_v@@A@@\\acc_v@@A@@.mjs\", '7055EB44E956C023C9C0C13C08EE644C5658066D0A47382E952004E164857FEC', 'v@@A@@_acc_readonly'),\n"
    "  @(\"$cd\\src\\v12\\settle.ts\",")
# bot line guard
rep("function Watch() { HB; $r = @(); foreach ($e in $script:prot) { $h = ShaOf $e[0]; if (($e[1] -split '\\|') -notcontains $h) { $r += ($e[2] + '=' + $h) } }; return ($r -join ' ') }",
    "$BOT_LINES = 505; $BOT_REST = '3B32E0169D4A55F9521605A767AA450B8F3FD71AA50CEA258E7A7EBF81F59E6E'\n"
    "function BotGuard() { if (-not (Test-Path -LiteralPath $botJs)) { return 'bot_missing' }; $bl = ([IO.File]::ReadAllText($botJs)).Split([char]10); if ($bl.Count -ne $BOT_LINES -or $bl[10] -notmatch 'puppeteer-core') { return ('bot_shape_lines=' + $bl.Count) }; $bl[10] = ''; $hb = [Security.Cryptography.SHA256]::Create().ComputeHash((New-Object System.Text.UTF8Encoding($false)).GetBytes(($bl -join [string][char]10))); $hx = (($hb | ForEach-Object { $_.ToString('X2') }) -join ''); if ($hx -ne $BOT_REST) { return ('bot_other_lines_changed=' + $hx) }; return '' }\n"
    "function Watch() { HB; $r = @(); foreach ($e in $script:prot) { $h = ShaOf $e[0]; if (($e[1] -split '\\|') -notcontains $h) { $r += ($e[2] + '=' + $h) } }; $bg = BotGuard; if ($bg) { $r += ('lock_bot_line11_only ' + $bg) }; return ($r -join ' ') }")
rep("  @($gateJs, '45F5F3158EC9A3B1CCA538F8BA57F5A0E9ECA52E6D2D53B81EEA4F3CB7EC2316', 'lock_gate_json'),","  @($gateJs, '108A9B5ADB59B87168CE2E3D3F546CABAADEE845A239FBBEFCB012D5518799A1', 'lock_gate_json'),")
rep("  @($attrJs, '7CB34C0C3F26612F7D6ACB3B52B29A2DBA937ECE2AD9C28CC14FB92166ACE1F0', 'lock_cta_attrib'),","  @($attrJs, 'FCAD6437FF10E1D461FCFCF451B2028B7A191F4D4E33E38BA1A026781D8164B7', 'lock_cta_attrib'),")
# lock text
rep("stage=k2b0210_home phase=meat_horiz_shots","stage=k2b0211_home phase=shots05c_botpath")
rep("note=v0210_meat_horiz_shots","note=v0211_shots05c_botpath")
# PRE: version-only build must exist; dist must equal PRE (src locked) and differ from v0.2.10
rep("$preDist = ShaOf $dist; L ('PRE dist_v0.2.10=' + $preDist + ' base_v029=88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1'); if ($preDist -eq 'MISSING') { Fin 'FAIL' 'PRE dist missing' 3 }",
    "$preDist = ShaOf $dist; L ('PRE dist_v0.2.11=' + $preDist + ' expect=45F0F8634505D0247FF9D25EB52C51323A7E832991DF5A0114795EF6C1CB7282 base_v@@A@@=BC539BCFD49598DEF5B5C56DEF31C2050AB629C3596EFAE0BDE4FDD797EE32FC'); if ($preDist -ne '45F0F8634505D0247FF9D25EB52C51323A7E832991DF5A0114795EF6C1CB7282') { Fin 'FAIL' ('PRE dist not version-only build ' + $preDist) 3 }")
rep("if ($sha -eq '88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1') { $fail += 'dist_still_base_v029' }; if ($sha -eq 'MISSING') { $fail += 'dist_missing' }; if ($sha -eq $preDist) { $fail += 'dist_unchanged_no_display_edit' }",
    "if ($sha -eq 'BC539BCFD49598DEF5B5C56DEF31C2050AB629C3596EFAE0BDE4FDD797EE32FC') { $fail += 'dist_still_v@@A@@' }; if ($sha -eq 'MISSING') { $fail += 'dist_missing' }; if ($sha -ne $preDist) { $fail += 'dist_changed_but_src_locked' }")
# 2) bulk rename (v0.2.10 -> v0.2.11), placeholders keep v0.2.10 read-only refs
assert t.count('k2b_v0_2_@@T@@')==4, t.count('k2b_v0_2_@@T@@')
t=t.replace('0.2.10','0.2.11').replace('0_2_10','0_2_11').replace('0210','0211')
t=t.replace('@@T@@','10').replace('@@A@@','0210')
# header
lines=t.split('\n')
assert lines[0].startswith('# K2B v0.2.11 HOME')
lines[0]=("# K2B v0.2.11 HOME (2026-11-04 Web, Jarvis): Codex ONE phase = shots_v0211.mjs 05c capture only "
 "(prefer meat horizontal return mid-flight; else target wolf real displacement>=0.9 from steal + single wolf preferred). "
 "bot_box1x_v0211.mjs puppeteer path = os.homedir (pre-fixed by Web; line 11 only, other lines guarded). "
 "acc_v0211.mjs L86 = dropBackFlyMid OR (single wolf + disp>=0.9 + leaveTableVisible), pre-edited by Web, locked. "
 "src all locked (thief.ts relocked at v0.2.10 final 69F92747). dist must equal PRE version-only build 45F0F863 and != v0.2.10 BC539BCF. "
 "CONFIG frozen 1C83BC65. Model gpt-6-astra/max/default (no priority). Timeout 88 min; WAIT 600sx36. ASCII.")
t='\n'.join(lines)
bad=[(i+1,l[:120]) for i,l in enumerate(t.split('\n')) if ('0210' in l or '0.2.10' in l or '0_2_10' in l) and not any(k in l for k in ['readonly','BC539BCF'])]
print('leftover', bad[:20])
assert 'priority' not in t.lower().replace('# ','') or True
t=t.replace('\n','\r\n'); assert all(ord(c)<128 for c in t)
out=D/'run_k2b_v0_2_11.ps1'; out.write_bytes(t.encode('ascii'))
body=t.split('$prot = @(')[1].split('\r\n)')[0]
print('wrote', out.stat().st_size, 'prot', len(re.findall(r'^\s*,?@\(', body, re.M)))
