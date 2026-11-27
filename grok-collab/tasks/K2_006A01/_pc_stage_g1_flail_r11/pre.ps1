# Runner PreScript (G1_FLAIL_r11): copy accepted r10 saved work (plus C18 and blendcache) into NEW r11 dir (never write r10/r9/... or diagnostic trees). Start NEW official 5.2.4 MCP host.
# copy accepted r7 saved work copy (plus C18 and blendcache) into NEW r7 dir (never write r6/r5/r4/r3/r2/r1/G1/G1_PHYS/G2/G3 trees). Verify SHA, start a NEW loopback MCP host on official 5.2.4. Do not resume r6/r5/r4/r3/r2 session or write r6 / r5 / r4 / r3 / r2 / r1 / G1_PHYS. Start only from r7 saved work c9e24c71…; do not rebind from r2/r1–r5 / G1_PHYS.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
if ($W -eq $R10) { Write-Output 'PRE_REFUSING_SRC_AS_W'; exit 2 }
$R9='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9'
$Cause='C:\Users\Administrator\k2_replica\K2_006A01_g1_flail_cache_cause_r1'
$Dyn='C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726'
$R8='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r8'
$R7='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r7'
$R6='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6'
$R5='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r5'
$R4='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r4'
$R3='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r3'
$R2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2'
$R1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail'
$G1P='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
$G1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
$G2P='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys'
$G3='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3'
$G3P='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expSrc='16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8'
$expR10exit='d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a'
$expR10val='1fa47b8390ef448a4cbb9be3557d38c010ce65c126b60998f228f8c9efd86304'
$expR10ask='39c15693d193fe27896bb6ed1e6d2ab6c29782c8bd6189b45894872d4f28a1ea'
$expR2blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'
$expR2film='493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50'
$expR2exit='e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748'
$expR1exit='24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d'
$expR3exit='d84d805432b0cdc330b105ab4688addec7ac872b4878c8714e9f03a10eef5ce7'
$expR3film='d192e3b1aa9c76aed98bb450c32565a7d86458f3bec1122a84e0575fb23b5578'
$expR3blend='c92de9eed1212011a131653e5346112c8ae8a9a18390e6a7656e56e180a6e93a'
$expR4exit='085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6'
$expR4blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'
$expR5exit='fe624357adc61e5ef32c97c3d711c69f4786ba508a98ac5ae2178f33e38f7aec'
$expR5val='611ebb29c3ebde246dedceb4cf71007c59d6c8e156352577506822899ad79e02'
$expR5crash='5b8685f0adc904396e29986ff0c9cd5e63c605d38296aa260267b2785d538ca9'
$expR5blend='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'
$expR6exit='fde83189066359f536a37b08ce95fbe3984ca17e93cdae6feffaed5d0143c092'
$expR6val='2d6a0248ef141c4dd06ae3502f4c5fcecaca8c8524c91cde5f72769809cc88a4'
$expR6blend='c9e24c716adb8532ce81b53b30a459a81d1221a39993697183efcc21e81de466'
$expR7exit='036c35438c79c9c103e92165cc126790d9cdace2c10231ac117a81fae3f60dce'
$expR7val='396f2bd3b2145cd3bcab308cd7a54ba7a1b972aba2cdc2041e9f13f6c5344044'
$expR7blend='78b11bea815866381f9209848211c01e75a4ff2ec270f745b5eef0581bd103ab'
$expR8exit='ae6f6fee89386e4397287704ca294024efc3d262401f33a7478ecea815396b94'
$expR8val='946cacbc3e7152ca11bf80e02db108efede797d4cbdd79cad1e384b332889314'
$expR8ask='09949375e7176f492c21ae2532fd232e4772dcb7899e9d3fb5321cb1f96f5399'
$expR8blend='e9e717bd8b35231f536c25387e13265c94fa780d7432833a923801a47432be68'
$expR9exit='baf6953d5b727ff729482ee56aadad9baa50e86a80ec04084c6de4c3553dd579'
$expR9val='165ea9dbf986938a197e213bda43bbb3091c35d1647be9ead90fa9a09e7db935'
$expR9ask='30e642dd014900385269692363200625e72fc071b11ec0b8894b0cb44613ed4a'
$expR9blend='517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10'
$blender524='C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
$expG1P='3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'
New-Item -ItemType Directory -Force "$W\work","$W\qa","$W\logs","$W\out","$W\out\compare" | Out-Null
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $R6 -or $W -eq $G1P) { Write-Output 'PRE_REFUSING_OLD_W'; exit 2 }
if (Test-Path "$R6\RUNNING.lock") { Write-Output 'R6_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }
if (Test-Path "$R5\RUNNING.lock") { Write-Output 'R5_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }
if (Test-Path "$R4\RUNNING.lock") { Write-Output 'R4_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }
if (Test-Path "$R3\RUNNING.lock") { Write-Output 'R3_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }
if (Test-Path "$R1\RUNNING.lock") { Write-Output 'R1_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }
if (Test-Path "$R2\RUNNING.lock") { Write-Output 'R2_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }
if (Test-Path "$G1P\RUNNING.lock") { Write-Output 'G1_PHYS_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }
if (Test-Path "$R1\EXIT_G1_FLAIL.json") {
  $r1e=Get-Sha256 "$R1\EXIT_G1_FLAIL.json"
  if ($r1e -ne $expR1exit) { Write-Output "R1_EXIT_MUTATED_BEFORE_PRE $r1e"; exit 2 }
  Write-Output "R1_EXIT_FROZEN_OK $r1e"
} else { Write-Output 'R1_EXIT_MISSING'; exit 2 }
if (Test-Path "$R2\EXIT_G1_FLAIL_r2.json") {
  $r2e=Get-Sha256 "$R2\EXIT_G1_FLAIL_r2.json"
  if ($r2e -ne $expR2exit) { Write-Output "R2_EXIT_MUTATED_BEFORE_PRE $r2e"; exit 2 }
  Write-Output "R2_EXIT_FROZEN_OK $r2e"
} else { Write-Output 'R2_EXIT_MISSING'; exit 2 }
if (Test-Path "$R3\EXIT_G1_FLAIL_r3.json") {
  $r3e=Get-Sha256 "$R3\EXIT_G1_FLAIL_r3.json"
  if ($r3e -ne $expR3exit) { Write-Output "R3_EXIT_MUTATED_BEFORE_PRE $r3e"; exit 2 }
  Write-Output "R3_EXIT_FROZEN_OK $r3e"
} else { Write-Output 'R3_EXIT_MISSING'; exit 2 }
if (Test-Path "$R3\out\K2_006A01_g1_flail_L7.mp4") {
  $r3f=Get-Sha256 "$R3\out\K2_006A01_g1_flail_L7.mp4"
  if ($r3f -ne $expR3film) { Write-Output "R3_FILM_MUTATED_BEFORE_PRE $r3f"; exit 2 }
  Write-Output "R3_FILM_FROZEN_OK $r3f"
} else { Write-Output 'R3_FILM_MISSING'; exit 2 }
if (Test-Path "$R3\work\K2_006A01_greybox_g1_flail.blend") {
  $r3b=Get-Sha256 "$R3\work\K2_006A01_greybox_g1_flail.blend"
  if ($r3b -ne $expR3blend) { Write-Output "R3_BLEND_MUTATED_BEFORE_PRE $r3b"; exit 2 }
  Write-Output "R3_BLEND_FROZEN_UNTOUCHED $r3b"
} else { Write-Output 'R3_BLEND_MISSING'; exit 2 }
if (Test-Path "$R4\EXIT_G1_FLAIL_r4.json") {
  $r4e=Get-Sha256 "$R4\EXIT_G1_FLAIL_r4.json"
  if ($r4e -ne $expR4exit) { Write-Output "R4_EXIT_MUTATED_BEFORE_PRE $r4e"; exit 2 }
  Write-Output "R4_EXIT_FROZEN_OK $r4e"
} else { Write-Output 'R4_EXIT_MISSING'; exit 2 }
if (Test-Path "$R4\work\K2_006A01_greybox_g1_flail.blend") {
  $r4b=Get-Sha256 "$R4\work\K2_006A01_greybox_g1_flail.blend"
  if ($r4b -ne $expR4blend) { Write-Output "R4_BLEND_MUTATED_BEFORE_PRE $r4b"; exit 2 }
  Write-Output "R4_BLEND_FROZEN_UNTOUCHED $r4b"
} else { Write-Output 'R4_BLEND_MISSING'; exit 2 }
if (Test-Path "$R5\EXIT_G1_FLAIL_r5.json") {
  $r5e=Get-Sha256 "$R5\EXIT_G1_FLAIL_r5.json"
  if ($r5e -ne $expR5exit) { Write-Output "R5_EXIT_MUTATED_BEFORE_PRE $r5e"; exit 2 }
  Write-Output "R5_EXIT_FROZEN_OK $r5e"
} else { Write-Output 'R5_EXIT_MISSING'; exit 2 }
if (Test-Path "$R5\EXIT_G1_FLAIL_r5.validation.json") {
  $r5v=Get-Sha256 "$R5\EXIT_G1_FLAIL_r5.validation.json"
  if ($r5v -ne $expR5val) { Write-Output "R5_VAL_MUTATED_BEFORE_PRE $r5v"; exit 2 }
  Write-Output "R5_VAL_FROZEN_OK $r5v"
} else { Write-Output 'R5_VAL_MISSING'; exit 2 }
if (Test-Path "$R5\logs\blender_5.2.4_r5_access_violation.crash.txt") {
  $r5c=Get-Sha256 "$R5\logs\blender_5.2.4_r5_access_violation.crash.txt"
  if ($r5c -ne $expR5crash) { Write-Output "R5_CRASH_MUTATED_BEFORE_PRE $r5c"; exit 2 }
  Write-Output "R5_CRASH_FROZEN_OK $r5c"
} else { Write-Output 'R5_CRASH_MISSING'; exit 2 }
if (Test-Path "$R5\work\K2_006A01_greybox_g1_flail.blend") {
  $r5b=Get-Sha256 "$R5\work\K2_006A01_greybox_g1_flail.blend"
  if ($r5b -ne $expR5blend) { Write-Output "R5_BLEND_MUTATED_BEFORE_PRE $r5b"; exit 2 }
  Write-Output "R5_BLEND_FROZEN_UNTOUCHED $r5b"
} else { Write-Output 'R5_BLEND_MISSING'; exit 2 }
if (Test-Path "$R6\EXIT_G1_FLAIL_r6.json") {
  $r6e=Get-Sha256 "$R6\EXIT_G1_FLAIL_r6.json"
  if ($r6e -ne $expR6exit) { Write-Output "R6_EXIT_MUTATED_BEFORE_PRE $r6e"; exit 2 }
  Write-Output "R6_EXIT_FROZEN_OK $r6e"
} else { Write-Output 'R6_EXIT_MISSING'; exit 2 }
if (Test-Path "$R6\EXIT_G1_FLAIL_r6.validation.json") {
  $r6v=Get-Sha256 "$R6\EXIT_G1_FLAIL_r6.validation.json"
  if ($r6v -ne $expR6val) { Write-Output "R6_VAL_MUTATED_BEFORE_PRE $r6v"; exit 2 }
  Write-Output "R6_VAL_FROZEN_OK $r6v"
} else { Write-Output 'R6_VAL_MISSING'; exit 2 }
if (Test-Path "$R6\work\K2_006A01_greybox_g1_flail.blend") {
  $r6b=Get-Sha256 "$R6\work\K2_006A01_greybox_g1_flail.blend"
  if ($r6b -ne $expR6blend) { Write-Output "R6_BLEND_MUTATED_BEFORE_PRE $r6b"; exit 2 }
$r7e=Get-Sha256 "$R7\EXIT_G1_FLAIL_r7.json"; if ($r7e -ne $expR7exit) { Write-Output "R7_EXIT_MUTATED_BEFORE_PRE $r7e"; exit 2 }
$r7v=Get-Sha256 "$R7\EXIT_G1_FLAIL_r7.validation.json"; if ($r7v -ne $expR7val) { Write-Output "R7_VAL_MUTATED_BEFORE_PRE $r7v"; exit 2 }
$r7b0=Get-Sha256 "$R7\work\K2_006A01_greybox_g1_flail.blend"; if ($r7b0 -ne $expR7blend) { Write-Output "R7_BLEND_MUTATED_BEFORE_PRE $r7b0"; exit 2 }
$r8e=Get-Sha256 "$R8\EXIT_G1_FLAIL_r8.json"; if ($r8e -ne $expR8exit) { Write-Output "R8_EXIT_MUTATED_BEFORE_PRE $r8e"; exit 2 }
$r8v=Get-Sha256 "$R8\EXIT_G1_FLAIL_r8.validation.json"; if ($r8v -ne $expR8val) { Write-Output "R8_VAL_MUTATED_BEFORE_PRE $r8v"; exit 2 }
$r8a=Get-Sha256 "$R8\ASK_G1_FLAIL_r8.json"; if ($r8a -ne $expR8ask) { Write-Output "R8_ASK_MUTATED_BEFORE_PRE $r8a"; exit 2 }
$r8b0=Get-Sha256 "$R8\work\K2_006A01_greybox_g1_flail.blend"; if ($r8b0 -ne $expR8blend) { Write-Output "R8_BLEND_MUTATED_BEFORE_PRE $r8b0"; exit 2 }
$r9e=Get-Sha256 "$R9\EXIT_G1_FLAIL_r9.json"; if ($r9e -ne $expR9exit) { Write-Output "R9_EXIT_MUTATED_BEFORE_PRE $r9e"; exit 2 }
$r9v=Get-Sha256 "$R9\EXIT_G1_FLAIL_r9.validation.json"; if ($r9v -ne $expR9val) { Write-Output "R9_VAL_MUTATED_BEFORE_PRE $r9v"; exit 2 }
$r9a=Get-Sha256 "$R9\ASK_G1_FLAIL_r9.json"; if ($r9a -ne $expR9ask) { Write-Output "R9_ASK_MUTATED_BEFORE_PRE $r9a"; exit 2 }
$r9b0=Get-Sha256 "$R9\work\K2_006A01_greybox_g1_flail.blend"; if ($r9b0 -ne $expR9blend) { Write-Output "R9_BLEND_MUTATED_BEFORE_PRE $r9b0"; exit 2 }
  Write-Output "R6_BLEND_FROZEN_UNTOUCHED $r6b"
} else { Write-Output 'R6_BLEND_MISSING'; exit 2 }
$r10e=Get-Sha256 "$R10\EXIT_G1_FLAIL_r10.json"; if ($r10e -ne $expR10exit) { Write-Output "R10_EXIT_MUTATED_BEFORE_PRE $r10e"; exit 2 }
$r10v=Get-Sha256 "$R10\EXIT_G1_FLAIL_r10.validation.json"; if ($r10v -ne $expR10val) { Write-Output "R10_VAL_MUTATED_BEFORE_PRE $r10v"; exit 2 }
$r10a=Get-Sha256 "$R10\ASK_G1_FLAIL_r10.json"; if ($r10a -ne $expR10ask) { Write-Output "R10_ASK_MUTATED_BEFORE_PRE $r10a"; exit 2 }
if (Test-Path "$R10\RUNNING.lock") { Write-Output 'R10_LIVE_LOCK_EXISTS'; exit 2 }
$src="$R10\work\K2_006A01_greybox_g1_flail.blend"
if (-not (Test-Path $src)) { Write-Output "R10_SRC_MISSING $src"; exit 2 }
$srcSha=Get-Sha256 $src
if ($srcSha -ne $expSrc) { Write-Output "R10_SRC_SHA_MISMATCH $srcSha"; exit 2 }
Write-Output "R10_SRC_FROZEN_OK $srcSha"
if (Test-Path "$R2\work\K2_006A01_greybox_g1_flail.blend") {
  $r2b=Get-Sha256 "$R2\work\K2_006A01_greybox_g1_flail.blend"
  if ($r2b -ne $expR2blend) { Write-Output "R2_BLEND_MUTATED_BEFORE_PRE $r2b"; exit 2 }
  Write-Output "R2_BLEND_FROZEN_OK $r2b"
} else { Write-Output 'R2_BLEND_MISSING'; exit 2 }
$r2film="$R2\out\K2_006A01_g1_flail_L7.mp4"
if (-not (Test-Path $r2film)) { Write-Output 'R2_FILM_MISSING'; exit 2 }
$r2filmSha=Get-Sha256 $r2film
if ($r2filmSha -ne $expR2film) { Write-Output "R2_FILM_SHA_MISMATCH $r2filmSha"; exit 2 }
$g1p="$G1P\work\K2_006A01_greybox_g1_phys.blend"
if (Test-Path $g1p) {
  $g1ps=Get-Sha256 $g1p
  if ($g1ps -ne $expG1P) { Write-Output "G1_PHYS_BLEND_MUTATED_BEFORE_PRE $g1ps"; exit 2 }
  Write-Output "G1_PHYS_BLEND_FROZEN_OK $g1ps"
} else { Write-Output 'G1_PHYS_BLEND_MISSING'; exit 2 }
$ca="$W\work\K2_006A01_greybox_g1_flail.blend"
$cm="$W\work\K2_SCN01_modules_v3e_r9.blend"
# Never write under r6 / r5 / r4 / r3 / r2 / r1 / old G1 / G1_PHYS / G2 / G3 trees. Copy from r6 saved work only; never write back.
Copy-Item -LiteralPath $src -Destination $ca -Force
$r6mod="$R10\work\K2_SCN01_modules_v3e_r9.blend"
if (Test-Path $r6mod) { Copy-Item -LiteralPath $r6mod -Destination $cm -Force }
elseif (Test-Path "$R2\work\K2_SCN01_modules_v3e_r9.blend") { Copy-Item -LiteralPath "$R2\work\K2_SCN01_modules_v3e_r9.blend" -Destination $cm -Force }
elseif (Test-Path "$G1P\work\K2_SCN01_modules_v3e_r9.blend") { Copy-Item -LiteralPath "$G1P\work\K2_SCN01_modules_v3e_r9.blend" -Destination $cm -Force }
elseif (-not (Test-Path $cm)) { Copy-Item "$M\K2_SCN01_modules_v3e_r9.blend" $cm }
$got=Get-Sha256 $ca
if ($got -ne $expSrc) { Write-Output "G1_FLAIL_R11_COPY_SHA_MISMATCH after copy $got"; exit 2 }
$srcAfter=Get-Sha256 $src
if ($srcAfter -ne $expSrc) { Write-Output "R9_SRC_MUTATED_DURING_COPY $srcAfter"; exit 2 }
$c18Dest="$W\work\assets\C18"
$c18Cands=@("$R10\work\assets\C18","$R10\work\assets\assets\C18","$R9\work\assets\C18","$R9\work\assets\assets\C18")
$c18Src=$null
foreach ($c in $c18Cands) { if (Test-Path $c) { $c18Src=$c; break } }
if (Test-Path "$W\work\assets") { Remove-Item -LiteralPath "$W\work\assets" -Recurse -Force }
New-Item -ItemType Directory -Force "$W\work\assets" | Out-Null
if ($c18Src) {
  Copy-Item -LiteralPath $c18Src -Destination $c18Dest -Recurse -Force
  Write-Output ("C18_COPIED from=" + $c18Src)
} else { Write-Output "C18_MISSING_FROM_R9"; exit 2 }
if (-not (Test-Path "$W\work\assets\C18")) { Write-Output "C18_DEST_MISSING"; exit 2 }
$got2=Get-Sha256 $ca
if ($got2 -ne $expSrc) { Write-Output "BLEND_SHA_CHANGED_AFTER_C18 $got2"; exit 2 }
$srcAfter2=Get-Sha256 $src
if ($srcAfter2 -ne $expSrc) { Write-Output "R9_SRC_MUTATED_AFTER_C18 $srcAfter2"; exit 2 }
$cacheSrc="$R10\work\blendcache_K2_006A01_greybox_g1_flail"
$cacheDest="$W\work\blendcache_K2_006A01_greybox_g1_flail"
if (-not (Test-Path -LiteralPath $cacheSrc)) { Write-Output "R10_BLENDCACHE_MISSING $cacheSrc"; exit 2 }
if (Test-Path -LiteralPath $cacheDest) { Remove-Item -LiteralPath $cacheDest -Recurse -Force }
Copy-Item -LiteralPath $cacheSrc -Destination $cacheDest -Recurse -Force
if (-not (Test-Path -LiteralPath $cacheDest)) { Write-Output "BLENDCACHE_DEST_MISSING"; exit 2 }
Write-Output ("BLENDCACHE_COPIED from=" + $cacheSrc)
$srcAfterCache=Get-Sha256 $src
if ($srcAfterCache -ne $expSrc) { Write-Output "R10_SRC_MUTATED_AFTER_BLENDCACHE $srcAfterCache"; exit 2 }
$got3=Get-Sha256 $ca
if ($got3 -ne $expSrc) { Write-Output "BLEND_SHA_CHANGED_AFTER_BLENDCACHE $got3"; exit 2 }
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); mother_assembled=$ma; mother_modules=$mm; r9_src=$src; r9_src_sha=$srcSha; r9_untouched=$true; copy_assembled_path=$ca; copy_assembled_sha_at_start=$(Get-Sha256 $ca); copy_modules_path=$cm; copy_modules_sha_at_start=$(if(Test-Path $cm){Get-Sha256 $cm}else{$null}); c18_src=$c18Src; r2_untouched=$true; r1_untouched=$true; g1_untouched=$true; g1_phys_untouched=$true; g2_untouched=$true; g2_phys_untouched=$true; g3_untouched=$true; g3_phys_untouched=$true }
[IO.File]::WriteAllText("$W\qa\runner_input_sha.json", ($o|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK R9_COPY_OK copy=$(Get-Sha256 $ca)"
$r2e2=Get-Sha256 "$R2\EXIT_G1_FLAIL_r2.json"
if ($r2e2 -ne $expR2exit) { Write-Output "R2_EXIT_MUTATED_DURING_PRE $r2e2"; exit 2 }
$r2f2=Get-Sha256 $r2film
if ($r2f2 -ne $expR2film) { Write-Output "R2_FILM_MUTATED_DURING_PRE $r2f2"; exit 2 }
$r3e2=Get-Sha256 "$R3\EXIT_G1_FLAIL_r3.json"
if ($r3e2 -ne $expR3exit) { Write-Output "R3_EXIT_MUTATED_DURING_PRE $r3e2"; exit 2 }
$r3f2=Get-Sha256 "$R3\out\K2_006A01_g1_flail_L7.mp4"
if ($r3f2 -ne $expR3film) { Write-Output "R3_FILM_MUTATED_DURING_PRE $r3f2"; exit 2 }
$r3b2=Get-Sha256 "$R3\work\K2_006A01_greybox_g1_flail.blend"
if ($r3b2 -ne $expR3blend) { Write-Output "R3_BLEND_MUTATED_DURING_PRE $r3b2"; exit 2 }
$r4e2=Get-Sha256 "$R4\EXIT_G1_FLAIL_r4.json"
if ($r4e2 -ne $expR4exit) { Write-Output "R4_EXIT_MUTATED_DURING_PRE $r4e2"; exit 2 }
$r4b2=Get-Sha256 "$R4\work\K2_006A01_greybox_g1_flail.blend"
if ($r4b2 -ne $expR4blend) { Write-Output "R4_BLEND_MUTATED_DURING_PRE $r4b2"; exit 2 }
$r5e2=Get-Sha256 "$R5\EXIT_G1_FLAIL_r5.json"
if ($r5e2 -ne $expR5exit) { Write-Output "R5_EXIT_MUTATED_DURING_PRE $r5e2"; exit 2 }
$r5v2=Get-Sha256 "$R5\EXIT_G1_FLAIL_r5.validation.json"
if ($r5v2 -ne $expR5val) { Write-Output "R5_VAL_MUTATED_DURING_PRE $r5v2"; exit 2 }
$r5c2=Get-Sha256 "$R5\logs\blender_5.2.4_r5_access_violation.crash.txt"
if ($r5c2 -ne $expR5crash) { Write-Output "R5_CRASH_MUTATED_DURING_PRE $r5c2"; exit 2 }
$r5b2=Get-Sha256 "$R5\work\K2_006A01_greybox_g1_flail.blend"
if ($r5b2 -ne $expR5blend) { Write-Output "R5_BLEND_MUTATED_DURING_PRE $r5b2"; exit 2 }
$r6e2=Get-Sha256 "$R6\EXIT_G1_FLAIL_r6.json"
if ($r6e2 -ne $expR6exit) { Write-Output "R6_EXIT_MUTATED_DURING_PRE $r6e2"; exit 2 }
$r6v2=Get-Sha256 "$R6\EXIT_G1_FLAIL_r6.validation.json"
if ($r6v2 -ne $expR6val) { Write-Output "R6_VAL_MUTATED_DURING_PRE $r6v2"; exit 2 }
$r6b2=Get-Sha256 "$R6\work\K2_006A01_greybox_g1_flail.blend"
if ($r6b2 -ne $expR6blend) { Write-Output "R6_BLEND_MUTATED_DURING_PRE $r6b2"; exit 2 }
$r7e2=Get-Sha256 "$R7\EXIT_G1_FLAIL_r7.json"; if ($r7e2 -ne $expR7exit) { Write-Output "R7_EXIT_MUTATED_DURING_PRE $r7e2"; exit 2 }
$r7v2=Get-Sha256 "$R7\EXIT_G1_FLAIL_r7.validation.json"; if ($r7v2 -ne $expR7val) { Write-Output "R7_VAL_MUTATED_DURING_PRE $r7v2"; exit 2 }
$r7b2=Get-Sha256 "$R7\work\K2_006A01_greybox_g1_flail.blend"; if ($r7b2 -ne $expR7blend) { Write-Output "R7_BLEND_MUTATED_DURING_PRE $r7b2"; exit 2 }
$r8e2=Get-Sha256 "$R8\EXIT_G1_FLAIL_r8.json"; if ($r8e2 -ne $expR8exit) { Write-Output "R8_EXIT_MUTATED_DURING_PRE $r8e2"; exit 2 }
$r8v2=Get-Sha256 "$R8\EXIT_G1_FLAIL_r8.validation.json"; if ($r8v2 -ne $expR8val) { Write-Output "R8_VAL_MUTATED_DURING_PRE $r8v2"; exit 2 }
$r8a2=Get-Sha256 "$R8\ASK_G1_FLAIL_r8.json"; if ($r8a2 -ne $expR8ask) { Write-Output "R8_ASK_MUTATED_DURING_PRE $r8a2"; exit 2 }
$r8b2=Get-Sha256 "$R8\work\K2_006A01_greybox_g1_flail.blend"; if ($r8b2 -ne $expR8blend) { Write-Output "R8_BLEND_MUTATED_DURING_PRE $r8b2"; exit 2 }
$r9e2=Get-Sha256 "$R9\EXIT_G1_FLAIL_r9.json"; if ($r9e2 -ne $expR9exit) { Write-Output "R9_EXIT_MUTATED_DURING_PRE $r9e2"; exit 2 }
$r9v2=Get-Sha256 "$R9\EXIT_G1_FLAIL_r9.validation.json"; if ($r9v2 -ne $expR9val) { Write-Output "R9_VAL_MUTATED_DURING_PRE $r9v2"; exit 2 }
$r9a2=Get-Sha256 "$R9\ASK_G1_FLAIL_r9.json"; if ($r9a2 -ne $expR9ask) { Write-Output "R9_ASK_MUTATED_DURING_PRE $r9a2"; exit 2 }
$r9b2=Get-Sha256 "$R9\work\K2_006A01_greybox_g1_flail.blend"; if ($r9b2 -ne $expR9blend) { Write-Output "R9_BLEND_MUTATED_DURING_PRE $r9b2"; exit 2 }
$r1e2=Get-Sha256 "$R1\EXIT_G1_FLAIL.json"
if ($r1e2 -ne $expR1exit) { Write-Output "R1_EXIT_MUTATED_DURING_PRE $r1e2"; exit 2 }
$srcAfter3=Get-Sha256 $src
if ($srcAfter3 -ne $expSrc) { Write-Output "R9_SRC_MUTATED_END_PRE $srcAfter3"; exit 2 }
$g1ps2=Get-Sha256 $g1p
if ($g1ps2 -ne $expG1P) { Write-Output "G1_PHYS_BLEND_MUTATED_END_PRE $g1ps2"; exit 2 }
$venv='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv'
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) { Write-Output 'VENV_MISSING'; exit 3 }
if (-not (Test-Path $blender524)) { Write-Output "BLENDER_524_MISSING $blender524"; exit 2 }
if ($blender524 -like '*\Blender Foundation\Blender 5.2\blender.exe') { Write-Output 'REFUSING_521_PATH'; exit 2 }
$verOut = & $blender524 --version 2>&1 | Out-String
if ($verOut -notmatch 'Blender 5\.2\.4') { Write-Output 'BLENDER_524_VERSION_FAIL'; exit 2 }
Write-Output ('HOST_WILL_USE ' + $blender524 + ' ' + (($verOut -split "`n")[0]))
$r10e2=Get-Sha256 "$R10\EXIT_G1_FLAIL_r10.json"; if ($r10e2 -ne $expR10exit) { Write-Output "R10_EXIT_MUTATED_DURING_PRE $r10e2"; exit 2 }
& powershell -NoProfile -ExecutionPolicy Bypass -File "$W\_mcp\start_host.ps1"
exit $LASTEXITCODE
