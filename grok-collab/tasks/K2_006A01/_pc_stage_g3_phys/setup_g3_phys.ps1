# Install G3_PHYS tree from _g3_phys_stage + verified refs. Does not start Blender or copy the work blend (pre.ps1 does that).
# Does NOT write RUNNING.lock (the runner writes it after launch, with PID and heartbeat).
# Must not write into greybox_g1 / greybox_g1_phys / greybox_g2 / greybox_g2_phys / greybox_g3 / layout_r1.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_g3_phys_stage'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys'
$G2P='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys'
$G1P='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
$G1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
$G3='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3'
$L1='C:\Users\Administrator\k2_replica\K2_006A01_layout_r1'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }

$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expSrc='b0f288932903bc92e86982678b711ffafc108e2e4eb6f98e6b447f6c6fc66ece'
$expBrief='ef913499fc5aed085f236f306bc3638640e8f0f7ca8645a02e699a6e31c97b44'
$expAgents='0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$expTask='49ca344c5b5d8ebed3b8b958e6fe60ad9b0b9522dcabdcebee6c11a0f076b034'
$expRef='42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671'
$expShot='a977e47f3eae1e3e5f85d1a76e0820432732c4d971246e6e2592a842e6b56975'
$expOverview='32ceadd04113ed6f347bde303940ece65ee107712e496f5d4f111b12686d42cf'
$expS06='3a8738eb74b2bdeb10432c704f29c085d35c274409d84669c14913bc24544922'
$expS07='4d8f66966be418a14083cf573a095bd0541d16bcd760fa2a8770a008e1e43b88'
$expS08='5f64b426500b1e2671ae041f91624af911a1b033a735631e32e7105410534333'
$expS09='9fe35173732abf064993f376ae6c660a8e2e358fc161caef5666c80c5b89651e'
$expRoute='3962882588b68ae74947074fa386039c7af6953b9dc69034ad55100ee17abc96'
$expG2Pfilm='0c5b845c4734b3124ff7f6a1093a751d18b191153ad7127feb23922ebd682237'
$expG2Pexit='dce5f537df70ad07aa657b315cb242d0b4731b76f81a36308fcecf0dc16e3d88'
$expG2PvalOfficial='51cf9057c4c0adb054b460bc6e32ba332037d2c0d034d5d60aa2ad54009967e5'
$expG2PvalLive='ea1ac261dc33df8942a322e083d5e663794f485dc449572a38f5965f861aed66'
$expG1Pfilm='80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'
$expG1Pexit='db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c'
$expG1PexitG5='58dc182cd86394d752f59f0e845a9a3d3cd40214b5067afde26e5c019688656c'
$expG1blend='c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3'
$expG1exit='cc7ec20af0d001b8f249311b5587e25ec63b73624e51454174b8d5df5ba78399'
$expG1mp4='045c162b59936ea0d7e3dc4c4cc1b2c68d22147675232b0bca62fd68ac0df7c7'
$expG2blend='cc1dc6758047debbaf0f1a4b5b0bf5784d3a7cadb140ea357e223518eb8e0991'
$expG2exit='169591213c57f3169b11e9df77e3efd7a5ef3eeab4b265c0034cf3abf552c767'
$expG2mp4='1b8ad5b70aad47d21e104c292d07461db89392d15869214ab0391c46a27323cb'
$expG3blend='f2b31dcec0883848ee4249d606869601a952d8ca76fddb0c64e51f1c23b02313'
$expG3exit='1ec02b3b5a6f0b9afbd79dfc3839bc7423ba51878b609a51b1379bf001f344c0'
$expG3mp4='fbf5f9fdfa4264e39f94048e7efb1d2246937e208c8f028e46053ed61b947afd'
$expG1Pblend='3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'
$expG1Pcam='a487f6ebeaa0a58a5ad52d0a2c6f6db67d847c5c83c6189daf4109a4e084f2ca'

Write-Output '=== SETUP PRE-SHA ==='
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
$src=Get-Sha256 "$G2P\work\K2_006A01_greybox_g2_phys.blend"
Write-Output ("mother_assembled=$ma")
Write-Output ("mother_modules=$mm")
Write-Output ("g2_phys_work=$src")
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
if ($src -ne $expSrc) { Write-Output "G2_PHYS_SRC_SHA_MISMATCH $src"; exit 2 }
Write-Output 'PRE_SHA_OK'

if (Test-Path "$W\RUNNING.lock") { Write-Output 'G3_PHYS_LOCK_EXISTS'; exit 1 }
if (Test-Path "$G2P\RUNNING.lock") { Write-Output 'G2_PHYS_LOCK_EXISTS_NOT_TOUCHING'; exit 1 }
if (Test-Path $W) {
  $existing = @(Get-ChildItem -LiteralPath $W -Force -ErrorAction SilentlyContinue)
  if ($existing.Count -gt 0) { Write-Output ('G3_PHYS_DIR_EXISTS_NONEMPTY count=' + $existing.Count); exit 1 }
  Write-Output 'G3_PHYS_DIR_EXISTS_EMPTY'
}

foreach ($p in @(
  "$W\_runner","$W\_mcp\state","$W\_rules","$W\ref\layouts","$W\ref\g2_phys","$W\ref\g1_phys","$W\logs","$W\work","$W\qa","$W\out\compare"
)) { New-Item -ItemType Directory -Force -Path $p | Out-Null }

Copy-Item "$Stage\BRIEF.md" "$W\BRIEF.md" -Force
Copy-Item "$Stage\TASK.md" "$W\TASK.md" -Force
Copy-Item "$Stage\AGENTS.md" "$W\_rules\AGENTS.md" -Force
Copy-Item "$Stage\K2.md" "$W\_rules\K2.md" -Force
Copy-Item "$Stage\run_codex_g3_phys.ps1" "$W\_runner\run_codex_g3_phys.ps1" -Force
Copy-Item "$Stage\validate_exit.ps1" "$W\_runner\validate_exit.ps1" -Force
Copy-Item "$Stage\launch.ps1" "$W\_runner\launch.ps1" -Force
Copy-Item "$Stage\launch_if_free.ps1" "$W\_runner\launch_if_free.ps1" -Force
Copy-Item "$Stage\pre.ps1" "$W\_mcp\pre.ps1" -Force
Copy-Item "$Stage\post.ps1" "$W\_mcp\post.ps1" -Force
Copy-Item "$Stage\start_host.ps1" "$W\_mcp\start_host.ps1" -Force
Copy-Item "$Stage\stop_host.ps1" "$W\_mcp\stop_host.ps1" -Force
Copy-Item "$Stage\mcp_blender.cmd" "$W\_mcp\mcp_blender.cmd" -Force
Copy-Item "$Stage\mcp_bg_host.py" "$W\_mcp\mcp_bg_host.py" -Force
Copy-Item "$Stage\prompt_G3_PHYS.txt" "$W\logs\prompt_G3_PHYS.txt" -Force
Copy-Item "$Stage\check_header.ps1" "$W\_runner\check_header.ps1" -Force
Copy-Item "$Stage\wait_header.ps1" "$W\_runner\wait_header.ps1" -Force
Copy-Item "$Stage\run_live_playback.py" "$W\ref\run_live_playback.py" -Force

$b=Get-Sha256 "$W\BRIEF.md"; if ($b -ne $expBrief) { Write-Output "BRIEF_SHA_MISMATCH $b"; exit 2 }
$a=Get-Sha256 "$W\_rules\AGENTS.md"; if ($a -ne $expAgents) { Write-Output "AGENTS_SHA_MISMATCH $a"; exit 2 }
$k=Get-Sha256 "$W\_rules\K2.md"; if ($k -ne $expK2) { Write-Output "K2_SHA_MISMATCH $k"; exit 2 }
$t=Get-Sha256 "$W\TASK.md"; if ($t -ne $expTask) { Write-Output "TASK_SHA_MISMATCH $t"; exit 2 }
Write-Output ("BRIEF_OK $b")
Write-Output ("AGENTS_OK $a")
Write-Output ("K2_OK $k")
Write-Output ("TASK_OK $t")

$ti=(Get-Item "$W\TASK.md").LastWriteTime
$bi=(Get-Item "$W\BRIEF.md").LastWriteTime
if ($bi -lt $ti) {
  (Get-Item "$W\BRIEF.md").LastWriteTime = $ti.AddMinutes(1)
  $b2=Get-Sha256 "$W\BRIEF.md"
  if ($b2 -ne $expBrief) { Write-Output "BRIEF_SHA_CHANGED_AFTER_TOUCH $b2"; exit 2 }
  Write-Output 'BRIEF_MTIME_BUMPED'
}
Write-Output ("BRIEF_MTIME=" + (Get-Item "$W\BRIEF.md").LastWriteTime.ToString('s') + " TASK_MTIME=" + (Get-Item "$W\TASK.md").LastWriteTime.ToString('s'))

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
  "$G2P\ref\1614_3588154883786494088.mp4",
  "$G1P\ref\1614_3588154883786494088.mp4",
  "$G3\ref\1614_3588154883786494088.mp4",
  "$G2\ref\1614_3588154883786494088.mp4",
  "$G1\ref\1614_3588154883786494088.mp4",
  "$Stage\ref\1614_3588154883786494088.mp4"
) "$W\ref\1614_3588154883786494088.mp4" $expRef

Copy-Verified @(
  "$G2P\ref\K2_006A01_shotlist.json",
  "$G2P\ref\layouts\K2_006A01_shotlist.json",
  "$G1P\ref\K2_006A01_shotlist.json",
  "$G3\ref\K2_006A01_shotlist.json",
  "$L1\K2_006A01_shotlist.json",
  "$Stage\ref\K2_006A01_shotlist.json"
) "$W\ref\K2_006A01_shotlist.json" $expShot
Copy-Item "$W\ref\K2_006A01_shotlist.json" "$W\ref\layouts\K2_006A01_shotlist.json" -Force

$layouts = @{
  'K2_006A01_layout_overview.png'=$expOverview
  'K2_006A01_layout_S06_L10.png'=$expS06
  'K2_006A01_layout_S07_L11.png'=$expS07
  'K2_006A01_layout_S08_L11.png'=$expS08
  'K2_006A01_layout_S09_L11.png'=$expS09
}
foreach ($name in @('K2_006A01_layout_overview.png','K2_006A01_layout_S06_L10.png','K2_006A01_layout_S07_L11.png','K2_006A01_layout_S08_L11.png','K2_006A01_layout_S09_L11.png')) {
  Copy-Verified @(
    "$G2P\ref\layouts\$name","$G2P\ref\$name",
    "$G1P\ref\layouts\$name","$G1P\ref\$name",
    "$G3\ref\layouts\$name","$G3\ref\$name",
    "$G2\ref\layouts\$name","$G2\ref\$name",
    "$G1\ref\layouts\$name","$G1\ref\$name",
    "$L1\$name","$L1\layouts\$name",
    "$Stage\ref\layouts\$name","$Stage\ref\$name"
  ) "$W\ref\layouts\$name" $layouts[$name]
  Copy-Item "$W\ref\layouts\$name" "$W\ref\$name" -Force
}

Copy-Verified @(
  "$G2P\ref\K2_006A01_route_crossing.json",
  "$G2P\ref\layouts\K2_006A01_route_crossing.json",
  "$G1P\ref\K2_006A01_route_crossing.json",
  "$L1\qa\K2_006A01_route_crossing.json",
  "$L1\K2_006A01_route_crossing.json",
  "$Stage\ref\K2_006A01_route_crossing.json"
) "$W\ref\K2_006A01_route_crossing.json" $expRoute
Copy-Item "$W\ref\K2_006A01_route_crossing.json" "$W\ref\layouts\K2_006A01_route_crossing.json" -Force

# G2_PHYS contrast only; never write back. Official validation SHA is the collected 51cf9057 (box/stage), not the live-tree runner_final ea1ac261.
Copy-Verified @("$G2P\out\K2_006A01_g2_phys_L10.mp4") "$W\ref\g2_phys\K2_006A01_g2_phys_L10.mp4" $expG2Pfilm
Copy-Verified @("$G2P\EXIT_G2_PHYS.json") "$W\ref\g2_phys\EXIT_G2_PHYS.json" $expG2Pexit
Copy-Verified @(
  "$Stage\EXIT_G2_PHYS.validation.official.json",
  "$Stage\EXIT_G2_PHYS.validation.json"
) "$W\ref\g2_phys\EXIT_G2_PHYS.validation.json" $expG2PvalOfficial

# G1_PHYS contrast (BRIEF §2)
Copy-Verified @("$G1P\out\K2_006A01_g1_phys_L7.mp4") "$W\ref\g1_phys\K2_006A01_g1_phys_L7.mp4" $expG1Pfilm
Copy-Verified @("$G1P\EXIT_G1_PHYS.json") "$W\ref\g1_phys\EXIT_G1_PHYS.json" $expG1Pexit
Copy-Verified @("$G1P\EXIT_G1_PHYS_G5.json") "$W\ref\g1_phys\EXIT_G1_PHYS_G5.json" $expG1PexitG5

Write-Output '=== SETUP POST-SHA (frozen trees must be unchanged) ==='
$ma2=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm2=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
$src2=Get-Sha256 "$G2P\work\K2_006A01_greybox_g2_phys.blend"
$g2pf2=Get-Sha256 "$G2P\out\K2_006A01_g2_phys_L10.mp4"
$g2pe2=Get-Sha256 "$G2P\EXIT_G2_PHYS.json"
$g2pvLive=Get-Sha256 "$G2P\EXIT_G2_PHYS.validation.json"
Write-Output ("mother_assembled=$ma2")
Write-Output ("mother_modules=$mm2")
Write-Output ("g2_phys_work=$src2")
Write-Output ("g2_phys_val_live=$g2pvLive")
if ($ma2 -ne $expA -or $mm2 -ne $expM) { Write-Output "MOTHER_SHA_MUTATED_DURING_SETUP a=$ma2 m=$mm2"; exit 2 }
if ($src2 -ne $expSrc) { Write-Output "G2_PHYS_SRC_MUTATED_DURING_SETUP $src2"; exit 2 }
if ($g2pf2 -ne $expG2Pfilm) { Write-Output "G2_PHYS_FILM_MUTATED_DURING_SETUP $g2pf2"; exit 2 }
if ($g2pe2 -ne $expG2Pexit) { Write-Output "G2_PHYS_EXIT_MUTATED_DURING_SETUP $g2pe2"; exit 2 }
# Live G2_PHYS validation.json was overwritten by runner finally at 18:55 to ea1ac261; freeze THAT current value (official 51cf9057 is in W\ref only).
if ($g2pvLive -ne $expG2PvalLive) { Write-Output "G2_PHYS_VAL_LIVE_UNEXPECTED $g2pvLive"; exit 2 }

foreach ($row in @(
  @("$G1\work\K2_006A01_greybox_g1.blend",$expG1blend,'G1_BLEND'),
  @("$G1\EXIT_G1.json",$expG1exit,'G1_EXIT'),
  @("$G1\out\K2_006A01_g1_L7.mp4",$expG1mp4,'G1_MP4'),
  @("$G1P\work\K2_006A01_greybox_g1_phys.blend",$expG1Pblend,'G1_PHYS_BLEND'),
  @("$G1P\EXIT_G1_PHYS.json",$expG1Pexit,'G1_PHYS_EXIT'),
  @("$G1P\EXIT_G1_PHYS_G5.json",$expG1PexitG5,'G1_PHYS_EXIT_G5'),
  @("$G1P\out\K2_006A01_g1_phys_L7.mp4",$expG1Pfilm,'G1_PHYS_FILM'),
  @("$G1P\qa\camera_vs_ref.json",$expG1Pcam,'G1_PHYS_CAM'),
  @("$G2\work\K2_006A01_greybox_g2.blend",$expG2blend,'G2_BLEND'),
  @("$G2\EXIT_G2.json",$expG2exit,'G2_EXIT'),
  @("$G2\out\K2_006A01_g2_L10.mp4",$expG2mp4,'G2_MP4'),
  @("$G3\work\K2_006A01_greybox_g3.blend",$expG3blend,'G3_BLEND'),
  @("$G3\EXIT_G3.json",$expG3exit,'G3_EXIT'),
  @("$G3\out\K2_006A01_g3_L11.mp4",$expG3mp4,'G3_MP4')
)) {
  $fp=$row[0]; $ex=$row[1]; $lb=$row[2]
  if (Test-Path $fp) {
    $s=Get-Sha256 $fp
    if ($s -ne $ex) { Write-Output ("{0}_SHA_MISMATCH {1}" -f $lb,$s); exit 2 }
    Write-Output ("{0}_OK {1}" -f $lb,$s)
  } else { Write-Output ("{0}_MISSING {1}" -f $lb,$fp); exit 2 }
}

Write-Output ("VALIDATE_SHA=" + (Get-Sha256 "$W\_runner\validate_exit.ps1"))
Write-Output ("PROMPT_SHA=" + (Get-Sha256 "$W\logs\prompt_G3_PHYS.txt"))
Write-Output ("RUNNER_SHA=" + (Get-Sha256 "$W\_runner\run_codex_g3_phys.ps1"))
Write-Output ("G5SCRIPT_SHA=" + (Get-Sha256 "$W\ref\run_live_playback.py"))
Write-Output 'SETUP_OK'
