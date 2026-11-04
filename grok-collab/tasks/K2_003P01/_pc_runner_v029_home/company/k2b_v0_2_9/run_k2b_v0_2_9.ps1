# K2_003P01_K2B v0.2.9 05c shot-retiming Codex runner (2026-11-04 UTC+8, Web; copied from run_k2b_v0_2_6.ps1 + src/acc locks + lock heartbeat). ASCII only.
# AGENTS 6.1 (2026-10-30 15:28): one Codex phase only (display layer + build + acc + write shots script), ~90 min; no wait/sleep in session.
# Tier: gpt-6.1-sol / reasoning_effort=max / service_tier=default (no priority). Header mismatch -> kill + FAIL (no downgrade). Effort missing in models_cache -> FAIL before start.
# Capacity (Codex ERROR: lines only) -> same tier retry every 600s, max 36. RUNNING.lock in runner dir + project dir, removed on every EXIT.
# After Codex: npm test -> runner runs shots_v029.mjs -> acc_base (locked) -> acc_new -> bot PAR=1 serial (v0.2.9, 2 branches x 5) -> control bot v0.2.4 PAR=1 -> CTA attribution -> gate -> box_sync zip+manifest -> EXIT_k2b029.flag
$env:PATH = 'C:\Users\Administrator\tools\node-v24.22.0-win-x64;' + $env:PATH
$base   = 'C:\Users\Administrator\playable_k2'
$rd     = 'C:\Users\Administrator\k2b_v0_2_9'
$cd     = "$base\k2b_v0_2_9"
$p02    = "$base\k2b_v0_2"
$tag    = 'k2b029'
$log    = "$rd\codex_$tag.log"
$rlog   = "$rd\codex_$tag.runner.log"
$err    = "$rd\codex_$tag.log.err"
$flag   = "$rd\EXIT_$tag.flag"
$prompt = "$rd\prompt_$tag.txt"
$gateJs = "$rd\gate_json_$tag.cjs"
$attrJs = "$rd\cta_attrib_$tag.cjs"
$botJs  = "$rd\bot_box1x_v029.mjs"
$toolsSnap = "$rd\tools_snapshot_$tag.txt"
$locks  = @("$rd\RUNNING.lock", "$cd\RUNNING.lock")
$exe    = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$model  = 'gpt-6.1-sol'; $effort = 'max'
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
  @("$cd\tools_k2b_v029\cfg_lock_1C83BC65.ts", $CFG_LOCK, 'cfg_lock_1C83BC65'),
  @("$cd\tools_k2b_v029\cfg_base_460B7249.ts", $CFG_SHA, 'cfg_base_460B7249'),
  @("$base\k2b_v0_2_4\src\config.ts", $CFG_LOCK, 'cfg_v024proj_readonly'),
  @($V024DIST, $V024, 'v024'),
  @('C:\Users\Administrator\k2b_v0_2_4\box_sync\xfer_k2b024.zip', '852F66B2146CB57F7118DD48DF68113BF312DD734C6171DEB5ADC246A07DB5A9', 'v024_zip'),
  @("$base\k2b_v0_2_4\tools_k2b_v024\acc_v024_base.mjs", '32A5824974CE4A78C42412D86550F9F2AA7C95289AE7D0E6FD6B168400737D8A', 'v024_acc_base'),
  @("$base\k2b_v0_2_3\src\config.ts", $CFG_LOCK, 'cfg_v023proj_readonly'),
  @("$base\k2b_v0_2_3\dist\K2_003P01_K2B_v0.2.3.html", $V023, 'v023'),
  @('C:\Users\Administrator\k2b_v0_2_3\box_sync\xfer_k2b023.zip', 'EE52D6BE416D1EC4988E97783F7AADC98D32C51E79BD791BD8232C0C636DDF19', 'v023_zip'),
  @("$base\k2b_v0_2_3\tools_k2b_v023\acc_v023_base.mjs", '07A8A7B8E3751385E378E3FE592DABB3D4C7BFB59B4C93EFE3232468900D71CE', 'v023_acc_base'),
  @("$p02\src\config.ts", $CFG_SHA, 'cfg_v02proj'),
  @("$base\k2b_v0_2_1\src\config.ts", $CFG_SHA, 'cfg_v021proj_readonly'),
  @("$base\k2b_v0_2_2\src\config.ts", $CFG_LOCK, 'cfg_v022proj_readonly'),
  @("$base\k2b_v0_1_4\src\config.ts", $CFG0_SHA, 'cfg_v014proj'),
  @("$base\k2b_v0_1_3\src\config.ts", $CFG0_SHA, 'cfg_v013proj'),
  @('C:\Users\Administrator\k2b_v0_2\cfg_base_3A94B0BE.ts', $CFG0_SHA, 'cfg_base_rd02'),
  @("$p02\dist\K2_003P01_K2B_v0.2.html", $V02, 'v02'),
  @("$base\k2b_v0_2_2\dist\K2_003P01_K2B_v0.2.2.html", $V022, 'v022'),
  @('C:\Users\Administrator\k2b_v0_2\box_sync\xfer_k2b02.zip', '871A38C58CB69EF6027F94D974033EFD7E13AC75D805F6168F2DCE5F6113D426', 'v02_zip'),
  @("$base\k2b_v0_1\dist\K2_003P01_K2B_v0.1.html", $V01, 'v01'),
  @("$base\k2b_v0_1_1\dist\K2_003P01_K2B_v0.1.1.html", $V011, 'v011'),
  @("$base\k2b_v0_1_1\_keep_r1\K2_003P01_K2B_v0.1.1.html", $V011R1, 'v011_r1'),
  @("$base\k2b_v0_1_2\dist\K2_003P01_K2B_v0.1.2.html", $V012, 'v012'),
  @("$base\k2b_v0_1_3\dist\K2_003P01_K2B_v0.1.3.html", $V013, 'v013'),
  @("$base\k2b_v0_1_4\dist\K2_003P01_K2B_v0.1.4.html", $V014, 'v014'),
  @("$base\_bak_k2b_v0_1_1_dist_20261028\K2_003P01_K2B_v0.1.1.html", $V011, 'bak_v011'),
  @("$base\_bak_k2b_v0_1_2_dist_20261028\K2_003P01_K2B_v0.1.2.html", $V012, 'bak_v012'),
  @("$base\_bak_k2b_v0_1_3_dist_20261029\K2_003P01_K2B_v0.1.3.html", $V013, 'bak_v013'),
  @("$cd\tools\build_v12.mjs", 'DD35CB681FE73BE3977A5A6A5F0C7245679997419D408A1D096120B8A70945BA', 'lock_build'),
  @("$cd\tools\test_v12.mjs", '837C60FB731960C9C12E5D3781614AEE6458D6843B062EEF06CFF9D5590D8769', 'lock_test'),
  @("$cd\tools\runtime_v12.mjs", '39BFB3864E94C5A0E0DE8B668F7366C39DE97870C08186ED69E7727B25B09AC9', 'lock_runtime'),
  @("$cd\tools\three_inline.mjs", '12BB6CA13CBD2C8315CE10FD4F453C9D51FC73A0422CDF0AB18923B7252540D7', 'lock_three_inline'),
  @("$cd\tools_k2b_v029\acc_v029_base.mjs", 'C12A67BCE3F9DD3578F31C72C049FA957ADDD27DCDFEE1755E6EC442A6E0E398', 'lock_acc_base'),
  @($botJs, '5A7621035D8FD7EE0F9CD99018111EE2BC1AE588FC21A6143B7F98E03F10C97C', 'lock_bot_box1x'),
  @($gateJs, 'C5344DFCD3469C85545406ABDA1853164531497E914A9F92D66EAB151060AC7A', 'lock_gate_json'),
  @($attrJs, 'B3598F7593DF0E015A6B5AF5EF24C8D7D38ED54D847D7C650033FE60F13CDF39', 'lock_cta_attrib'),
  @("$rd\BRIEF_v029.md", '2952705BEF4806F95D8310C9E706DDF798535071FDEE6B53ECAA4E49C9DB5475', 'lock_brief'),
  @("$cd\refs_v0_2_2\K2_003P01_K2B_v0.2_rules_spec.html", 'C68F63140697F299D1FA0F9B2F15A8C6F0A17F347638636EC974F053F2DE9A00', 'ref_spec'),
  @("$cd\refs_v0_2_2\K2_003P01_K2B_v0.2_layout_global.png", 'AAFF4BC87BD648D4FF9E36B999A4E3CB9B17378563D3BB5D568384D6511EE250', 'ref_global')
  ,@("$cd\refs_v0_2_5\BAD_v024_05a_approach.png", 'A6A0F215B4A19FC01939E2964125D9141BB09EE4B468CEECCE1B60784969CA5F', 'ref25_BAD_v024_05a_approach')
  ,@("$cd\refs_v0_2_5\BAD_v024_05b_roar.png", 'AC6B98C5B2C1F92D538719FA1FC7DA7CC125F6AC3CD13BD8FDAC1AE85D003B26', 'ref25_BAD_v024_05b_roar')
  ,@("$cd\refs_v0_2_5\BAD_v024_05c_wolf_flee.png", 'E6823E3C7F009F69ED6F2AA4AC7EDB4A5DBAB1D8AF9BDCA4279B807B7219BB9C', 'ref25_BAD_v024_05c_wolf_flee')
,@("$cd\tools_k2b_v029\acc_v029.mjs", '7A47ECBDA20407D8FEC0C4E6CF70B4D74C79673D147A81644BAA59A604C30D04', 'lock_acc_new')
  ,@("$base\k2b_v0_2_5\src\config.ts", $CFG_LOCK, 'cfg_v025proj_readonly')
  ,@("$base\k2b_v0_2_5\dist\K2_003P01_K2B_v0.2.5.html", 'EDA6A3AB769207953296262CA1A500A29FBF2AFFCC265156E73DCCC447C4B993', 'v025')
  ,@("$base\k2b_v0_2_6\src\config.ts", $CFG_LOCK, 'cfg_v026proj_readonly')
  ,@("$base\k2b_v0_2_6\dist\K2_003P01_K2B_v0.2.6.html", 'C9BFAD57AD0D2D9887679F8FE0E011155C9CCB975D034709093238F6746E6F10', 'v026')
  ,@("$base\k2b_v0_2_7\src\config.ts", $CFG_LOCK, 'cfg_v027proj_readonly')
  ,@("$base\k2b_v0_2_7\dist\K2_003P01_K2B_v0.2.7.html", '562CB19E3B10EBCA97E5AD587F2BC9F12DD5BB9951165046696B0D5A4D6B8072', 'v027')
  ,@("$base\k2b_v0_2_7\tools_k2b_v027\acc_v027.mjs", '3B1FDE9B4E0BF4A2C77C27576DCEF1F562DE1DFCEC701EA50ADF448DA17C4280', 'v027_acc_new_readonly')
  ,@("$base\k2b_v0_2_7\tools_k2b_v027\acc_v027_base.mjs", 'F9B5BF515F77F8222EB33533BF03BE92FBCF37A46C6F28B1340A0EE9BFD64E70', 'v027_acc_base_readonly')
  ,@("$cd\src\config.ts", '1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA', 'lock_src_0')
  ,@("$cd\src\smoud-three.ts", '7EDCCA4826C1E08D6B458C052AB70300880770EA2E00E63DADA8BFB1F0075CA1', 'lock_src_1')
  ,@("$cd\src\v12\actors.ts", '036ECA15ECFF5404D08C0CC394957F8B5B63CF15A64C78390B182F05F00C9A7D', 'lock_src_2')
  ,@("$cd\src\v12\art.ts", 'CE5DEF7D6A12FDFBCDCD2899F7867DAD7581E52F698AEE08C66815E560E0CBBD', 'lock_src_3')
  ,@("$cd\src\v12\chain.ts", 'B831942CD15F84D41CC8A9CDA879C44E4008AF00A27F06D869F66E922F2B8A86', 'lock_src_4')
  ,@("$cd\src\v12\globals.d.ts", '4BA7D130C4B677914F215996861A1E39BD4058A9CF432FCCC95CF573358CDF11', 'lock_src_5')
  ,@("$cd\src\v12\hud.ts", '71B9C9CD0409F5F674A718B89DA425B4FD443C072AEAC3E50573A349C94D9217', 'lock_src_6')
  ,@("$cd\src\v12\logic.ts", '2EDFAFC221AE81D290A19706C4EB89D9661AA9CFF64D1782AF491E6ADA779B1C', 'lock_src_7')
  ,@("$cd\src\v12\main.ts", 'D7D3A9F36A0D276F43116D68B547E9FC9F48A3D2238F603BF66A20732564BB08', 'lock_src_8')
  ,@("$cd\src\v12\modules.json", '4FAA50EA9EB434176AED69A9358F0A727D48A3F6FA9F9C74AF12C05F5C50DF8A', 'lock_src_9')
  ,@("$cd\src\v12\scene.ts", '7010B8248BA470A8588D064D9F952A1D06A9FC024A84929CEC0C2C044400E609', 'lock_src_10')
  ,@("$cd\src\v12\settle.ts", '5746880DCF34D7C28334DB4EF661F923EE6E4053DB6AB4A09E3F7454F70F2932', 'lock_src_11')
  ,@("$cd\src\v12\styles.css", 'CFA67678B912134C8E7D2B4CD4A86DABCC777DFE8B509E0EC3E6E59F15B18377', 'lock_src_12')
  ,@("$cd\src\v12\thief.ts", 'F3EB5BA4F6458C5802DA8E82474B69A10AD90F5E392EBA9FC665CC8906A73321', 'lock_src_13')
  ,@("$cd\src\v12\upgrade_view.ts", '1B7C356782219BF6E76F7616FCCB2989CD4466057A74DC83BF268033203D5ECA', 'lock_src_14')
)
$dist      = "$cd\dist\K2_003P01_K2B_v0.2.9.html"
$shots     = "$cd\shots_v0_2_9"
$statusF   = "$cd\STATUS_K2_003P01_K2B_v0.2.9.md"
$progF     = "$cd\PROGRESS_v029.md"
$maxCap = 36; $waitSec = 600; $timeoutMin = 110; $maxEarly = 3; $maxMaxOut = 6; $maxMid = 2; $maxBytes = 2000000
$ascii  = New-Object System.Text.ASCIIEncoding
function L([string]$s) { [IO.File]::AppendAllText($rlog, $s + "`r`n", $ascii) }
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash } else { 'MISSING' } }
function KillTree([int]$id) { Get-CimInstance Win32_Process -Filter "ParentProcessId=$id" | ForEach-Object { KillTree $_.ProcessId }; Stop-Process -Id $id -Force -ErrorAction SilentlyContinue }
function Fin([string]$kind, [string]$why, [int]$code) { $s = 'EXIT ' + $kind + ' ' + $why + ' ' + (Get-Date -Format o); L $s; [IO.File]::WriteAllText($flag, $s + "`r`n", $ascii); foreach ($lk in $script:locks) { if (Test-Path $lk) { Remove-Item $lk -Force -ErrorAction SilentlyContinue } }; L ('LOCK removed ' + ($script:locks -join ',')); exit $code }
$script:hbT = Get-Date; $script:lockCur = ''
function HB() { if ($script:lockCur -and ((Get-Date) - $script:hbT).TotalSeconds -ge 600) { $script:hbT = Get-Date; foreach ($lk in $script:locks) { if (Test-Path $lk) { [IO.File]::WriteAllText($lk, $script:lockCur + ' heartbeat=' + (Get-Date -Format o) + "`r`n", $ascii) } } } }
function Watch() { HB; $r = @(); foreach ($e in $script:prot) { $h = ShaOf $e[0]; if ($h -ne $e[1]) { $r += ($e[2] + '=' + $h) } }; return ($r -join ' ') }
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
function ToolsSha() { (Get-ChildItem "$cd\tools\*" -File | Sort-Object Name | ForEach-Object { $_.Name + '=' + (Get-FileHash $_.FullName).Hash }) -join ';' }

# ---- init ----
foreach ($lk in $locks) { if (Test-Path $lk) { $old = Get-Content -Raw $lk; $op = [regex]::Match($old, 'wrapper_pid=(\d+)').Groups[1].Value; if ($op -and (Get-Process -Id ([int]$op) -ErrorAction SilentlyContinue)) { Write-Output ('LOCKED by live wrapper ' + $op + ' (' + $lk + ') -> not starting a second run'); exit 9 } else { Write-Output ('LOCKED stale (' + $lk + '): ' + $old.Trim() + ' -> not starting; remove lock manually after checking'); exit 9 } } }
$lockTxt = 'task=K2_003P01_K2B_v0.2.9 stage=k2b029_05c phase=shots05c_retiming wrapper_pid=' + $PID + ' model=' + $model + ' effort=' + $effort + ' host=' + $env:COMPUTERNAME + ' start=' + (Get-Date -Format o) + ' session=pending'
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
if ((Get-Item "$rd\BRIEF_v029.md").Length -gt 8192) { Fin 'FAIL' 'BRIEF_over_8KB' 3 }
$probe = & node -e "const j=JSON.parse(require('fs').readFileSync(process.env.USERPROFILE+'/.codex/models_cache.json','utf8'));const m=j.models.find(x=>x.slug==='$model');process.stdout.write(m&&(m.supported_reasoning_levels||[]).some(x=>x.effort==='$effort')?'OK':'MISSING levels='+(m?(m.supported_reasoning_levels||[]).map(x=>x.effort).join('/'):'no_model'))" 2>&1 | Out-String
if ($probe.Trim() -ne 'OK') { Fin 'FAIL' ('MODEL_UNAVAILABLE ' + $model + '/' + $effort + ' not in models_cache (no downgrade, not started) ' + $probe.Trim()) 5 }
$preDist = ShaOf $dist; L ('PRE dist_v0.2.9=' + $preDist)
if (-not (Test-Path $toolsSnap)) { [IO.File]::WriteAllText($toolsSnap, (ToolsSha), $ascii) }
$tools0 = [IO.File]::ReadAllText($toolsSnap); L ('PRE tools_snapshot=' + $tools0)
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
  if ($runSec -lt 180) { $earlyN++; if ($earlyN -le $maxEarly) { WaitWatch 60 ('short non-zero exit retry #' + $earlyN); continue } else { Fin 'FAIL' ('EARLY_EXIT x' + $earlyN + ' exit=' + $code + ' (see codex_k2b029.log.err tail)') 4 } }
  if (-not $allDone) { $midN++; if ($midN -le $maxMid) { WaitWatch 60 ('mid-run non-zero exit retry #' + $midN + ' (resume from PROGRESS_v029.md)'); continue } }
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
$ver = $html.Contains('content="K2_003P01_K2B v0.2.9"') -and $html.Contains('<title>K2_003P01_K2B v0.2.9</title>')
$metaCfg = $html.Contains('name="wos1-config-sha" content="' + $cfg.ToLower() + '"') -and ($cfg -eq $CFG_LOCK)
$ext = ([regex]::Matches($html, '(?i)(<script[^>]+src\s*=\s*["'']?https?:|<link[^>]+href\s*=\s*["'']?https?:|<img[^>]+src\s*=\s*["'']?https?:|url\(\s*["'']?https?:|@import\s+["'']?https?:)')).Count
$node = (Get-Command node).Source
New-Item -ItemType Directory -Force -Path $shots | Out-Null
# shots by runner (Codex wrote the script; runner runs it once, one retry)
foreach ($f in @('K2B029_05a_approach.png','K2B029_05b_roar.png','K2B029_05c_wolf_flee.png','shots_log.json')) { if (Test-Path "$shots\$f") { Remove-Item "$shots\$f" -Force } }
$shotsOk = $false
if ($tok -and (Test-Path "$cd\tools_k2b_v029\shots_v029.mjs")) { for ($k = 1; $k -le 2 -and -not $shotsOk; $k++) { $null = Run ('shots' + $k) $node @('tools_k2b_v029\shots_v029.mjs') 2400; $shotsOk = (Test-Path "$shots\K2B029_05a_approach.png") -and (Test-Path "$shots\K2B029_05b_roar.png") -and (Test-Path "$shots\K2B029_05c_wolf_flee.png") -and (Test-Path "$shots\shots_log.json") } } else { L 'SHOTS skipped (npm test failed or shots_v029.mjs missing)' }
L ('SHOTS ok=' + $shotsOk)
foreach ($f in @('acc_v029_base.json','acc_v029.json')) { if (Test-Path "$shots\$f") { Remove-Item "$shots\$f" -Force } }
$null = Run 'acc_base' $node @('tools_k2b_v029\acc_v029_base.mjs') 1200
if (Test-Path "$cd\tools_k2b_v029\acc_v029.mjs") { $null = Run 'acc_new' $node @('tools_k2b_v029\acc_v029.mjs') 600 } else { L 'ACC_NEW script missing' }
# bot: PC 1x, PAR=1 serial, 2 branches x 5 (v0.2.6), then control v0.2.4 PAR=1 (same script) for CTA attribution
$botRan = $false
if ($tok -and $sha -ne 'MISSING') {
  foreach ($f in @('bot_v029.json','bot_v029_table.md','bot_ctrl_v024_par1.json','bot_ctrl_v024_par1_table.md')) { if (Test-Path "$shots\$f") { Remove-Item "$shots\$f" -Force } }
  $env:PAR = '1'; $env:RUNS_PER = '5'; $env:BOT_OUT = $shots
  $env:BOT_HTML = $dist; $env:BOT_WANT_SHA = $sha; $env:BOT_TAG = 'bot_v029'
  $null = Run 'bot_v029_par1' $node @($botJs) 9000; $botRan = $true
  $env:BOT_HTML = $V024DIST; $env:BOT_WANT_SHA = $V024; $env:BOT_TAG = 'bot_ctrl_v024_par1'
  $null = Run 'bot_ctrl_v024_par1' $node @($botJs) 9000
}
$gj = & node $gateJs $shots 2>&1 | Out-String; $gjc = $LASTEXITCODE; foreach ($gl in ($gj -split "`r?`n")) { if ($gl.Trim()) { L ('JSONGATE ' + $gl.Trim()) } }
$at = & node $attrJs $shots $statusF 2>&1 | Out-String; L ('ATTRIB ' + $at.Trim())
$accBaseOk = (($gjc -band 1) -eq 0); $accNewOk = (($gjc -band 2) -eq 0); $botOk = (($gjc -band 4) -eq 0); $ctaSlow = (($gjc -band 8) -ne 0)
$driveNeed = @('K2B029_05a_approach.png','K2B029_05b_roar.png','K2B029_05c_wolf_flee.png','shots_log.json')
$driveMiss = @($driveNeed | Where-Object { -not (Test-Path "$shots\$_") })
$stOk = (Test-Path $statusF) -and ([IO.File]::ReadAllText($statusF).ToUpper().Contains('1C83BC65'))
$wEnd = Watch
L ('GATE codex_exit=' + $code + ' npm_test=' + $tok + ' tools_unchanged=' + $tOk + ' protected_watch=' + ($(if ($wEnd) { $wEnd } else { 'OK' })) + ' dist_sha=' + $sha + ' size=' + $size + ' le_2000000=' + $sizeOk + ' version=' + $ver + ' meta_cfg=' + $metaCfg + ' ext_links=' + $ext + ' config_sha=' + $cfg + ' shots=' + $shotsOk + ' acc_base=' + $accBaseOk + ' acc_new=' + $accNewOk + ' bot=' + $botOk + ' cta_slow=' + $ctaSlow + ' status=' + $stOk + ' ' + (Get-Date -Format o))
Get-ChildItem "$cd\dist\*.html" -ErrorAction SilentlyContinue | ForEach-Object { L ('DIST ' + $_.Name + ' ' + $_.Length + ' ' + (Get-FileHash $_.FullName).Hash) }
Get-ChildItem "$shots\*" -File -ErrorAction SilentlyContinue | ForEach-Object { L ('SHOT ' + $_.Name + ' ' + $_.Length) }
$fail = @(); if ($wEnd) { $fail += ('protected ' + $wEnd) }; if (-not $tok) { $fail += 'npm_test' }; if (-not $tOk) { $fail += 'tools_changed' }; if ($sha -eq 'MISSING' -or $sha -eq $preDist) { $fail += 'no_new_dist_v0.2.9' }; if (-not $ver) { $fail += 'version' }; if (-not $metaCfg) { $fail += 'meta_config_sha' }; if ($ext -ne 0) { $fail += ('ext_links_' + $ext) }; if (-not $sizeOk) { $fail += ('size_' + $size) }; if ($cfg -ne $CFG_LOCK) { $fail += ('CONFIG_NOT_LOCKED_got_' + $cfg) }; $cfgTxt = if (Test-Path $cfgPath) { [IO.File]::ReadAllText($cfgPath) } else { '' }; if ($cfgTxt -notmatch 'payDwell\s*:\s*0\.4') { $fail += 'payDwell_missing' }
if (-not $accBaseOk) { $fail += 'acc_base_41' }; if (-not $accNewOk) { $fail += 'acc_new' }; if ($driveMiss.Count -gt 0) { $fail += ('drive_shots_missing_' + ($driveMiss -join '+')) }
if ($fail.Count -gt 0) { Fin 'FAIL' ('hard_gate ' + ($fail -join ',') + ' dist_sha=' + $sha + ' size=' + $size) 6 }

# ---- box_sync ----
$bs = "$rd\box_sync"
if (Test-Path $bs) { Move-Item $bs ("$rd\box_sync_old_" + (Get-Date -Format 'yyyyMMdd_HHmmss')) }
$stg = "$bs\stage"; New-Item -ItemType Directory -Force -Path "$stg\shots_K2B_v0.2.9" | Out-Null
$items = New-Object System.Collections.ArrayList
function AddItem([string]$src, [string]$rel, [string]$dst) {
  if (-not (Test-Path -LiteralPath $src)) { return }
  $to = Join-Path $stg $rel; New-Item -ItemType Directory -Force -Path (Split-Path $to) | Out-Null
  Copy-Item -LiteralPath $src -Destination $to -Force
  $h1 = ShaOf $src; $h2 = ShaOf $to
  if ($h1 -ne $h2) { L ('BOXSYNC copy_mismatch ' + $src) }
  $null = $script:items.Add([ordered]@{ rel = $rel.Replace('\','/'); src = $src; dst_box = $dst; sha256 = $h2.ToLower(); bytes = (Get-Item -LiteralPath $to).Length })
}
AddItem $dist 'K2_003P01_K2B_v0.2.9.html' '/workspace/playable/wos1/K2_003P01_K2B_v0.2.9.html'
AddItem $statusF 'STATUS_K2B_v0.2.9.md' '/workspace/playable/wos1/STATUS_K2B_v0.2.9.md'
Get-ChildItem $shots -Recurse -File | Sort-Object FullName | ForEach-Object {
  $r = $_.FullName.Substring($shots.Length).TrimStart('\')
  AddItem $_.FullName ('shots_K2B_v0.2.9\' + $r) ('/workspace/playable/wos1/shots_K2B_v0.2.9/' + $r.Replace('\','/'))
}
foreach ($f in @($progF, "$rd\last_msg_$tag.txt", "$rd\npm_test_after_$tag.txt", "$cd\tools_k2b_v029\acc_v029.mjs", "$cd\tools_k2b_v029\shots_v029.mjs", $botJs, "$rd\gate_bot_v029_par1.out.txt", "$rd\gate_bot_ctrl_v024_par1.out.txt", "$rd\gate_shots1.out.txt")) { if (Test-Path $f) { $nm = Split-Path $f -Leaf; AddItem $f ('pc_out\' + $nm) ('/workspace/_k2b_v029/pc_out/' + $nm) } }
$gl = (Get-Content $rlog | Where-Object { $_ -like 'GATE*' -or $_ -like 'JSONGATE*' -or $_ -like 'HEADER *' -or $_ -like 'DIST *' -or $_ -like 'ATTRIB*' -or $_ -like 'SHOTS*' }) -join "`r`n"
[IO.File]::WriteAllText("$rd\gate_summary_$tag.txt", $gl + "`r`n", $ascii); AddItem "$rd\gate_summary_$tag.txt" ('pc_out\gate_summary_' + $tag + '.txt') ('/workspace/_k2b_v029/pc_out/gate_summary_' + $tag + '.txt')
$man = [ordered]@{ task = 'K2_003P01_K2B v0.2.9'; created = (Get-Date -Format o); gate = 'hard_ok'; dist_sha256 = $sha.ToLower(); dist_bytes = $size; config_sha256 = $cfg.ToLower(); zip = 'xfer_k2b029.zip'; files = $items }
$mj = $man | ConvertTo-Json -Depth 6
[IO.File]::WriteAllText("$stg\box_sync_manifest.json", $mj, $ascii); [IO.File]::WriteAllText("$bs\box_sync_manifest.json", $mj, $ascii)
Add-Type -AssemblyName System.IO.Compression.FileSystem
$zp = "$bs\xfer_k2b029.zip"; if (Test-Path $zp) { Remove-Item $zp -Force }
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

$gap = @(); if (-not $botRan) { $gap += 'bot_not_run' } elseif (-not $botOk) { $gap += 'bot_pc_par1_ng(see JSONGATE BOT)' }; if (-not $stOk) { $gap += 'status' }; if ($ctaSlow) { $gap += 'cta_slow_gt180s(see cta_attrib_k2b029.md; numbers not tuned)' }; if (-not $zipOk) { $gap += 'zip_verify' }; if ($code -ne 0) { $gap += ('codex_exit_' + $code) }
if ($gap.Count -gt 0) { Fin 'DONE' ('gaps=' + ($gap -join ',') + ' dist_sha=' + $sha + ' size=' + $size + ' config_sha=' + $cfg + ' zip_verified=' + $okN + '/' + $items.Count) 2 }
Fin 'PASS' ('dist_sha=' + $sha + ' size=' + $size + ' le_2000000=True config_sha=' + $cfg + ' zip_verified=' + $okN + '/' + $items.Count) 0
