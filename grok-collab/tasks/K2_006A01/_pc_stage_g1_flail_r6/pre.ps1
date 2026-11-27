# Runner PreScript (G1_FLAIL_r6): copy accepted r2 work copy into NEW r6 dir (never write r5/r4/r3/r2/r1/G1/G1_PHYS/G2/G3 trees). Verify SHA, start a NEW loopback MCP host on official 5.2.4. Do not resume r5/r4/r3/r2 session or copy from r5 / r4 / r3 / G1_PHYS / r1. Do not use r3 work copy c92de9ee… or r4/r5 tree.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6'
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
$expSrc='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'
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
$blender524='C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
$expG1P='3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'
New-Item -ItemType Directory -Force "$W\work","$W\qa","$W\logs","$W\out","$W\out\compare" | Out-Null
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
if ($W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $G1P) { Write-Output 'PRE_REFUSING_OLD_W'; exit 2 }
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
$src="$R2\work\K2_006A01_greybox_g1_flail.blend"
if (-not (Test-Path $src)) { Write-Output "R2_COPY_MISSING $src"; exit 2 }
$srcSha=Get-Sha256 $src
if ($srcSha -ne $expSrc) { Write-Output "R2_COPY_SHA_MISMATCH $srcSha"; exit 2 }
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
# Never write under r5 / r4 / r3 / r2 / r1 / old G1 / G1_PHYS / G2 / G3 trees. Never copy from r5 / r4 / r3 work blend.
Copy-Item -LiteralPath $src -Destination $ca -Force
$r2mod="$R2\work\K2_SCN01_modules_v3e_r9.blend"
if (Test-Path $r2mod) { Copy-Item -LiteralPath $r2mod -Destination $cm -Force }
elseif (Test-Path "$G1P\work\K2_SCN01_modules_v3e_r9.blend") { Copy-Item -LiteralPath "$G1P\work\K2_SCN01_modules_v3e_r9.blend" -Destination $cm -Force }
elseif (-not (Test-Path $cm)) { Copy-Item "$M\K2_SCN01_modules_v3e_r9.blend" $cm }
$got=Get-Sha256 $ca
if ($got -ne $expSrc) { Write-Output "G1_FLAIL_R6_COPY_SHA_MISMATCH after copy $got"; exit 2 }
$srcAfter=Get-Sha256 $src
if ($srcAfter -ne $expSrc) { Write-Output "R2_SRC_MUTATED_DURING_COPY $srcAfter"; exit 2 }
$c18Dest="$W\work\assets\C18"
$c18Cands=@("$R2\work\assets\C18","$R2\work\assets\assets\C18")
$c18Src=$null
foreach ($c in $c18Cands) { if (Test-Path $c) { $c18Src=$c; break } }
if (Test-Path "$W\work\assets") { Remove-Item -LiteralPath "$W\work\assets" -Recurse -Force }
New-Item -ItemType Directory -Force "$W\work\assets" | Out-Null
if ($c18Src) {
  Copy-Item -LiteralPath $c18Src -Destination $c18Dest -Recurse -Force
  Write-Output ("C18_COPIED from=" + $c18Src)
} else { Write-Output "C18_MISSING_FROM_R2"; exit 2 }
if (-not (Test-Path "$W\work\assets\C18")) { Write-Output "C18_DEST_MISSING"; exit 2 }
$got2=Get-Sha256 $ca
if ($got2 -ne $expSrc) { Write-Output "BLEND_SHA_CHANGED_AFTER_C18 $got2"; exit 2 }
$srcAfter2=Get-Sha256 $src
if ($srcAfter2 -ne $expSrc) { Write-Output "R2_SRC_MUTATED_AFTER_C18 $srcAfter2"; exit 2 }
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); mother_assembled=$ma; mother_modules=$mm; r2_src=$src; r2_src_sha=$srcSha; copy_assembled_path=$ca; copy_assembled_sha_at_start=$got2; copy_modules_path=$cm; copy_modules_sha_at_start=$(if(Test-Path $cm){Get-Sha256 $cm}else{$null}); c18_src=$c18Src; r2_untouched=$true; r1_untouched=$true; g1_untouched=$true; g1_phys_untouched=$true; g2_untouched=$true; g2_phys_untouched=$true; g3_untouched=$true; g3_phys_untouched=$true }
[IO.File]::WriteAllText("$W\qa\runner_input_sha.json", ($o|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK R2_COPY_OK copy=$got2"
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
$r1e2=Get-Sha256 "$R1\EXIT_G1_FLAIL.json"
if ($r1e2 -ne $expR1exit) { Write-Output "R1_EXIT_MUTATED_DURING_PRE $r1e2"; exit 2 }
$srcAfter3=Get-Sha256 $src
if ($srcAfter3 -ne $expSrc) { Write-Output "R2_SRC_MUTATED_END_PRE $srcAfter3"; exit 2 }
$g1ps2=Get-Sha256 $g1p
if ($g1ps2 -ne $expG1P) { Write-Output "G1_PHYS_BLEND_MUTATED_END_PRE $g1ps2"; exit 2 }
$venv='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv'
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) { Write-Output 'VENV_MISSING'; exit 3 }
if (-not (Test-Path $blender524)) { Write-Output "BLENDER_524_MISSING $blender524"; exit 2 }
if ($blender524 -like '*\Blender Foundation\Blender 5.2\blender.exe') { Write-Output 'REFUSING_521_PATH'; exit 2 }
$verOut = & $blender524 --version 2>&1 | Out-String
if ($verOut -notmatch 'Blender 5\.2\.4') { Write-Output 'BLENDER_524_VERSION_FAIL'; exit 2 }
Write-Output ('HOST_WILL_USE ' + $blender524 + ' ' + (($verOut -split "`n")[0]))
& powershell -NoProfile -ExecutionPolicy Bypass -File "$W\_mcp\start_host.ps1"
exit $LASTEXITCODE
