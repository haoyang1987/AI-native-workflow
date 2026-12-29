# Install G1_FLAIL_r11 tree from _g1_flail_r11_stage + verified refs. Does not start Blender or copy the work blend (pre.ps1 does that). Never writes r6 K2_006A01_greybox_g1_flail_r6, r5 K2_006A01_greybox_g1_flail_r5, r4 K2_006A01_greybox_g1_flail_r4, r3 K2_006A01_greybox_g1_flail_r3, r2 K2_006A01_greybox_g1_flail_r2, r1 K2_006A01_greybox_g1_flail, or greybox_g1_phys.
# Does NOT write RUNNING.lock (the runner writes it after launch, with PID and heartbeat).
# Must not write into greybox_g1 / greybox_g1_phys / greybox_g2 / greybox_g2_phys / greybox_g3 / greybox_g3_phys / r1 greybox_g1_flail / r2 greybox_g1_flail_r2 / r3 greybox_g1_flail_r3 / r4 greybox_g1_flail_r4 / r5 greybox_g1_flail_r5 / r6 greybox_g1_flail_r6 / stitch trees.
# Host blender must be official portable 5.2.4; never overwrite/uninstall or use 5.2.1.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_g1_flail_r11_stage'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
$R9='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9'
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
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }

$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expSrc='d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2'
$expBrief='5261b24dd6903ffab716653b139bad248b2490af6700f4bd8e38a55a7c5ab1d0'
$expAgents='d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$expTask='aeff30d30235088d04738250a509f165a96e007ff0801f892990e6d7dbbed75c'
$expSkill='6b440d7188acec76b7b943e0a634e0bfda7e2d40054f931c2f96f93901aa6e3b'
$expGrey='e33af2a4fa7441e30ad2fb15f8691abc033ddaff962a5c2e48c918288158f16e'
$expR10exit='d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a'
$expR10val='1fa47b8390ef448a4cbb9be3557d38c010ce65c126b60998f228f8c9efd86304'
$expR10ask='39c15693d193fe27896bb6ed1e6d2ab6c29782c8bd6189b45894872d4f28a1ea'
$expR10blend='16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8'
$expRef='42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671'
$expScript='2470b1a53a23bb3140c9770aaa5c158c0f7d89510dce818b7bd3f2eef21eb1c1'
$expG1Pblend='3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'
$expG1Pfilm='80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'
$expG1Pexit='db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c'
$expG1PexitG5='58dc182cd86394d752f59f0e845a9a3d3cd40214b5067afde26e5c019688656c'
$expG1Pcam='a487f6ebeaa0a58a5ad52d0a2c6f6db67d847c5c83c6189daf4109a4e084f2ca'
$expShot='a977e47f3eae1e3e5f85d1a76e0820432732c4d971246e6e2592a842e6b56975'
$expR2film='493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50'
$expR2exit='e96af016f5339ab3bbdaef45019372c6097596a9e4074894611fd0c83f9ce748'
$expR2val='feb9e981f64833a899ebc8fb1b5d601ece6ac44727f1ce191be114fe2247e83f'
$expR2status='9b7d86be9f6fd3c80826f5cd3cb1a42b0488f08c7db06673dfa19ebe9bd1b47c'
$expR1exit='24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d'
$expR1val='b5515af803fb53ed71ccc349c867c955c3d370044ee55f102a88975c537a0998'
$expR1status='8618c0663c93e9908ffcaaf1fb3642fa61abbbb9c94801e10dd684289108fd3e'
$expR1bak='c7b64ef289fa8b13eee40126918de2cf1d9c5b79a72eee46ab3808e293ee5f00'
$expR3exit='d84d805432b0cdc330b105ab4688addec7ac872b4878c8714e9f03a10eef5ce7'
$expR3film='d192e3b1aa9c76aed98bb450c32565a7d86458f3bec1122a84e0575fb23b5578'
$expR3blend='c92de9eed1212011a131653e5346112c8ae8a9a18390e6a7656e56e180a6e93a'
$expR3val='94b901a2387f5111fd5eec25496e316f245dee301f238fa855b7c2d1974a5920'
$expR4exit='085c625445b778ab7fc7f712e9f326765284a941407f4f07de22a2987ed9ecf6'
$expR4val='d39e448b8bad23fc49f3a29d7a6df5c4619d850d13b13178920176ec0651e05d'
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
$expR6script='3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902'
$expProv='06d17114bca64474e2d5146339e869fbf86a4b060f6a98ebfd979adace3aa986'
$expZip='bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c'
$blender524='C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
$zip524='C:\Users\Administrator\blender\blender-5.2.4-windows-x64.zip'
$old521='C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'

if ($W -eq $R10 -or $W -eq $R1 -or $W -eq $R2 -or $W -eq $R3 -or $W -eq $R4 -or $W -eq $R5 -or $W -eq $R6 -or $W -eq $R7 -or $W -eq $R8 -or $W -eq $R9 -or $W -eq $G1P) { Write-Output 'SETUP_REFUSING_OLD_W'; exit 2 }
if (Test-Path "$W\RUNNING.lock") { Write-Output 'W_LOCK_EXISTS_ABORT'; exit 2 }
if (Test-Path "$R10\RUNNING.lock") { Write-Output 'R10_LOCK_EXISTS'; exit 2 }
if (Test-Path $W) { Write-Output ("W_ALREADY_EXISTS abort: " + $W); exit 2 }
if (Test-Path "$R9\RUNNING.lock") { Write-Output 'R9_LOCK_EXISTS'; exit 2 }
if (Test-Path "$R8\RUNNING.lock") { Write-Output 'R8_LOCK_EXISTS'; exit 2 }
if (Test-Path "$R7\RUNNING.lock") { Write-Output 'R7_LOCK_EXISTS'; exit 2 }
if (Test-Path "$R6\RUNNING.lock") { Write-Output 'R6_LOCK_EXISTS'; exit 2 }
if (Test-Path "$R5\RUNNING.lock") { Write-Output 'R5_LOCK_EXISTS'; exit 2 }
if (Test-Path "$R4\RUNNING.lock") { Write-Output 'R4_LOCK_EXISTS'; exit 2 }
if (Test-Path "$R3\RUNNING.lock") { Write-Output 'R3_LOCK_EXISTS'; exit 2 }
if (Test-Path "$R2\RUNNING.lock") { Write-Output 'R2_LOCK_EXISTS'; exit 2 }
if (Test-Path "$R1\RUNNING.lock") { Write-Output 'R1_LOCK_EXISTS'; exit 2 }
if (Test-Path $W) {
  if ((Test-Path "$W\work\K2_006A01_greybox_g1_flail.blend") -or (Test-Path "$W\EXIT_G1_FLAIL_r10.json") -or (Test-Path "$W\EXIT_G1_FLAIL_r6.json") -or (Test-Path "$W\EXIT_G1_FLAIL_r5.json") -or (Test-Path "$W\EXIT_G1_FLAIL_r4.json") -or (Test-Path "$W\EXIT_G1_FLAIL_r3.json") -or (Test-Path "$W\EXIT_G1_FLAIL_r2.json") -or (Test-Path "$W\EXIT_G1_FLAIL.json")) {
    Write-Output "W_ALREADY_HAS_WORK abort to avoid overwrite: $W"
    exit 2
  }
}
New-Item -ItemType Directory -Force "$W","$W\work","$W\qa","$W\logs","$W\out","$W\out\compare","$W\ref","$W\ref\layouts","$W\_rules","$W\_runner","$W\_mcp","$W\_mcp\state" | Out-Null

function Copy-Stage([string]$rel, [string]$dest, [string]$exp=$null) {
  $src = Join-Path $Stage $rel
  if (-not (Test-Path $src)) { throw "STAGE_MISSING $src" }
  $dir = Split-Path $dest -Parent
  New-Item -ItemType Directory -Force $dir | Out-Null
  Copy-Item -LiteralPath $src -Destination $dest -Force
  $g = Get-Sha256 $dest
  if ($exp -and ($g -ne $exp)) { throw "STAGE_SHA_MISMATCH $dest $g != $exp" }
  Write-Output ("STAGE_OK $dest $g")
  return $g
}

Write-Output '=== SETUP BLENDER 5.2.4 CHECK (before packing W) ==='
if (-not (Test-Path $blender524)) { Write-Output "BLENDER_524_MISSING $blender524"; exit 2 }
if ($blender524 -like '*\Blender Foundation\Blender 5.2\blender.exe') { Write-Output 'REFUSING_521_PATH'; exit 2 }
if (-not (Test-Path $zip524)) { Write-Output "BLENDER_524_ZIP_MISSING $zip524"; exit 2 }
$zipSha=Get-Sha256 $zip524
if ($zipSha -ne $expZip) { Write-Output "BLENDER_524_ZIP_SHA_MISMATCH $zipSha"; exit 2 }
Write-Output "BLENDER_524_ZIP_OK $zipSha"
$verOut = & $blender524 --version 2>&1 | Out-String
Write-Output $verOut.Trim()
if ($verOut -notmatch 'Blender 5\.2\.4') { Write-Output 'BLENDER_524_VERSION_FAIL'; exit 2 }
if (Test-Path $old521) { Write-Output ("OLD_521_PRESENT_UNTOUCHED_SHA=" + (Get-Sha256 $old521)) }
Write-Output '=== SETUP PRE-SHA mother / r2 / r1 / r4 / G1_PHYS (must already match, do not write) ==='
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
Write-Output "MOTHER_OK a=$ma m=$mm"

foreach ($row in @(
  @("$R2\work\K2_006A01_greybox_g1_flail.blend",$expSrc,'R2_BLEND'),
  @("$R2\out\K2_006A01_g1_flail_L7.mp4",$expR2film,'R2_FILM'),
  @("$R2\EXIT_G1_FLAIL_r2.json",$expR2exit,'R2_EXIT'),
  @("$R2\EXIT_G1_FLAIL_r2.validation.json",$expR2val,'R2_VAL'),
  @("$R2\STATUS.md",$expR2status,'R2_STATUS'),
  @("$R3\EXIT_G1_FLAIL_r3.json",$expR3exit,'R3_EXIT'),
  @("$R3\out\K2_006A01_g1_flail_L7.mp4",$expR3film,'R3_FILM'),
  @("$R3\work\K2_006A01_greybox_g1_flail.blend",$expR3blend,'R3_BLEND'),
  @("$R3\EXIT_G1_FLAIL_r3.validation.json",$expR3val,'R3_VAL'),
  @("$R4\EXIT_G1_FLAIL_r4.json",$expR4exit,'R4_EXIT'),
  @("$R4\EXIT_G1_FLAIL_r4.validation.json",$expR4val,'R4_VAL'),
  @("$R4\work\K2_006A01_greybox_g1_flail.blend",$expR4blend,'R4_BLEND'),
  @("$R5\EXIT_G1_FLAIL_r5.json",$expR5exit,'R5_EXIT'),
  @("$R5\EXIT_G1_FLAIL_r5.validation.json",$expR5val,'R5_VAL'),
  @("$R5\logs\blender_5.2.4_r5_access_violation.crash.txt",$expR5crash,'R5_CRASH'),
  @("$R5\work\K2_006A01_greybox_g1_flail.blend",$expR5blend,'R5_BLEND'),
  @("$R6\EXIT_G1_FLAIL_r6.json",$expR6exit,'R6_EXIT'),
  @("$R6\EXIT_G1_FLAIL_r6.validation.json",$expR6val,'R6_VAL'),
  @("$R6\work\K2_006A01_greybox_g1_flail.blend",$expR6blend,'R6_BLEND'),
  @("$R7\EXIT_G1_FLAIL_r7.json",$expR7exit,'R7_EXIT'),
  @("$R7\EXIT_G1_FLAIL_r7.validation.json",$expR7val,'R7_VAL'),
  @("$R7\work\K2_006A01_greybox_g1_flail.blend",$expR7blend,'R7_BLEND'),
  @("$R8\EXIT_G1_FLAIL_r8.json",$expR8exit,'R8_EXIT'),
  @("$R8\EXIT_G1_FLAIL_r8.validation.json",$expR8val,'R8_VAL'),
  @("$R8\ASK_G1_FLAIL_r8.json",$expR8ask,'R8_ASK'),
  @("$R8\work\K2_006A01_greybox_g1_flail.blend",$expR8blend,'R8_BLEND'),
  @("$R9\EXIT_G1_FLAIL_r9.json",$expR9exit,'R9_EXIT'),
  @("$R9\EXIT_G1_FLAIL_r9.validation.json",$expR9val,'R9_VAL'),
  @("$R9\ASK_G1_FLAIL_r9.json",$expR9ask,'R9_ASK'),
  @("$R9\work\K2_006A01_greybox_g1_flail.blend",$expR9blend,'R9_BLEND'),
  @("$R1\EXIT_G1_FLAIL.json",$expR1exit,'R1_EXIT'),
  @("$R1\EXIT_G1_FLAIL.validation.json",$expR1val,'R1_VAL'),
  @("$R1\STATUS.md",$expR1status,'R1_STATUS'),
  @("$R1\EXIT_G1_FLAIL.json.bak_20261113_234157",$expR1bak,'R1_EXIT_BAK'),
  @("$G1P\work\K2_006A01_greybox_g1_phys.blend",$expG1Pblend,'G1_PHYS_BLEND'),
  @("$G1P\EXIT_G1_PHYS.json",$expG1Pexit,'G1_PHYS_EXIT'),
  @("$G1P\EXIT_G1_PHYS_G5.json",$expG1PexitG5,'G1_PHYS_EXIT_G5'),
  @("$G1P\out\K2_006A01_g1_phys_L7.mp4",$expG1Pfilm,'G1_PHYS_FILM'),
  @("$G1P\qa\camera_vs_ref.json",$expG1Pcam,'G1_PHYS_CAM')
)) {
  $fp=$row[0]; $ex=$row[1]; $lb=$row[2]
  if (-not (Test-Path $fp)) { Write-Output "$lb`_MISSING $fp"; exit 2 }
  $s=Get-Sha256 $fp
  if ($s -ne $ex) { Write-Output "$lb`_SHA_MISMATCH $s"; exit 2 }
  Write-Output "$lb`_OK $s"
}

# Pack files
Copy-Stage 'BRIEF.md' "$W\BRIEF.md" $expBrief
Copy-Stage 'TASK.md' "$W\TASK.md" $expTask
Copy-Stage 'AGENTS.md' "$W\_rules\AGENTS.md" $expAgents
Copy-Stage 'K2.md' "$W\_rules\K2.md" $expK2
Copy-Stage 'codex-dispatch.md' "$W\_rules\codex-dispatch.md" $expSkill
Copy-Stage 'blender-greybox-delivery.md' "$W\_rules\blender-greybox-delivery.md" $expGrey
Copy-Stage 'run_codex_g1_flail_r11.ps1' "$W\_runner\run_codex_g1_flail_r11.ps1"
Copy-Stage 'validate_exit.ps1' "$W\_runner\validate_exit.ps1"
Copy-Stage 'launch.ps1' "$W\_runner\launch.ps1"
Copy-Stage 'launch_if_free.ps1' "$W\_runner\launch_if_free.ps1"
Copy-Stage 'check_header.ps1' "$W\_runner\check_header.ps1"
Copy-Stage 'wait_header.ps1' "$W\_runner\wait_header.ps1"
Copy-Stage 'pre.ps1' "$W\_mcp\pre.ps1"
Copy-Stage 'post.ps1' "$W\_mcp\post.ps1"
Copy-Stage 'start_host.ps1' "$W\_mcp\start_host.ps1"
Copy-Stage 'stop_host.ps1' "$W\_mcp\stop_host.ps1"
Copy-Stage 'mcp_bg_host.py' "$W\_mcp\mcp_bg_host.py"
Copy-Stage 'mcp_blender.cmd' "$W\_mcp\mcp_blender.cmd"
Copy-Stage 'prompt_G1_FLAIL_r11.txt' "$W\logs\prompt_G1_FLAIL_r11.txt"
Copy-Stage 'run_live_playback.py' "$W\ref\run_live_playback.py" $expScript
Copy-Stage 'capsule_definition_provenance_r8.json' "$W\ref\capsule_definition_provenance_r8.json" $expProv
Copy-Stage 'playback_path_diff.json' "$W\ref\playback_path_diff.json"

# read-only copy r10 detector; do not write r10
$detSrc="$R10\ref\collision_validator\r6_collision.py"
$detDst="$W\ref\collision_validator\r6_collision.py"
if (-not (Test-Path $detSrc)) { Write-Output "R10_DETECTOR_MISSING $detSrc"; exit 2 }
$ds=Get-Sha256 $detSrc
if ($ds -ne $expR6script) { Write-Output "R10_DETECTOR_SHA_MISMATCH $ds"; exit 2 }
New-Item -ItemType Directory -Force "$W\ref\collision_validator" | Out-Null
Copy-Item -LiteralPath $detSrc -Destination $detDst -Force
$dd=Get-Sha256 $detDst
if ($dd -ne $expR6script) { Write-Output "DETECTOR_COPY_SHA_MISMATCH $dd"; exit 2 }
Write-Output "DETECTOR_COPIED $dd"
$r10b=Get-Sha256 "$R10\work\K2_006A01_greybox_g1_flail.blend"; if ($r10b -ne $expR10blend) { Write-Output "R10_BLEND_MUTATED_DURING_SETUP $r10b"; exit 2 }
$r10e=Get-Sha256 "$R10\EXIT_G1_FLAIL_r10.json"; if ($r10e -ne $expR10exit) { Write-Output "R10_EXIT_MUTATED_DURING_SETUP $r10e"; exit 2 }


# Record verified 5.2.4 (setup already checked exe + zip SHA)
$verLine = (($verOut -split "`n") | Where-Object { $_ -match 'Blender' } | Select-Object -First 1)
if (-not $verLine) { $verLine = '5.2.4' }
$bv = [ordered]@{ path=$blender524; version=($verLine.Trim()); zip_sha256=$zipSha; zip_url='https://download.blender.org/release/Blender5.2/blender-5.2.4-windows-x64.zip' }
[IO.File]::WriteAllText("$W\qa\blender_version.json", ($bv|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output ("BLENDER_VERSION_JSON " + (Get-Sha256 "$W\qa\blender_version.json"))

# BRIEF must be newer than TASK (bytes unchanged)
$bi = Get-Item "$W\BRIEF.md"; $ti = Get-Item "$W\TASK.md"
$briefSha = Get-Sha256 "$W\BRIEF.md"
if ($briefSha -ne $expBrief) { Write-Output "BRIEF_SHA_CHANGED $briefSha"; exit 2 }
if ($ti.LastWriteTime -ge $bi.LastWriteTime) {
  $newTime = $ti.LastWriteTime.AddMinutes(1)
  $bi.LastWriteTime = $newTime
  $briefSha2 = Get-Sha256 "$W\BRIEF.md"
  if ($briefSha2 -ne $expBrief) { Write-Output "BRIEF_SHA_CHANGED_AFTER_TOUCH $briefSha2"; exit 2 }
  Write-Output ("BRIEF_MTIME_BUMP to {0} (TASK+1min), bytes unchanged {1}" -f $newTime.ToString('s'), $briefSha2)
} else {
  Write-Output ("BRIEF_ALREADY_NEWER brief={0} task={1}" -f $bi.LastWriteTime.ToString('s'), $ti.LastWriteTime.ToString('s'))
}

function Copy-Verified([string[]]$cands, [string]$dest, [string]$exp) {
  foreach ($c in $cands) {
    if (Test-Path $c) {
      $s=Get-Sha256 $c
      if ($s -eq $exp) {
        $dir=Split-Path $dest -Parent
        New-Item -ItemType Directory -Force $dir | Out-Null
        Copy-Item -LiteralPath $c -Destination $dest -Force
        $g=Get-Sha256 $dest
        if ($g -ne $exp) { throw "copy sha mismatch $dest $g" }
        Write-Output ("REF_OK " + $dest + " from=" + $c)
        return $c
      } else {
        Write-Output ("REF_SHA_SKIP " + $c + " " + $s)
      }
    }
  }
  throw ("REF_MISSING_OR_MISMATCH dest=" + $dest + " tried=" + ($cands -join ' | '))
}

Copy-Verified @(
  "$R2\ref\1614_3588154883786494088.mp4",
  "$G1P\ref\1614_3588154883786494088.mp4",
  "$G2P\ref\1614_3588154883786494088.mp4",
  "$G3\ref\1614_3588154883786494088.mp4",
  "$G3P\ref\1614_3588154883786494088.mp4",
  "$G2\ref\1614_3588154883786494088.mp4",
  "$G1\ref\1614_3588154883786494088.mp4",
  "$Stage\ref\1614_3588154883786494088.mp4"
) "$W\ref\1614_3588154883786494088.mp4" $expRef

try {
  Copy-Verified @(
    "$R2\ref\K2_006A01_shotlist.json",
    "$G1P\ref\K2_006A01_shotlist.json",
    "$G1P\ref\layouts\K2_006A01_shotlist.json",
    "$G2P\ref\K2_006A01_shotlist.json",
    "$G3P\ref\K2_006A01_shotlist.json",
    "$Stage\ref\K2_006A01_shotlist.json"
  ) "$W\ref\K2_006A01_shotlist.json" $expShot
} catch {
  Write-Output ("SHOTLIST_OPTIONAL_SKIP " + $_)
}

# Read-only copy of accepted r2 film and G1_PHYS film for comparison (into W\ref only)
Copy-Verified @("$R2\out\K2_006A01_g1_flail_L7.mp4") "$W\ref\K2_006A01_g1_flail_r2_L7.mp4" $expR2film
Copy-Verified @("$G1P\out\K2_006A01_g1_phys_L7.mp4") "$W\ref\K2_006A01_g1_phys_L7.mp4" $expG1Pfilm

# Re-confirm frozen trees untouched after our copies
$srcNow=Get-Sha256 "$R2\work\K2_006A01_greybox_g1_flail.blend"
if ($srcNow -ne $expSrc) { Write-Output "R2_BLEND_MUTATED_DURING_SETUP $srcNow"; exit 2 }
$filmNow=Get-Sha256 "$R2\out\K2_006A01_g1_flail_L7.mp4"
if ($filmNow -ne $expR2film) { Write-Output "R2_FILM_MUTATED_DURING_SETUP $filmNow"; exit 2 }
$r2eNow=Get-Sha256 "$R2\EXIT_G1_FLAIL_r2.json"
if ($r2eNow -ne $expR2exit) { Write-Output "R2_EXIT_MUTATED_DURING_SETUP $r2eNow"; exit 2 }
$r3eNow=Get-Sha256 "$R3\EXIT_G1_FLAIL_r3.json"
if ($r3eNow -ne $expR3exit) { Write-Output "R3_EXIT_MUTATED_DURING_SETUP $r3eNow"; exit 2 }
$r3fNow=Get-Sha256 "$R3\out\K2_006A01_g1_flail_L7.mp4"
if ($r3fNow -ne $expR3film) { Write-Output "R3_FILM_MUTATED_DURING_SETUP $r3fNow"; exit 2 }
$r3bNow=Get-Sha256 "$R3\work\K2_006A01_greybox_g1_flail.blend"
if ($r3bNow -ne $expR3blend) { Write-Output "R3_BLEND_MUTATED_DURING_SETUP $r3bNow"; exit 2 }
$r3vNow=Get-Sha256 "$R3\EXIT_G1_FLAIL_r3.validation.json"
if ($r3vNow -ne $expR3val) { Write-Output "R3_VAL_MUTATED_DURING_SETUP $r3vNow"; exit 2 }
$r4eNow=Get-Sha256 "$R4\EXIT_G1_FLAIL_r4.json"
if ($r4eNow -ne $expR4exit) { Write-Output "R4_EXIT_MUTATED_DURING_SETUP $r4eNow"; exit 2 }
$r4vNow=Get-Sha256 "$R4\EXIT_G1_FLAIL_r4.validation.json"
if ($r4vNow -ne $expR4val) { Write-Output "R4_VAL_MUTATED_DURING_SETUP $r4vNow"; exit 2 }
$r4bNow=Get-Sha256 "$R4\work\K2_006A01_greybox_g1_flail.blend"
if ($r4bNow -ne $expR4blend) { Write-Output "R4_BLEND_MUTATED_DURING_SETUP $r4bNow"; exit 2 }
$r5eNow=Get-Sha256 "$R5\EXIT_G1_FLAIL_r5.json"
if ($r5eNow -ne $expR5exit) { Write-Output "R5_EXIT_MUTATED_DURING_SETUP $r5eNow"; exit 2 }
$r5vNow=Get-Sha256 "$R5\EXIT_G1_FLAIL_r5.validation.json"
if ($r5vNow -ne $expR5val) { Write-Output "R5_VAL_MUTATED_DURING_SETUP $r5vNow"; exit 2 }
$r5cNow=Get-Sha256 "$R5\logs\blender_5.2.4_r5_access_violation.crash.txt"
if ($r5cNow -ne $expR5crash) { Write-Output "R5_CRASH_MUTATED_DURING_SETUP $r5cNow"; exit 2 }
$r5bNow=Get-Sha256 "$R5\work\K2_006A01_greybox_g1_flail.blend"
if ($r5bNow -ne $expR5blend) { Write-Output "R5_BLEND_MUTATED_DURING_SETUP $r5bNow"; exit 2 }
$r6eNow=Get-Sha256 "$R6\EXIT_G1_FLAIL_r6.json"
if ($r6eNow -ne $expR6exit) { Write-Output "R6_EXIT_MUTATED_DURING_SETUP $r6eNow"; exit 2 }
$r6vNow=Get-Sha256 "$R6\EXIT_G1_FLAIL_r6.validation.json"
if ($r6vNow -ne $expR6val) { Write-Output "R6_VAL_MUTATED_DURING_SETUP $r6vNow"; exit 2 }
$r6bNow=Get-Sha256 "$R6\work\K2_006A01_greybox_g1_flail.blend"
if ($r6bNow -ne $expR6blend) { Write-Output "R6_BLEND_MUTATED_DURING_SETUP $r6bNow"; exit 2 }
$r7eNow=Get-Sha256 "$R7\EXIT_G1_FLAIL_r7.json"; if ($r7eNow -ne $expR7exit) { Write-Output "R7_EXIT_MUTATED_DURING_SETUP $r7eNow"; exit 2 }
$r7vNow=Get-Sha256 "$R7\EXIT_G1_FLAIL_r7.validation.json"; if ($r7vNow -ne $expR7val) { Write-Output "R7_VAL_MUTATED_DURING_SETUP $r7vNow"; exit 2 }
$r7bNow=Get-Sha256 "$R7\work\K2_006A01_greybox_g1_flail.blend"; if ($r7bNow -ne $expR7blend) { Write-Output "R7_BLEND_MUTATED_DURING_SETUP $r7bNow"; exit 2 }
$r8eNow=Get-Sha256 "$R8\EXIT_G1_FLAIL_r8.json"; if ($r8eNow -ne $expR8exit) { Write-Output "R8_EXIT_MUTATED_DURING_SETUP $r8eNow"; exit 2 }
$r8vNow=Get-Sha256 "$R8\EXIT_G1_FLAIL_r8.validation.json"; if ($r8vNow -ne $expR8val) { Write-Output "R8_VAL_MUTATED_DURING_SETUP $r8vNow"; exit 2 }
$r8aNow=Get-Sha256 "$R8\ASK_G1_FLAIL_r8.json"; if ($r8aNow -ne $expR8ask) { Write-Output "R8_ASK_MUTATED_DURING_SETUP $r8aNow"; exit 2 }
$r8bNow=Get-Sha256 "$R8\work\K2_006A01_greybox_g1_flail.blend"; if ($r8bNow -ne $expR8blend) { Write-Output "R8_BLEND_MUTATED_DURING_SETUP $r8bNow"; exit 2 }
$r9eNow=Get-Sha256 "$R9\EXIT_G1_FLAIL_r9.json"; if ($r9eNow -ne $expR9exit) { Write-Output "R9_EXIT_MUTATED_DURING_SETUP $r9eNow"; exit 2 }
$r9vNow=Get-Sha256 "$R9\EXIT_G1_FLAIL_r9.validation.json"; if ($r9vNow -ne $expR9val) { Write-Output "R9_VAL_MUTATED_DURING_SETUP $r9vNow"; exit 2 }
$r9aNow=Get-Sha256 "$R9\ASK_G1_FLAIL_r9.json"; if ($r9aNow -ne $expR9ask) { Write-Output "R9_ASK_MUTATED_DURING_SETUP $r9aNow"; exit 2 }
$r9bNow=Get-Sha256 "$R9\work\K2_006A01_greybox_g1_flail.blend"; if ($r9bNow -ne $expR9blend) { Write-Output "R9_BLEND_MUTATED_DURING_SETUP $r9bNow"; exit 2 }
$r1now=Get-Sha256 "$R1\EXIT_G1_FLAIL.json"
if ($r1now -ne $expR1exit) { Write-Output "R1_EXIT_MUTATED_DURING_SETUP $r1now"; exit 2 }
$g1pNow=Get-Sha256 "$G1P\work\K2_006A01_greybox_g1_phys.blend"
if ($g1pNow -ne $expG1Pblend) { Write-Output "G1_PHYS_BLEND_MUTATED_DURING_SETUP $g1pNow"; exit 2 }
$g1pFilmNow=Get-Sha256 "$G1P\out\K2_006A01_g1_phys_L7.mp4"
if ($g1pFilmNow -ne $expG1Pfilm) { Write-Output "G1_PHYS_FILM_MUTATED_DURING_SETUP $g1pFilmNow"; exit 2 }
$ma2=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm2=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma2 -ne $expA -or $mm2 -ne $expM) { Write-Output "MOTHER_MUTATED_DURING_SETUP"; exit 2 }

# Confirm packed playback has no -autoexit
$scriptTxt = Get-Content "$W\ref\run_live_playback.py" -Raw -Encoding UTF8
$cmdMatch = [regex]::Match($scriptTxt, 'CMD\s*=\s*\[(.*?)\]', [Text.RegularExpressions.RegexOptions]::Singleline)
if ($cmdMatch.Success -and ($cmdMatch.Groups[1].Value -match '-autoexit')) { Write-Output 'G5_SCRIPT_CMD_HAS_AUTOEXIT'; exit 2 }
if ($scriptTxt -notmatch 'K2_006A01_greybox_g1_flail_r11') { Write-Output 'G5_SCRIPT_W_PATH_NOT_R11'; exit 2 }
if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r10') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R10'; exit 2 }
if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r6') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R6'; exit 2 }
if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r5') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R5'; exit 2 }
if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r4') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R4'; exit 2 }
if ($scriptTxt -match 'K2_006A01_greybox_g1_flail_r3') { Write-Output 'G5_SCRIPT_W_PATH_STILL_R3'; exit 2 }
Write-Output ("G5SCRIPT_SHA=" + (Get-Sha256 "$W\ref\run_live_playback.py"))
Write-Output ("VALIDATE_SHA=" + (Get-Sha256 "$W\_runner\validate_exit.ps1"))
Write-Output ("PROMPT_SHA=" + (Get-Sha256 "$W\logs\prompt_G1_FLAIL_r11.txt"))
Write-Output ("RUNNER_SHA=" + (Get-Sha256 "$W\_runner\run_codex_g1_flail_r11.ps1"))
Write-Output ("BRIEF_SHA=" + (Get-Sha256 "$W\BRIEF.md"))
Write-Output ("TASK_SHA=" + (Get-Sha256 "$W\TASK.md"))
# Parser check: validate_exit.ps1 must be UTF-8 BOM so PS 5.1 accepts Chinese literals
$valFile="$W\_runner\validate_exit.ps1"
$bom = Get-Content -LiteralPath $valFile -Encoding Byte -TotalCount 3
if (-not ($bom.Length -ge 3 -and $bom[0] -eq 0xEF -and $bom[1] -eq 0xBB -and $bom[2] -eq 0xBF)) { Write-Output 'VALIDATE_MISSING_UTF8_BOM'; exit 2 }
$tok=$null; $err=$null
[void][System.Management.Automation.Language.Parser]::ParseFile($valFile, [ref]$tok, [ref]$err)
if ($err -and $err.Count -gt 0) { Write-Output ('VALIDATE_PARSE_FAIL ' + ($err | ForEach-Object { $_.ToString() } | Select-Object -First 5)); exit 2 }
Write-Output 'VALIDATE_PARSE_OK UTF8_BOM'
Write-Output 'SETUP_OK'
