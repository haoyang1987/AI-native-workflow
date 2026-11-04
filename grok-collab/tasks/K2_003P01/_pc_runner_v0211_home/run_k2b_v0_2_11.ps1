# K2B v0.2.11 HOME (2026-11-04 Web, Jarvis): Codex ONE phase = shots_v0211.mjs 05c capture only (prefer meat horizontal return mid-flight; else target wolf real displacement>=0.9 from steal + single wolf preferred). bot_box1x_v0211.mjs puppeteer path = os.homedir (pre-fixed by Web; line 11 only, other lines guarded). acc_v0211.mjs L86 = dropBackFlyMid OR (single wolf + disp>=0.9 + leaveTableVisible), pre-edited by Web, locked. src all locked (thief.ts relocked at v0.2.10 final 69F92747). dist must equal PRE version-only build 45F0F863 and != v0.2.10 BC539BCF. CONFIG frozen 1C83BC65. Model gpt-6-astra/max/default (no priority). Timeout 88 min; WAIT 600sx36. ASCII.
# HOME2 rerun (2026-11-04 Web, Jarvis decision): Codex phase = only fix npm test (tools\test_v12.mjs version string v0.2.6->v0.2.9, exact-replacement SHA allowed) + write STATUS. No game code change; dist must stay 88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1; CONFIG frozen 1C83BC65. Full protected list restored from company PC (68 = 67 company + v0.2.1 dist). Codex exe = npm vendor codex.exe (has codex-code-mode-host.exe; .sandbox-bin lacked it -> r1 of prev run could not run tools). Timeout 88 min.
# HOME PC (Haoyang) adaptation 2026-11-04 Web: paths Admnistr->Admin (company user dir -> home user dir), runner dir Documents\Codex\k2b_v0_2_9, protected list pruned to files present on home PC, puppeteer path hashes recomputed, BOM gate selftest added. Gates otherwise identical to company PC.
# K2_003P01_K2B v0.2.9 05c shot-retiming Codex runner (2026-11-04 UTC+8, Web; copied from run_k2b_v0_2_6.ps1 + src/acc locks + lock heartbeat). ASCII only.
# AGENTS 6.1 (2026-10-30 15:28): one Codex phase only (display layer + build + acc + write shots script), ~90 min; no wait/sleep in session.
# Tier: gpt-6.1-sol / reasoning_effort=max / service_tier=default (no priority). Header mismatch -> kill + FAIL (no downgrade). Effort missing in models_cache -> FAIL before start.
# Capacity (Codex ERROR: lines only) -> same tier retry every 600s, max 36. RUNNING.lock in runner dir + project dir, removed on every EXIT.
# After Codex: npm test -> runner runs shots_v029.mjs -> acc_base (locked) -> acc_new -> bot PAR=1 serial (v0.2.9, 2 branches x 5) -> control bot v0.2.4 PAR=1 -> CTA attribution -> gate -> box_sync zip+manifest -> EXIT_k2b029.flag
$env:PATH = 'C:\Program Files\nodejs;C:\Users\Admin\AppData\Roaming\npm;' + $env:PATH
$base   = 'C:\Users\Admin\playable_k2'
$rd     = 'C:\Users\Admin\Documents\Codex\k2b_v0_2_11'
$cd     = "$base\k2b_v0_2_11"
$p02    = "$base\k2b_v0_2"
$tag    = 'k2b0211'
$log    = "$rd\codex_$tag.log"
$rlog   = "$rd\codex_$tag.runner.log"
$err    = "$rd\codex_$tag.log.err"
$flag   = "$rd\EXIT_$tag.flag"
$prompt = "$rd\prompt_$tag.txt"
$gateJs = "$rd\gate_json_$tag.cjs"
$attrJs = "$rd\cta_attrib_$tag.cjs"
$botJs  = "$rd\bot_box1x_v0211.mjs"
$toolsSnap = "$rd\tools_snapshot_$tag.txt"
$locks  = @("$rd\RUNNING.lock", "$cd\RUNNING.lock")
$exe    = 'C:\Users\Admin\AppData\Roaming\npm\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin\codex.exe'
$model  = 'gpt-6-astra'; $effort = 'max'
$CFG_SHA  = '460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560'
$CFG_LOCK = '1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA'
$CFG0_SHA = '3A94B0BEC06D0B551C89F5084B370A28717B05F7B0B72ED7482EE453B73D7622'
$V01  = '42164EA58EA0D9BE3760E0436AFDD8E72D56DCAA85F86736AEF07F3CB4A36F9C'
$V011 = '725D507A20309C9F3A05D751193FC6040E913CB41952814D7CD808DBE0B29985'
$V011R1='6FC2E7668B7ED6884D2E9C36B61A548F097489971A7B9B62E3CB1D86880B05D4'
$V012 = '2E8D8871FD893E542D5E5842E47BCA79FE038BAD8AA76FE73EC2ACB46470E75E'
$V013 = '2DFFCA7D43D80C7FA5BE8D183EC06F7D0DF17BD245D928AD49EC4CF95E41363B'
$V014 = '4CD85F56154DD2998513FB7BB49BA57E89CF309E19171C36CDECE02F6CFF88E7'
$V02  = 'E9EBDE83231675B2EC59914114F72BB6458832EAF91FF5B84F245A58E2FDE947'
$V022 = '4DD97E27A5564A35B3738E5DCB94ACDA3BFD8D2572940080B262DD6956EEB1C9'
$V023 = '66CECCC82E10D035938D843DB742731CCBBEFAC0D7B983FE8B991956103ECFD9'
$V024 = '64D5ECCA2FC39CE1B38806F303670F9650289527C9176FF9A9704FFD9713B5CC'
$V024DIST = "$base\k2b_v0_2_4\dist\K2_003P01_K2B_v0.2.4.html"
$cfgPath = "$cd\src\config.ts"
$prot = @(
  @("$cd\src\config.ts", $CFG_LOCK, 'cfg_lock_project'),
  @("$cd\tools_k2b_v0211\cfg_lock_1C83BC65.ts", $CFG_LOCK, 'cfg_lock_1C83BC65'),
  @("$cd\tools_k2b_v0211\cfg_base_460B7249.ts", $CFG_SHA, 'cfg_base_460B7249'),
  @($V024DIST, $V024, 'v024'),
  @("$cd\tools\build_v12.mjs", '824D09EF97FF7104023527CBEEEAE32345F7C8FAC392914384246B281B780B96', 'lock_build'),
  @("$cd\tools\test_v12.mjs", '43C67D9BE3448053C854223E99EB5248FFC635717181D3A90088053AF435934D', 'lock_test'),
  @("$cd\tools\runtime_v12.mjs", 'BE2CA08A73F25F17D70674D61C66945CC4DC22F421788169A9F7C709206C8A2E', 'lock_runtime'),
  @("$cd\tools\three_inline.mjs", '12BB6CA13CBD2C8315CE10FD4F453C9D51FC73A0422CDF0AB18923B7252540D7', 'lock_three_inline'),
  @("$cd\tools_k2b_v0211\acc_v0211_base.mjs", '7F6D6935806F6839489B50397CA8DEA8E565F77CD51389907D6E60B9CF6A6323', 'lock_acc_base'),
  @($gateJs, '108A9B5ADB59B87168CE2E3D3F546CABAADEE845A239FBBEFCB012D5518799A1', 'lock_gate_json'),
  @($attrJs, 'FCAD6437FF10E1D461FCFCF451B2028B7A191F4D4E33E38BA1A026781D8164B7', 'lock_cta_attrib'),
  @("$rd\BRIEF_v0211.md", '20F05FE6D22CFD9686446AE4C09A2C5F439A53F4004F828F635FBC1DB32F8562', 'lock_brief'),
  @("$cd\refs_v0_2_2\K2_003P01_K2B_v0.2_rules_spec.html", 'C68F63140697F299D1FA0F9B2F15A8C6F0A17F347638636EC974F053F2DE9A00', 'ref_spec'),
  @("$cd\refs_v0_2_2\K2_003P01_K2B_v0.2_layout_global.png", 'AAFF4BC87BD648D4FF9E36B999A4E3CB9B17378563D3BB5D568384D6511EE250', 'ref_global'),
  @("$cd\refs_v0_2_5\BAD_v024_05a_approach.png", 'A6A0F215B4A19FC01939E2964125D9141BB09EE4B468CEECCE1B60784969CA5F', 'ref25_BAD_v024_05a_approach'),
  @("$cd\refs_v0_2_5\BAD_v024_05b_roar.png", 'AC6B98C5B2C1F92D538719FA1FC7DA7CC125F6AC3CD13BD8FDAC1AE85D003B26', 'ref25_BAD_v024_05b_roar'),
  @("$cd\refs_v0_2_5\BAD_v024_05c_wolf_flee.png", 'E6823E3C7F009F69ED6F2AA4AC7EDB4A5DBAB1D8AF9BDCA4279B807B7219BB9C', 'ref25_BAD_v024_05c_wolf_flee'),
  @("$cd\tools_k2b_v0211\acc_v0211.mjs", 'A1B39756860C9FE68C4CB971E6DE45B01C225AF76867CD7B6AFA0DAD0CFC96B5', 'lock_acc_new'),
  @("$base\k2b_v0_2_7\src\config.ts", $CFG_LOCK, 'cfg_v027proj_readonly'),
  @("$base\k2b_v0_2_7\dist\K2_003P01_K2B_v0.2.7.html", '562CB19E3B10EBCA97E5AD587F2BC9F12DD5BB9951165046696B0D5A4D6B8072', 'v027'),
  @("$base\k2b_v0_2_7\tools_k2b_v027\acc_v027.mjs", '3B1FDE9B4E0BF4A2C77C27576DCEF1F562DE1DFCEC701EA50ADF448DA17C4280', 'v027_acc_new_readonly'),
  @("$base\k2b_v0_2_7\tools_k2b_v027\acc_v027_base.mjs", 'F9B5BF515F77F8222EB33533BF03BE92FBCF37A46C6F28B1340A0EE9BFD64E70', 'v027_acc_base_readonly'),
  @("$cd\src\config.ts", '1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA', 'lock_src_0'),
  @("$cd\src\smoud-three.ts", '7EDCCA4826C1E08D6B458C052AB70300880770EA2E00E63DADA8BFB1F0075CA1', 'lock_src_1'),
  @("$cd\src\v12\actors.ts", '036ECA15ECFF5404D08C0CC394957F8B5B63CF15A64C78390B182F05F00C9A7D', 'lock_src_2'),
  @("$cd\src\v12\art.ts", 'CE5DEF7D6A12FDFBCDCD2899F7867DAD7581E52F698AEE08C66815E560E0CBBD', 'lock_src_3'),
  @("$cd\src\v12\chain.ts", 'B831942CD15F84D41CC8A9CDA879C44E4008AF00A27F06D869F66E922F2B8A86', 'lock_src_4'),
  @("$cd\src\v12\globals.d.ts", '4BA7D130C4B677914F215996861A1E39BD4058A9CF432FCCC95CF573358CDF11', 'lock_src_5'),
  @("$cd\src\v12\hud.ts", '71B9C9CD0409F5F674A718B89DA425B4FD443C072AEAC3E50573A349C94D9217', 'lock_src_6'),
  @("$cd\src\v12\logic.ts", '2EDFAFC221AE81D290A19706C4EB89D9661AA9CFF64D1782AF491E6ADA779B1C', 'lock_src_7'),
  @("$cd\src\v12\main.ts", 'D7D3A9F36A0D276F43116D68B547E9FC9F48A3D2238F603BF66A20732564BB08', 'lock_src_8'),
  @("$cd\src\v12\modules.json", '4FAA50EA9EB434176AED69A9358F0A727D48A3F6FA9F9C74AF12C05F5C50DF8A', 'lock_src_9'),
  @("$cd\src\v12\scene.ts", '7010B8248BA470A8588D064D9F952A1D06A9FC024A84929CEC0C2C044400E609', 'lock_src_10'),
  @("$cd\src\v12\thief.ts", '69F92747BBC29C138350A71FB0F11367E0B0A511DF9DD4E6A343ED8FFD0D9F7F', 'lock_src_13'),
  @("$base\k2b_v0_2_10\dist\K2_003P01_K2B_v0.2.10.html", 'BC539BCFD49598DEF5B5C56DEF31C2050AB629C3596EFAE0BDE4FDD797EE32FC', 'v0210_dist_readonly'),
  @("$base\k2b_v0_2_10\src\config.ts", $CFG_LOCK, 'cfg_v0210proj_readonly'),
  @("$base\k2b_v0_2_10\src\v12\thief.ts", '69F92747BBC29C138350A71FB0F11367E0B0A511DF9DD4E6A343ED8FFD0D9F7F', 'v0210_thief_readonly'),
  @("$base\k2b_v0_2_10\tools_k2b_v0210\acc_v0210.mjs", '7055EB44E956C023C9C0C13C08EE644C5658066D0A47382E952004E164857FEC', 'v0210_acc_readonly'),
  @("$cd\src\v12\settle.ts", '5746880DCF34D7C28334DB4EF661F923EE6E4053DB6AB4A09E3F7454F70F2932', 'lock_src_11'),
  @("$cd\src\v12\styles.css", 'CFA67678B912134C8E7D2B4CD4A86DABCC777DFE8B509E0EC3E6E59F15B18377', 'lock_src_12'),
  @("$cd\src\v12\upgrade_view.ts", '1B7C356782219BF6E76F7616FCCB2989CD4466057A74DC83BF268033203D5ECA', 'lock_src_14')
  ,@("$base\k2b_v0_2_4\src\config.ts", '1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA', 'cfg_v024proj_readonly')
  ,@("C:\Users\Admin\Documents\Codex\k2b_v0_2_4\box_sync\xfer_k2b024.zip", '852F66B2146CB57F7118DD48DF68113BF312DD734C6171DEB5ADC246A07DB5A9', 'v024_zip')
  ,@("$base\k2b_v0_2_4\tools_k2b_v024\acc_v024_base.mjs", '32A5824974CE4A78C42412D86550F9F2AA7C95289AE7D0E6FD6B168400737D8A', 'v024_acc_base')
  ,@("$base\k2b_v0_2_3\src\config.ts", '1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA', 'cfg_v023proj_readonly')
  ,@("$base\k2b_v0_2_3\dist\K2_003P01_K2B_v0.2.3.html", '66CECCC82E10D035938D843DB742731CCBBEFAC0D7B983FE8B991956103ECFD9', 'v023')
  ,@("C:\Users\Admin\Documents\Codex\k2b_v0_2_3\box_sync\xfer_k2b023.zip", 'EE52D6BE416D1EC4988E97783F7AADC98D32C51E79BD791BD8232C0C636DDF19', 'v023_zip')
  ,@("$base\k2b_v0_2_3\tools_k2b_v023\acc_v023_base.mjs", '07A8A7B8E3751385E378E3FE592DABB3D4C7BFB59B4C93EFE3232468900D71CE', 'v023_acc_base')
  ,@("$base\k2b_v0_2\src\config.ts", '460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560', 'cfg_v02proj')
  ,@("$base\k2b_v0_2_1\src\config.ts", '460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560', 'cfg_v021proj_readonly')
  ,@("$base\k2b_v0_2_2\src\config.ts", '1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA', 'cfg_v022proj_readonly')
  ,@("$base\k2b_v0_1_4\src\config.ts", '3A94B0BEC06D0B551C89F5084B370A28717B05F7B0B72ED7482EE453B73D7622', 'cfg_v014proj')
  ,@("$base\k2b_v0_1_3\src\config.ts", '3A94B0BEC06D0B551C89F5084B370A28717B05F7B0B72ED7482EE453B73D7622', 'cfg_v013proj')
  ,@("C:\Users\Admin\Documents\Codex\k2b_v0_2\cfg_base_3A94B0BE.ts", '3A94B0BEC06D0B551C89F5084B370A28717B05F7B0B72ED7482EE453B73D7622', 'cfg_base_rd02')
  ,@("$base\k2b_v0_2\dist\K2_003P01_K2B_v0.2.html", 'E9EBDE83231675B2EC59914114F72BB6458832EAF91FF5B84F245A58E2FDE947', 'v02')
  ,@("$base\k2b_v0_2_2\dist\K2_003P01_K2B_v0.2.2.html", '4DD97E27A5564A35B3738E5DCB94ACDA3BFD8D2572940080B262DD6956EEB1C9', 'v022')
  ,@("C:\Users\Admin\Documents\Codex\k2b_v0_2\box_sync\xfer_k2b02.zip", '871A38C58CB69EF6027F94D974033EFD7E13AC75D805F6168F2DCE5F6113D426', 'v02_zip')
  ,@("$base\k2b_v0_1\dist\K2_003P01_K2B_v0.1.html", '42164EA58EA0D9BE3760E0436AFDD8E72D56DCAA85F86736AEF07F3CB4A36F9C', 'v01')
  ,@("$base\k2b_v0_1_1\dist\K2_003P01_K2B_v0.1.1.html", '725D507A20309C9F3A05D751193FC6040E913CB41952814D7CD808DBE0B29985', 'v011')
  ,@("$base\k2b_v0_1_1\_keep_r1\K2_003P01_K2B_v0.1.1.html", '6FC2E7668B7ED6884D2E9C36B61A548F097489971A7B9B62E3CB1D86880B05D4', 'v011_r1')
  ,@("$base\k2b_v0_1_2\dist\K2_003P01_K2B_v0.1.2.html", '2E8D8871FD893E542D5E5842E47BCA79FE038BAD8AA76FE73EC2ACB46470E75E', 'v012')
  ,@("$base\k2b_v0_1_3\dist\K2_003P01_K2B_v0.1.3.html", '2DFFCA7D43D80C7FA5BE8D183EC06F7D0DF17BD245D928AD49EC4CF95E41363B', 'v013')
  ,@("$base\k2b_v0_1_4\dist\K2_003P01_K2B_v0.1.4.html", '4CD85F56154DD2998513FB7BB49BA57E89CF309E19171C36CDECE02F6CFF88E7', 'v014')
  ,@("$base\_bak_k2b_v0_1_1_dist_20261028\K2_003P01_K2B_v0.1.1.html", '725D507A20309C9F3A05D751193FC6040E913CB41952814D7CD808DBE0B29985', 'bak_v011')
  ,@("$base\_bak_k2b_v0_1_2_dist_20261028\K2_003P01_K2B_v0.1.2.html", '2E8D8871FD893E542D5E5842E47BCA79FE038BAD8AA76FE73EC2ACB46470E75E', 'bak_v012')
  ,@("$base\_bak_k2b_v0_1_3_dist_20261029\K2_003P01_K2B_v0.1.3.html", '2DFFCA7D43D80C7FA5BE8D183EC06F7D0DF17BD245D928AD49EC4CF95E41363B', 'bak_v013')
  ,@("$base\k2b_v0_2_5\src\config.ts", '1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA', 'cfg_v025proj_readonly')
  ,@("$base\k2b_v0_2_5\dist\K2_003P01_K2B_v0.2.5.html", 'EDA6A3AB769207953296262CA1A500A29FBF2AFFCC265156E73DCCC447C4B993', 'v025')
  ,@("$base\k2b_v0_2_6\src\config.ts", '1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA', 'cfg_v026proj_readonly')
  ,@("$base\k2b_v0_2_6\dist\K2_003P01_K2B_v0.2.6.html", 'C9BFAD57AD0D2D9887679F8FE0E011155C9CCB975D034709093238F6746E6F10', 'v026')
  ,@("$base\k2b_v0_2_1\dist\K2_003P01_K2B_v0.2.1.html", 'C0649925B343BE55FD095DB5E674E9FEB94410EE80535B637EF483F79E22D310', 'v021_dist_acc41')
)
$dist      = "$cd\dist\K2_003P01_K2B_v0.2.11.html"
$shots     = "$cd\shots_v0_2_11"
$statusF   = "$cd\STATUS_K2_003P01_K2B_v0.2.11.md"
$progF     = "$cd\PROGRESS_v0211.md"
$maxCap = 36; $waitSec = 600; $timeoutMin = 88; $maxEarly = 3; $maxMaxOut = 6; $maxMid = 2; $maxBytes = 2000000
$ascii  = New-Object System.Text.ASCIIEncoding
function L([string]$s) { [IO.File]::AppendAllText($rlog, $s + "`r`n", $ascii) }
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash } else { 'MISSING' } }
function KillTree([int]$id) { Get-CimInstance Win32_Process -Filter "ParentProcessId=$id" | ForEach-Object { KillTree $_.ProcessId }; Stop-Process -Id $id -Force -ErrorAction SilentlyContinue }
function Fin([string]$kind, [string]$why, [int]$code) { $s = 'EXIT ' + $kind + ' ' + $why + ' ' + (Get-Date -Format o); L $s; [IO.File]::WriteAllText($flag, $s + "`r`n", $ascii); foreach ($lk in $script:locks) { if (Test-Path $lk) { Remove-Item $lk -Force -ErrorAction SilentlyContinue } }; L ('LOCK removed ' + ($script:locks -join ',')); exit $code }
$script:hbT = Get-Date; $script:lockCur = ''
function HB() { if ($script:lockCur -and ((Get-Date) - $script:hbT).TotalSeconds -ge 600) { $script:hbT = Get-Date; foreach ($lk in $script:locks) { if (Test-Path $lk) { [IO.File]::WriteAllText($lk, $script:lockCur + ' heartbeat=' + (Get-Date -Format o) + "`r`n", $ascii) } } } }
$BOT_LINES = 505; $BOT_REST = '3B32E0169D4A55F9521605A767AA450B8F3FD71AA50CEA258E7A7EBF81F59E6E'
function BotGuard() { if (-not (Test-Path -LiteralPath $botJs)) { return 'bot_missing' }; $bl = ([IO.File]::ReadAllText($botJs)).Split([char]10); if ($bl.Count -ne $BOT_LINES -or $bl[10] -notmatch 'puppeteer-core') { return ('bot_shape_lines=' + $bl.Count) }; $bl[10] = ''; $hb = [Security.Cryptography.SHA256]::Create().ComputeHash((New-Object System.Text.UTF8Encoding($false)).GetBytes(($bl -join [string][char]10))); $hx = (($hb | ForEach-Object { $_.ToString('X2') }) -join ''); if ($hx -ne $BOT_REST) { return ('bot_other_lines_changed=' + $hx) }; return '' }
function Watch() { HB; $r = @(); foreach ($e in $script:prot) { $h = ShaOf $e[0]; if (($e[1] -split '\|') -notcontains $h) { $r += ($e[2] + '=' + $h) } }; $bg = BotGuard; if ($bg) { $r += ('lock_bot_line11_only ' + $bg) }; return ($r -join ' ') }
function ReadShared([string]$p) {
  $fs = New-Object IO.FileStream($p, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite)
  $bytes = New-Object byte[] $fs.Length; $null = $fs.Read($bytes, 0, $bytes.Length); $fs.Close(); return ,$bytes
}
function WaitWatch([int]$sec, [string]$why) {
  L ('WAIT ' + $sec + 's ' + $why + ' ' + (Get-Date -Format o))
  for ($s = 0; $s -lt $sec; $s += 15) { Start-Sleep -Seconds 15; $wd = Watch; if ($wd) { Fin 'FAIL' ('WATCHDOG during wait ' + $wd) 7 } }
}
function Run([string]$name, [string]$file, [string[]]$argv, [int]$tmo) {
  $o = "$rd\gate_$name.out.txt"; $e = "$rd\gate_$name.err.txt"
  $p = Start-Process -FilePath $file -ArgumentList $argv -WorkingDirectory $cd -WindowStyle Hidden -PassThru -RedirectStandardOutput $o -RedirectStandardError $e
  $null = $p.Handle
  $t0 = Get-Date
  while (-not $p.HasExited) { $null = $p.WaitForExit(15000); $wd = Watch; if ($wd) { KillTree $p.Id; Fin 'FAIL' ('WATCHDOG during gate ' + $name + ' ' + $wd) 7 }; if (((Get-Date) - $t0).TotalSeconds -gt $tmo) { KillTree $p.Id; L ('GATE_RUN ' + $name + ' TIMEOUT ' + $tmo + 's'); return -999 } }
  $p.WaitForExit(); L ('GATE_RUN ' + $name + ' exit=' + $p.ExitCode + ' sec=' + [int]((Get-Date) - $t0).TotalSeconds); return $p.ExitCode
}
function ToolsSha() { (Get-ChildItem "$cd\tools\*" -File | Where-Object { $_.Name -ne 'test_v12.mjs' } | Sort-Object Name | ForEach-Object { $_.Name + '=' + (Get-FileHash $_.FullName).Hash }) -join ';' }

# ---- init ----
foreach ($lk in $locks) { if (Test-Path $lk) { $old = Get-Content -Raw $lk; $op = [regex]::Match($old, 'wrapper_pid=(\d+)').Groups[1].Value; if ($op -and (Get-Process -Id ([int]$op) -ErrorAction SilentlyContinue)) { Write-Output ('LOCKED by live wrapper ' + $op + ' (' + $lk + ') -> not starting a second run'); exit 9 } else { Write-Output ('LOCKED stale (' + $lk + '): ' + $old.Trim() + ' -> not starting; remove lock manually after checking'); exit 9 } } }
$lockTxt = 'task=K2_003P01_K2B_v0.2.11 state=running hop=1 stage=k2b0211_home phase=shots05c_botpath wrapper_pid=' + $PID + ' pid=' + $PID + ' model=' + $model + ' effort=' + $effort + ' tier=default host=haoyang-home-pc/' + $env:COMPUTERNAME + ' machineId=bf0da956-5960-4ecc-9262-e5ad29506691 note=v0211_shots05c_botpath start=' + (Get-Date -Format o) + ' session=pending'
$script:lockCur = $lockTxt; foreach ($lk in $locks) { [IO.File]::WriteAllText($lk, $lockTxt + ' heartbeat=' + (Get-Date -Format o) + "`r`n", $ascii) }
if (Test-Path $flag) { $i = 1; while (Test-Path "$rd\prev_EXIT_$tag.$i.flag") { $i++ }; Move-Item $flag "$rd\prev_EXIT_$tag.$i.flag" }
if (Test-Path $rlog) { $i = 1; while (Test-Path "$rd\codex_$tag.runner.run$i.log") { $i++ }; Move-Item $rlog "$rd\codex_$tag.runner.run$i.log"; if (Test-Path $err) { Move-Item $err "$rd\codex_$tag.log.run$i.err" } }
if (-not (Test-Path $log)) { [IO.File]::WriteAllText($log, '', $ascii) }
[IO.File]::WriteAllText($rlog, '', $ascii); if (-not (Test-Path $err)) { [IO.File]::WriteAllText($err, '', $ascii) }
$PID | Set-Content -Encoding ascii "$rd\codex_${tag}_wrapper.pid"
L ('START ' + (Get-Date -Format o) + ' wrapper_pid=' + $PID + ' model=' + $model + ' effort=' + $effort + ' tier=default project=' + $cd)
L ('LOCK written ' + ($locks -join ','))
if (-not (Test-Path $cd)) { Fin 'FAIL' ('project_missing ' + $cd) 3 }
$w0 = Watch; if ($w0) { Fin 'FAIL' ('precheck_sha_mismatch ' + $w0) 3 }
if (-not (Test-Path $prompt)) { Fin 'FAIL' 'prompt_missing' 3 }
if ((Get-Item "$rd\BRIEF_v0211.md").Length -gt 8192) { Fin 'FAIL' 'BRIEF_over_8KB' 3 }
$probe = & node -e "const j=JSON.parse(require('fs').readFileSync(process.env.USERPROFILE+'/.codex/models_cache.json','utf8'));const m=j.models.find(x=>x.slug==='$model');process.stdout.write(m&&(m.supported_reasoning_levels||[]).some(x=>x.effort==='$effort')?'OK':'MISSING levels='+(m?(m.supported_reasoning_levels||[]).map(x=>x.effort).join('/'):'no_model'))" 2>&1 | Out-String
if ($probe.Trim() -ne 'OK') { Fin 'FAIL' ('MODEL_UNAVAILABLE ' + $model + '/' + $effort + ' not in models_cache (no downgrade, not started) ' + $probe.Trim()) 5 }
$preDist = ShaOf $dist; L ('PRE dist_v0.2.11=' + $preDist + ' expect=45F0F8634505D0247FF9D25EB52C51323A7E832991DF5A0114795EF6C1CB7282 base_v0210=BC539BCFD49598DEF5B5C56DEF31C2050AB629C3596EFAE0BDE4FDD797EE32FC'); if ($preDist -ne '45F0F8634505D0247FF9D25EB52C51323A7E832991DF5A0114795EF6C1CB7282') { Fin 'FAIL' ('PRE dist not version-only build ' + $preDist) 3 }; if ((ShaOf $cfgPath) -ne $CFG_LOCK) { Fin 'FAIL' 'PRE config not 1C83BC65' 3 }
if (-not (Test-Path $toolsSnap)) { [IO.File]::WriteAllText($toolsSnap, (ToolsSha), $ascii) }
$tools0 = [IO.File]::ReadAllText($toolsSnap); L ('PRE tools_snapshot=' + $tools0)
# ---- BOM gate selftest (utf-8-sig+strip; BOM+FAIL must judge FAIL) - no Codex unless PASS ----
$stDir = "$rd\_gate_selftest"; if (Test-Path $stDir) { Remove-Item $stDir -Recurse -Force }; New-Item -ItemType Directory -Force -Path $stDir | Out-Null
$utf8bom = New-Object System.Text.UTF8Encoding($true)
$botOk5 = '{"par":1,"runs":[' + ((1..5 | ForEach-Object { '{"branch":"guard","reachedCta":true,"d2ToSettle":true,"configOk":true,"ctaSec":100},{"branch":"cutter","reachedCta":true,"d2ToSettle":true,"configOk":true,"ctaSec":100}' }) -join ',') + ']}'
[IO.File]::WriteAllText("$stDir\acc_v0211_base.json", '{"pass":false,"total":41,"passed":40,"failed":["x"]}', $utf8bom)
[IO.File]::WriteAllText("$stDir\acc_v0211.json", '{"pass":true,"total":20,"passed":20,"failed":[]}', $utf8bom)
[IO.File]::WriteAllText("$stDir\bot_v0211.json", $botOk5, $utf8bom)
$null = & node $gateJs $stDir 2>&1; $c1 = $LASTEXITCODE
$okA = (($c1 -band 1) -ne 0) -and (($c1 -band 2) -eq 0) -and (($c1 -band 4) -eq 0)
$fx = "$stDir\flag_bom_fail.flag"; [IO.File]::WriteAllText($fx, "EXIT FAIL selftest`r`n", $utf8bom)
$fl = ([IO.File]::ReadAllText($fx, (New-Object System.Text.UTF8Encoding($false)))).TrimStart([char]0xFEFF, ' ', "`t", "`r", "`n").Split("`n")[0].Trim().Trim([char]0xFEFF).Trim()
$okB = -not ($fl -match '^EXIT PASS(\s|$)') -and ($fl -match '^EXIT FAIL')
L ('GATE_SELFTEST bom_json_fail_bits=' + $c1 + ' json_ok=' + $okA + ' bom_flag_first=[' + $fl + '] flag_ok=' + $okB)
$st2 = "$rd\_gate_selftest2"; if (Test-Path $st2) { Remove-Item $st2 -Recurse -Force }; New-Item -ItemType Directory -Force -Path $st2 | Out-Null
[IO.File]::WriteAllText("$st2\acc_v0211_base.json", '{"pass":true,"total":41,"passed":41,"failed":[]}', $utf8bom); [IO.File]::WriteAllText("$st2\acc_v0211.json", '{"pass":true,"total":33,"passed":33,"failed":[]}', $utf8bom); [IO.File]::WriteAllText("$st2\bot_v0211.json", $botOk5, $utf8bom)
$null = & node $gateJs $st2 2>&1; $c2 = $LASTEXITCODE; $okC = (($c2 -band 7) -eq 0)
[IO.File]::WriteAllText("$st2\acc_v0211_base.json", '{"pass":true,"total":40,"passed":40,"failed":[]}', $utf8bom)
$null = & node $gateJs $st2 2>&1; $c3 = $LASTEXITCODE; $okD = (($c3 -band 1) -ne 0)
$fy = "$st2\flag_bom_pass.flag"; [IO.File]::WriteAllText($fy, "EXIT PASS selftest`r`n", $utf8bom)
$fl2 = ([IO.File]::ReadAllText($fy, (New-Object System.Text.UTF8Encoding($false)))).TrimStart([char]0xFEFF, ' ', "`t", "`r", "`n").Split("`n")[0].Trim().Trim([char]0xFEFF).Trim(); $okE = ($fl2 -match '^EXIT PASS(\s|$)')
$rb = [IO.File]::ReadAllBytes($fx); $okF = ($rb[0] -eq 0xEF) -and ($rb[1] -eq 0xBB) -and ($rb[2] -eq 0xBF)
L ('GATE_SELFTEST2 bom_pass41_bits=' + $c2 + ' ok=' + $okC + ' bom_total40_bits=' + $c3 + ' ok=' + $okD + ' bom_flag_pass_first=[' + $fl2 + '] ok=' + $okE + ' fixture_has_bom_bytes=' + $okF)
if (-not ($okC -and $okD -and $okE -and $okF)) { Fin 'FAIL' ('GATE_SELFTEST2_FAIL ' + $okC + $okD + $okE + $okF) 3 }
if (-not ($okA -and $okB)) { Fin 'FAIL' ('GATE_SELFTEST_FAIL json=' + $okA + ' flag=' + $okB) 3 }
L ('PREFLIGHT model ' + $model + '/' + $effort + ' in models_cache=OK tier=default; protected+locked SHAs OK (' + $prot.Count + ' files); config=' + (ShaOf $cfgPath) + ' prompt=' + (ShaOf $prompt))

# ---- Codex attempts ----
$capN = 0; $earlyN = 0; $moN = 0; $midN = 0; $round = 0; $ran = $false; $code = -1
$capPat = '(?m)^ERROR:.*(at capacity|rate limit|too many requests|overloaded|server is busy|\b429\b)'
$moPat  = '(?m)^ERROR:.*(max_output_tokens|max output tokens|output token limit)'
$nmPat  = '(?m)^ERROR:.*(model_not_found|does not exist|unknown model|unsupported model|model is not (available|supported)|not supported.*model)'
while (-not $ran) {
  $round++
  $off = (Get-Item $err).Length
  $out = "$rd\last_msg_$tag.txt"
  L ('ATTEMPT r' + $round + ' model=' + $model + ' effort=' + $effort + ' cap=' + $capN + ' early=' + $earlyN + ' maxout=' + $moN + ' mid=' + $midN + ' ' + (Get-Date -Format o))
  $cmdf = "$rd\_codex_attempt_$tag.cmd"
  $line = '@"' + $exe + '" exec --disable memories --disable hooks -m ' + $model + ' -c model_reasoning_effort=' + $effort + ' -c service_tier=default -C "' + $cd + '" -s workspace-write --skip-git-repo-check --add-dir "' + $rd + '" -o "' + $out + '" - < "' + $prompt + '" 1>> "' + $log + '" 2>> "' + $err + '"'
  [IO.File]::WriteAllText($cmdf, $line + "`r`n" + '@exit /b %ERRORLEVEL%' + "`r`n", $ascii)
  $p = Start-Process -FilePath cmd.exe -ArgumentList @('/d','/c',$cmdf) -WorkingDirectory $cd -WindowStyle Hidden -PassThru
  $null = $p.Handle; $p.Id | Set-Content -Encoding ascii "$rd\codex_${tag}_cmd.pid"
  L ('CHILD cmd_pid=' + $p.Id); $st = Get-Date; $hdrSeen = $false; $hdrBad = ''; $wdKill = ''; $tmoKill = $false
  while (-not $p.HasExited) {
    $null = $p.WaitForExit(15000)
    if (-not $hdrSeen) {
      $b = ReadShared $err
      if ($b.Length -gt $off) {
        $txt = [Text.Encoding]::UTF8.GetString($b, [int]$off, [int]($b.Length - $off))
        $mm = [regex]::Match($txt, '(?m)^model:\s*(\S+)'); $me = [regex]::Match($txt, '(?m)^reasoning effort:\s*(\S+)')
        if ($mm.Success -and $me.Success) {
          $hdrSeen = $true
          $sid = [regex]::Match($txt, '(?m)^session id:\s*(\S+)').Groups[1].Value
          $hl = 'HEADER r' + $round + ' model=' + $mm.Groups[1].Value + ' reasoning_effort=' + $me.Groups[1].Value + ' session=' + $sid + ' ' + (Get-Date -Format o)
          L $hl; [IO.File]::AppendAllText("$rd\preflight_header_$tag.txt", $hl + "`r`n", $ascii); $script:lockCur = ($lockTxt -replace 'session=pending', ('session=' + $sid)); foreach ($lk in $locks) { if (Test-Path $lk) { [IO.File]::WriteAllText($lk, $script:lockCur + ' heartbeat=' + (Get-Date -Format o) + "`r`n", $ascii) } }
          if ($mm.Groups[1].Value -ne $model -or $me.Groups[1].Value -ne $effort) { $hdrBad = $hl; L ('HEADER_MISMATCH -> kill (no downgrade) ' + $hl); KillTree $p.Id; break }
        }
      }
    }
    $wd = Watch
    if ($wd) { $wdKill = $wd; L ('WATCHDOG sha changed -> kill ' + $wd + ' ' + (Get-Date -Format o)); KillTree $p.Id; break }
    if (((Get-Date) - $st).TotalMinutes -gt $timeoutMin) { $tmoKill = $true; L ('TIMEOUT ' + $timeoutMin + 'min -> kill'); KillTree $p.Id; break }
  }
  $p.WaitForExit(); $code = $p.ExitCode
  if ($hdrBad) { Fin 'FAIL' ('MODEL_DOWNGRADE_HEADER ' + $hdrBad) 5 }
  if ($wdKill) { Fin 'FAIL' ('WATCHDOG ' + $wdKill) 7 }
  Start-Sleep -Seconds 5
  $bytes = ReadShared $err; $new = ''
  if ($bytes.Length -gt $off) { $new = [Text.Encoding]::UTF8.GetString($bytes, [int]$off, [int]($bytes.Length - $off)) }
  $runSec = [int]((Get-Date) - $st).TotalSeconds
  $isCap = [bool]($new -match $capPat); $isMo = [bool]($new -match $moPat); $isNm = [bool]($new -match $nmPat)
  $allDone = (Test-Path $progF) -and ([IO.File]::ReadAllText($progF) -match 'ALL_DONE')
  L ('ATTEMPT_END r' + $round + ' exit=' + $code + ' runSec=' + $runSec + ' err_capacity=' + $isCap + ' err_maxout=' + $isMo + ' err_nomodel=' + $isNm + ' all_done=' + $allDone + ' timeout=' + $tmoKill + ' config_sha=' + (ShaOf $cfgPath) + ' ' + (Get-Date -Format o))
  if ($tmoKill) { $ran = $true; break }
  if ($code -eq 0) { $ran = $true; break }
  if ($isNm -and -not $isCap) { Fin 'FAIL' ('MODEL_UNAVAILABLE ' + $model + '/' + $effort + ' rejected by service (Codex ERROR line; no downgrade)') 5 }
  if ($isCap) { $capN++; if ($capN -ge $maxCap) { Fin 'FAIL' ('BLOCKED all capacity ' + $maxCap + ' rounds') 4 }; WaitWatch $waitSec ('capacity retry #' + $capN); continue }
  if ($isMo) { $moN++; if ($moN -le $maxMaxOut) { WaitWatch 60 ('max_output_tokens retry #' + $moN); continue } else { L 'MAXOUT retries exhausted -> gate'; $ran = $true; break } }
  if ($runSec -lt 180) { $earlyN++; if ($earlyN -le $maxEarly) { WaitWatch 60 ('short non-zero exit retry #' + $earlyN); continue } else { Fin 'FAIL' ('EARLY_EXIT x' + $earlyN + ' exit=' + $code + ' (see codex_k2b0211.log.err tail)') 4 } }
  if (-not $allDone) { $midN++; if ($midN -le $maxMid) { WaitWatch 60 ('mid-run non-zero exit retry #' + $midN + ' (resume from PROGRESS_v0211.md)'); continue } }
  $ran = $true
}

# ---- gate ----
Set-Location $cd
$t = & npm test 2>&1 | Out-String; $tok = ($LASTEXITCODE -eq 0); [IO.File]::WriteAllText("$rd\npm_test_after_$tag.txt", $t, $ascii); L ('NPM_TEST exit_ok=' + $tok)
$tools1 = ToolsSha; $tOk = ($tools1 -eq $tools0)
$sha = ShaOf $dist; $size = if (Test-Path $dist) { (Get-Item $dist).Length } else { 0 }
$sizeOk = ($size -gt 0) -and ($size -le $maxBytes)
$cfg = ShaOf $cfgPath
$html = if (Test-Path $dist) { [IO.File]::ReadAllText($dist) } else { '' }
$ver = $html.Contains('content="K2_003P01_K2B v0.2.11"') -and $html.Contains('<title>K2_003P01_K2B v0.2.11</title>')
$metaCfg = $html.Contains('name="wos1-config-sha" content="' + $cfg.ToLower() + '"') -and ($cfg -eq $CFG_LOCK)
$ext = ([regex]::Matches($html, '(?i)(<script[^>]+src\s*=\s*["'']?https?:|<link[^>]+href\s*=\s*["'']?https?:|<img[^>]+src\s*=\s*["'']?https?:|url\(\s*["'']?https?:|@import\s+["'']?https?:)')).Count
$node = (Get-Command node).Source
New-Item -ItemType Directory -Force -Path $shots | Out-Null
# shots by runner (Codex wrote the script; runner runs it once, one retry)
foreach ($f in @('K2B0211_05a_approach.png','K2B0211_05b_roar.png','K2B0211_05c_wolf_flee.png','shots_log.json')) { if (Test-Path "$shots\$f") { Remove-Item "$shots\$f" -Force } }
$shotsOk = $false
if ($tok -and (Test-Path "$cd\tools_k2b_v0211\shots_v0211.mjs")) { for ($k = 1; $k -le 2 -and -not $shotsOk; $k++) { $null = Run ('shots' + $k) $node @('tools_k2b_v0211\shots_v0211.mjs') 2400; $shotsOk = (Test-Path "$shots\K2B0211_05a_approach.png") -and (Test-Path "$shots\K2B0211_05b_roar.png") -and (Test-Path "$shots\K2B0211_05c_wolf_flee.png") -and (Test-Path "$shots\shots_log.json") } } else { L 'SHOTS skipped (npm test failed or shots_v0211.mjs missing)' }
L ('SHOTS ok=' + $shotsOk)
foreach ($f in @('acc_v0211_base.json','acc_v0211.json')) { if (Test-Path "$shots\$f") { Remove-Item "$shots\$f" -Force } }
$null = Run 'acc_base' $node @('tools_k2b_v0211\acc_v0211_base.mjs') 1200
if (Test-Path "$cd\tools_k2b_v0211\acc_v0211.mjs") { $null = Run 'acc_new' $node @('tools_k2b_v0211\acc_v0211.mjs') 600 } else { L 'ACC_NEW script missing' }
# bot: PC 1x, PAR=1 serial, 2 branches x 5 (v0.2.6), then control v0.2.4 PAR=1 (same script) for CTA attribution
$botRan = $false
if ($tok -and $sha -ne 'MISSING') {
  foreach ($f in @('bot_v0211.json','bot_v0211_table.md','bot_ctrl_v024_par1.json','bot_ctrl_v024_par1_table.md')) { if (Test-Path "$shots\$f") { Remove-Item "$shots\$f" -Force } }
  $env:PAR = '1'; $env:RUNS_PER = '5'; $env:BOT_OUT = $shots
  $env:BOT_HTML = $dist; $env:BOT_WANT_SHA = $sha; $env:BOT_TAG = 'bot_v0211'
  $null = Run 'bot_v0211_par1' $node @($botJs) 9000; $botRan = $true
  $env:BOT_HTML = $V024DIST; $env:BOT_WANT_SHA = $V024; $env:BOT_TAG = 'bot_ctrl_v024_par1'
  $null = Run 'bot_ctrl_v024_par1' $node @($botJs) 9000
}
$gj = & node $gateJs $shots 2>&1 | Out-String; $gjc = $LASTEXITCODE; foreach ($gl in ($gj -split "`r?`n")) { if ($gl.Trim()) { L ('JSONGATE ' + $gl.Trim()) } }
$at = & node $attrJs $shots $statusF 2>&1 | Out-String; L ('ATTRIB ' + $at.Trim())
$accBaseOk = (($gjc -band 1) -eq 0); $accNewOk = (($gjc -band 2) -eq 0); $botOk = (($gjc -band 4) -eq 0); $ctaSlow = (($gjc -band 8) -ne 0)
$driveNeed = @('K2B0211_05a_approach.png','K2B0211_05b_roar.png','K2B0211_05c_wolf_flee.png','shots_log.json')
$driveMiss = @($driveNeed | Where-Object { -not (Test-Path "$shots\$_") })
$stTxt = if (Test-Path $statusF) { [IO.File]::ReadAllText($statusF, (New-Object System.Text.UTF8Encoding($false))).TrimStart([char]0xFEFF).ToUpper() } else { '' }; $stOk = $stTxt.Contains('1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA') -and ($sha -ne 'MISSING') -and $stTxt.Contains($sha)
$wEnd = Watch
L ('GATE codex_exit=' + $code + ' npm_test=' + $tok + ' tools_unchanged=' + $tOk + ' protected_watch=' + ($(if ($wEnd) { $wEnd } else { 'OK' })) + ' dist_sha=' + $sha + ' size=' + $size + ' le_2000000=' + $sizeOk + ' version=' + $ver + ' meta_cfg=' + $metaCfg + ' ext_links=' + $ext + ' config_sha=' + $cfg + ' shots=' + $shotsOk + ' acc_base=' + $accBaseOk + ' acc_new=' + $accNewOk + ' bot=' + $botOk + ' cta_slow=' + $ctaSlow + ' status=' + $stOk + ' ' + (Get-Date -Format o))
Get-ChildItem "$cd\dist\*.html" -ErrorAction SilentlyContinue | ForEach-Object { L ('DIST ' + $_.Name + ' ' + $_.Length + ' ' + (Get-FileHash $_.FullName).Hash) }
Get-ChildItem "$shots\*" -File -ErrorAction SilentlyContinue | ForEach-Object { L ('SHOT ' + $_.Name + ' ' + $_.Length) }
$fail = @(); if ($wEnd) { $fail += ('protected ' + $wEnd) }; if (-not $tok) { $fail += 'npm_test' }; if (-not $tOk) { $fail += 'tools_changed' }; if ($sha -eq 'BC539BCFD49598DEF5B5C56DEF31C2050AB629C3596EFAE0BDE4FDD797EE32FC') { $fail += 'dist_still_v0210' }; if ($sha -eq 'MISSING') { $fail += 'dist_missing' }; if ($sha -ne $preDist) { $fail += 'dist_changed_but_src_locked' }; if (-not $ver) { $fail += 'version' }; if (-not $metaCfg) { $fail += 'meta_config_sha' }; if ($ext -ne 0) { $fail += ('ext_links_' + $ext) }; if (-not $sizeOk) { $fail += ('size_' + $size) }; if ($cfg -ne $CFG_LOCK) { $fail += ('CONFIG_NOT_LOCKED_got_' + $cfg) }; $cfgTxt = if (Test-Path $cfgPath) { [IO.File]::ReadAllText($cfgPath) } else { '' }; if ($cfgTxt -notmatch 'payDwell\s*:\s*0\.4') { $fail += 'payDwell_missing' }
if (-not $stOk) { $fail += 'status_missing_or_no_sha' }; if (-not $accBaseOk) { $fail += 'acc_base_41' }; if (-not $accNewOk) { $fail += 'acc_new' }; if ($driveMiss.Count -gt 0) { $fail += ('drive_shots_missing_' + ($driveMiss -join '+')) }
if ($fail.Count -gt 0) { Fin 'FAIL' ('hard_gate ' + ($fail -join ',') + ' dist_sha=' + $sha + ' size=' + $size) 6 }

# ---- box_sync ----
$bs = "$rd\box_sync"
if (Test-Path $bs) { Move-Item $bs ("$rd\box_sync_old_" + (Get-Date -Format 'yyyyMMdd_HHmmss')) }
$stg = "$bs\stage"; New-Item -ItemType Directory -Force -Path "$stg\shots_K2B_v0.2.11" | Out-Null
$items = New-Object System.Collections.ArrayList
function AddItem([string]$src, [string]$rel, [string]$dst) {
  if (-not (Test-Path -LiteralPath $src)) { return }
  $to = Join-Path $stg $rel; New-Item -ItemType Directory -Force -Path (Split-Path $to) | Out-Null
  Copy-Item -LiteralPath $src -Destination $to -Force
  $h1 = ShaOf $src; $h2 = ShaOf $to
  if ($h1 -ne $h2) { L ('BOXSYNC copy_mismatch ' + $src) }
  $null = $script:items.Add([ordered]@{ rel = $rel.Replace('\','/'); src = $src; dst_box = $dst; sha256 = $h2.ToLower(); bytes = (Get-Item -LiteralPath $to).Length })
}
AddItem $dist 'K2_003P01_K2B_v0.2.11.html' '/workspace/playable/wos1/K2_003P01_K2B_v0.2.11.html'
AddItem $statusF 'STATUS_K2B_v0.2.11.md' '/workspace/playable/wos1/STATUS_K2B_v0.2.11.md'
Get-ChildItem $shots -Recurse -File | Sort-Object FullName | ForEach-Object {
  $r = $_.FullName.Substring($shots.Length).TrimStart('\')
  AddItem $_.FullName ('shots_K2B_v0.2.11\' + $r) ('/workspace/playable/wos1/shots_K2B_v0.2.11/' + $r.Replace('\','/'))
}
foreach ($f in @($progF, "$rd\last_msg_$tag.txt", "$rd\npm_test_after_$tag.txt", "$cd\tools_k2b_v0211\acc_v0211.mjs", "$cd\tools_k2b_v0211\shots_v0211.mjs", "$cd\src\v12\thief.ts", $botJs, "$rd\gate_bot_v0211_par1.out.txt", "$rd\gate_bot_ctrl_v024_par1.out.txt", "$rd\gate_shots1.out.txt")) { if (Test-Path $f) { $nm = Split-Path $f -Leaf; AddItem $f ('pc_out\' + $nm) ('/workspace/_k2b_v0211/pc_out/' + $nm) } }
$gl = (Get-Content $rlog | Where-Object { $_ -like 'GATE*' -or $_ -like 'JSONGATE*' -or $_ -like 'HEADER *' -or $_ -like 'DIST *' -or $_ -like 'ATTRIB*' -or $_ -like 'SHOTS*' }) -join "`r`n"
[IO.File]::WriteAllText("$rd\gate_summary_$tag.txt", $gl + "`r`n", $ascii); AddItem "$rd\gate_summary_$tag.txt" ('pc_out\gate_summary_' + $tag + '.txt') ('/workspace/_k2b_v0211/pc_out/gate_summary_' + $tag + '.txt')
$man = [ordered]@{ task = 'K2_003P01_K2B v0.2.11'; created = (Get-Date -Format o); gate = 'hard_ok'; dist_sha256 = $sha.ToLower(); dist_bytes = $size; config_sha256 = $cfg.ToLower(); zip = 'xfer_k2b0211.zip'; files = $items }
$mj = $man | ConvertTo-Json -Depth 6
[IO.File]::WriteAllText("$stg\box_sync_manifest.json", $mj, $ascii); [IO.File]::WriteAllText("$bs\box_sync_manifest.json", $mj, $ascii)
Add-Type -AssemblyName System.IO.Compression.FileSystem
$zp = "$bs\xfer_k2b0211.zip"; if (Test-Path $zp) { Remove-Item $zp -Force }
[IO.Compression.ZipFile]::CreateFromDirectory($stg, $zp)
$z = [IO.Compression.ZipFile]::OpenRead($zp); $okN = 0; $badN = 0; $sha256 = [Security.Cryptography.SHA256]::Create()
$want = @{}; foreach ($it in $items) { $want[$it.rel] = $it.sha256 }
foreach ($en in $z.Entries) {
  $nm = $en.FullName.Replace('\','/'); if ($nm -eq 'box_sync_manifest.json' -or $nm.EndsWith('/')) { continue }
  $s = $en.Open(); $hb = $sha256.ComputeHash($s); $s.Close(); $hx = (($hb | ForEach-Object { $_.ToString('x2') }) -join '')
  if ($want.ContainsKey($nm) -and $want[$nm] -eq $hx) { $okN++ } else { $badN++; L ('ZIP_BAD ' + $nm) }
}
$z.Dispose(); $zipOk = ($okN -eq $items.Count) -and ($badN -eq 0)
L ('ZIP ' + $zp + ' bytes=' + (Get-Item $zp).Length + ' sha=' + (ShaOf $zp) + ' verified=' + $okN + '/' + $items.Count + ' bad=' + $badN + ' ' + (Get-Date -Format o))

$gap = @(); if (-not $botRan) { $gap += 'bot_not_run' } elseif (-not $botOk) { $gap += 'bot_pc_par1_ng(see JSONGATE BOT)' }; if (-not $stOk) { $gap += 'status' }; if ($ctaSlow) { $gap += 'cta_slow_gt180s(see cta_attrib_k2b0211.md; numbers not tuned)' }; if (-not $zipOk) { $gap += 'zip_verify' }; if ($code -ne 0) { $gap += ('codex_exit_' + $code) }
if ($gap.Count -gt 0) { Fin 'DONE' ('gaps=' + ($gap -join ',') + ' dist_sha=' + $sha + ' size=' + $size + ' config_sha=' + $cfg + ' zip_verified=' + $okN + '/' + $items.Count) 2 }
Fin 'PASS' ('dist_sha=' + $sha + ' size=' + $size + ' le_2000000=True config_sha=' + $cfg + ' zip_verified=' + $okN + '/' + $items.Count) 0
