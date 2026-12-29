# Install K2_006A01 STITCH_PHYS tree from _stitch_phys_stage + verified G1/G2/G3 PHYS films.
# Does not start Blender or MCP. New dir W; stop if W exists and is non-empty.
# Does NOT write RUNNING.lock (the runner writes it after launch, with PID and heartbeat).
# Must not write into greybox_g1_phys / g2_phys / g3_phys, or reuse K2_006A01_stitch.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_stitch_phys_stage'
$W='C:\Users\Administrator\k2_replica\K2_006A01_stitch_phys'
$Old='C:\Users\Administrator\k2_replica\K2_006A01_stitch'
$G1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
$G2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys'
$G3='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }

$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expG1film='80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'
$expG2film='0c5b845c4734b3124ff7f6a1093a751d18b191153ad7127feb23922ebd682237'
$expG3film='043a94f720d0a47fc7e5aa2752b910b60495c38da5d1c213a18822aa4579b39a'
$expExitG1='db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c'
$expExitG1G5='58dc182cd86394d752f59f0e845a9a3d3cd40214b5067afde26e5c019688656c'
$expExitG2='dce5f537df70ad07aa657b315cb242d0b4731b76f81a36308fcecf0dc16e3d88'
$expExitG3='b7ccb1af4b3d85d4ac97cb283abf301263a342ec4ec00f05fe0c989a876e0fe4'
$expExitG3G5='a9462731a52a3e9335d0c80dd1b358b1f15a250bb699459198a6072a29342d9f'
$expG1blend='3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'
$expG2blend='b0f288932903bc92e86982678b711ffafc108e2e4eb6f98e6b447f6c6fc66ece'
$expG3blend='6287ef7918a1236900429972d95a8a5d3269974f8ee53ac253ad84512b92cb3c'
$expBrief='041da0675c0dcdf846c257762f83ff1db177f146d353c87fda8b934a728771a5'
$expAgents='0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$expTask='988afaa99733b4b6eb03fbc565cc1708c5999ff678a6ca59c85ff587f7cba699'

if ($W -eq $Old) { Write-Output 'REFUSING_OLD_STITCH_DIR'; exit 2 }

Write-Output '=== SETUP PRE-SHA ==='
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
$g1f=Get-Sha256 "$G1\out\K2_006A01_g1_phys_L7.mp4"
$g2f=Get-Sha256 "$G2\out\K2_006A01_g2_phys_L10.mp4"
$g3f=Get-Sha256 "$G3\out\K2_006A01_g3_phys_L11.mp4"
$exg1=Get-Sha256 "$G1\EXIT_G1_PHYS.json"
$exg1g5=Get-Sha256 "$G1\EXIT_G1_PHYS_G5.json"
$exg2=Get-Sha256 "$G2\EXIT_G2_PHYS.json"
$exg3=Get-Sha256 "$G3\EXIT_G3_PHYS.json"
$exg3g5=Get-Sha256 "$G3\EXIT_G3_PHYS_G5.json"
$g1w=Get-Sha256 "$G1\work\K2_006A01_greybox_g1_phys.blend"
$g2w=Get-Sha256 "$G2\work\K2_006A01_greybox_g2_phys.blend"
$g3w=Get-Sha256 "$G3\work\K2_006A01_greybox_g3_phys.blend"
Write-Output ("mother_assembled=$ma")
Write-Output ("mother_modules=$mm")
Write-Output ("g1_film=$g1f")
Write-Output ("g2_film=$g2f")
Write-Output ("g3_film=$g3f")
Write-Output ("exit_g1=$exg1")
Write-Output ("exit_g1_g5=$exg1g5")
Write-Output ("exit_g2=$exg2")
Write-Output ("exit_g3=$exg3")
Write-Output ("exit_g3_g5=$exg3g5")
Write-Output ("g1_work=$g1w")
Write-Output ("g2_work=$g2w")
Write-Output ("g3_work=$g3w")
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
if ($g1f -ne $expG1film) { Write-Output "G1_FILM_SHA_MISMATCH $g1f"; exit 2 }
if ($g2f -ne $expG2film) { Write-Output "G2_FILM_SHA_MISMATCH $g2f"; exit 2 }
if ($g3f -ne $expG3film) { Write-Output "G3_FILM_SHA_MISMATCH $g3f"; exit 2 }
if ($exg1 -ne $expExitG1) { Write-Output "EXIT_G1_SHA_MISMATCH $exg1"; exit 2 }
if ($exg1g5 -ne $expExitG1G5) { Write-Output "EXIT_G1_G5_SHA_MISMATCH $exg1g5"; exit 2 }
if ($exg2 -ne $expExitG2) { Write-Output "EXIT_G2_SHA_MISMATCH $exg2"; exit 2 }
if ($exg3 -ne $expExitG3) { Write-Output "EXIT_G3_SHA_MISMATCH $exg3"; exit 2 }
if ($exg3g5 -ne $expExitG3G5) { Write-Output "EXIT_G3_G5_SHA_MISMATCH $exg3g5"; exit 2 }
if ($g1w -ne $expG1blend) { Write-Output "G1_WORK_SHA_MISMATCH $g1w"; exit 2 }
if ($g2w -ne $expG2blend) { Write-Output "G2_WORK_SHA_MISMATCH $g2w"; exit 2 }
if ($g3w -ne $expG3blend) { Write-Output "G3_WORK_SHA_MISMATCH $g3w"; exit 2 }
# staged copies from box, if present, must already match
foreach ($pair in @(
  @("$Stage\src\K2_006A01_g1_phys_L7.mp4", $expG1film, 'STAGE_G1'),
  @("$Stage\src\K2_006A01_g2_phys_L10.mp4", $expG2film, 'STAGE_G2'),
  @("$Stage\src\K2_006A01_g3_phys_L11.mp4", $expG3film, 'STAGE_G3')
)) {
  $fp=$pair[0]; $exp=$pair[1]; $tag=$pair[2]
  if (Test-Path -LiteralPath $fp) {
    $s=Get-Sha256 $fp
    Write-Output ("${tag}_sha=$s")
    if ($s -ne $exp) { Write-Output "${tag}_SHA_MISMATCH $s"; exit 2 }
  } else { Write-Output "${tag}_ABSENT" }
}
Write-Output 'PRE_SHA_OK'

if (Test-Path "$W\RUNNING.lock") { Write-Output 'STITCH_LOCK_EXISTS'; exit 1 }
if (Test-Path $W) {
  $existing = @(Get-ChildItem -LiteralPath $W -Force -ErrorAction SilentlyContinue)
  if ($existing.Count -gt 0) { Write-Output ('STITCH_DIR_EXISTS_NONEMPTY count=' + $existing.Count); exit 1 }
  Write-Output 'STITCH_DIR_EXISTS_EMPTY'
}

foreach ($p in @(
  "$W\_runner","$W\_rules","$W\ref","$W\logs","$W\qa","$W\out"
)) { New-Item -ItemType Directory -Force -Path $p | Out-Null }

Copy-Item "$Stage\BRIEF.md" "$W\BRIEF.md" -Force
Copy-Item "$Stage\TASK.md" "$W\TASK.md" -Force
Copy-Item "$Stage\AGENTS.md" "$W\_rules\AGENTS.md" -Force
Copy-Item "$Stage\K2.md" "$W\_rules\K2.md" -Force
Copy-Item "$Stage\run_codex_stitch.ps1" "$W\_runner\run_codex_stitch.ps1" -Force
Copy-Item "$Stage\validate_exit.ps1" "$W\_runner\validate_exit.ps1" -Force
Copy-Item "$Stage\launch.ps1" "$W\_runner\launch.ps1" -Force
Copy-Item "$Stage\launch_if_free.ps1" "$W\_runner\launch_if_free.ps1" -Force
Copy-Item "$Stage\prompt_STITCH.txt" "$W\logs\prompt_STITCH.txt" -Force
Copy-Item "$Stage\check_header.ps1" "$W\_runner\check_header.ps1" -Force
Copy-Item "$Stage\wait_header.ps1" "$W\_runner\wait_header.ps1" -Force
Copy-Item "$Stage\post.ps1" "$W\_runner\post.ps1" -Force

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
if ($bi -le $ti) {
  (Get-Item "$W\BRIEF.md").LastWriteTime = $ti.AddMinutes(1)
  $b2=Get-Sha256 "$W\BRIEF.md"
  if ($b2 -ne $expBrief) { Write-Output "BRIEF_SHA_CHANGED_AFTER_TOUCH $b2"; exit 2 }
  Write-Output 'BRIEF_MTIME_BUMPED'
}
Write-Output ("BRIEF_MTIME=" + (Get-Item "$W\BRIEF.md").LastWriteTime.ToString('s') + " TASK_MTIME=" + (Get-Item "$W\TASK.md").LastWriteTime.ToString('s'))

function Copy-Verified([string[]]$cands, [string]$dest, [string]$exp) {
  foreach ($c in $cands) {
    if (Test-Path -LiteralPath $c) {
      $s=Get-Sha256 $c
      if ($s -eq $exp) {
        $dir=Split-Path $dest -Parent
        New-Item -ItemType Directory -Force $dir | Out-Null
        Copy-Item -LiteralPath $c -Destination $dest -Force
        $g=Get-Sha256 $dest
        if ($g -ne $exp) { throw "copy sha mismatch $dest $g" }
        Write-Output ("REF_OK " + $dest + " from=" + $c + " sha=" + $g)
        return $c
      } else {
        Write-Output ("REF_SHA_SKIP " + $c + " " + $s)
      }
    } else {
      Write-Output ("REF_ABSENT " + $c)
    }
  }
  throw ("REF_MISSING_OR_MISMATCH dest=" + $dest + " tried=" + ($cands -join ' | '))
}

Copy-Verified @(
  "$Stage\src\K2_006A01_g1_phys_L7.mp4",
  "$G1\out\K2_006A01_g1_phys_L7.mp4"
) "$W\ref\K2_006A01_g1_phys_L7.mp4" $expG1film
Copy-Verified @(
  "$Stage\src\K2_006A01_g2_phys_L10.mp4",
  "$G2\out\K2_006A01_g2_phys_L10.mp4"
) "$W\ref\K2_006A01_g2_phys_L10.mp4" $expG2film
Copy-Verified @(
  "$Stage\src\K2_006A01_g3_phys_L11.mp4",
  "$G3\out\K2_006A01_g3_phys_L11.mp4"
) "$W\ref\K2_006A01_g3_phys_L11.mp4" $expG3film

Write-Output '=== SETUP POST-SHA ==='
$ma2=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"
$mm2=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
$g1f2=Get-Sha256 "$G1\out\K2_006A01_g1_phys_L7.mp4"
$g2f2=Get-Sha256 "$G2\out\K2_006A01_g2_phys_L10.mp4"
$g3f2=Get-Sha256 "$G3\out\K2_006A01_g3_phys_L11.mp4"
$exg12=Get-Sha256 "$G1\EXIT_G1_PHYS.json"
$exg1g52=Get-Sha256 "$G1\EXIT_G1_PHYS_G5.json"
$exg22=Get-Sha256 "$G2\EXIT_G2_PHYS.json"
$exg32=Get-Sha256 "$G3\EXIT_G3_PHYS.json"
$exg3g52=Get-Sha256 "$G3\EXIT_G3_PHYS_G5.json"
$g1w2=Get-Sha256 "$G1\work\K2_006A01_greybox_g1_phys.blend"
$g2w2=Get-Sha256 "$G2\work\K2_006A01_greybox_g2_phys.blend"
$g3w2=Get-Sha256 "$G3\work\K2_006A01_greybox_g3_phys.blend"
$wg1=Get-Sha256 "$W\ref\K2_006A01_g1_phys_L7.mp4"
$wg2=Get-Sha256 "$W\ref\K2_006A01_g2_phys_L10.mp4"
$wg3=Get-Sha256 "$W\ref\K2_006A01_g3_phys_L11.mp4"
Write-Output ("mother_assembled=$ma2")
Write-Output ("mother_modules=$mm2")
Write-Output ("g1_film=$g1f2")
Write-Output ("g2_film=$g2f2")
Write-Output ("g3_film=$g3f2")
Write-Output ("w_ref_g1=$wg1")
Write-Output ("w_ref_g2=$wg2")
Write-Output ("w_ref_g3=$wg3")
if ($ma2 -ne $expA -or $mm2 -ne $expM) { Write-Output "MOTHER_SHA_MUTATED_DURING_SETUP a=$ma2 m=$mm2"; exit 2 }
if ($g1f2 -ne $expG1film) { Write-Output "G1_FILM_MUTATED_DURING_SETUP $g1f2"; exit 2 }
if ($g2f2 -ne $expG2film) { Write-Output "G2_FILM_MUTATED_DURING_SETUP $g2f2"; exit 2 }
if ($g3f2 -ne $expG3film) { Write-Output "G3_FILM_MUTATED_DURING_SETUP $g3f2"; exit 2 }
if ($exg12 -ne $expExitG1) { Write-Output "EXIT_G1_MUTATED_DURING_SETUP $exg12"; exit 2 }
if ($exg1g52 -ne $expExitG1G5) { Write-Output "EXIT_G1_G5_MUTATED_DURING_SETUP $exg1g52"; exit 2 }
if ($exg22 -ne $expExitG2) { Write-Output "EXIT_G2_MUTATED_DURING_SETUP $exg22"; exit 2 }
if ($exg32 -ne $expExitG3) { Write-Output "EXIT_G3_MUTATED_DURING_SETUP $exg32"; exit 2 }
if ($exg3g52 -ne $expExitG3G5) { Write-Output "EXIT_G3_G5_MUTATED_DURING_SETUP $exg3g52"; exit 2 }
if ($g1w2 -ne $expG1blend) { Write-Output "G1_WORK_MUTATED_DURING_SETUP $g1w2"; exit 2 }
if ($g2w2 -ne $expG2blend) { Write-Output "G2_WORK_MUTATED_DURING_SETUP $g2w2"; exit 2 }
if ($g3w2 -ne $expG3blend) { Write-Output "G3_WORK_MUTATED_DURING_SETUP $g3w2"; exit 2 }
if ($wg1 -ne $expG1film) { Write-Output "W_REF_G1_SHA_MISMATCH $wg1"; exit 2 }
if ($wg2 -ne $expG2film) { Write-Output "W_REF_G2_SHA_MISMATCH $wg2"; exit 2 }
if ($wg3 -ne $expG3film) { Write-Output "W_REF_G3_SHA_MISMATCH $wg3"; exit 2 }

Write-Output ("VALIDATE_SHA=" + (Get-Sha256 "$W\_runner\validate_exit.ps1"))
Write-Output ("PROMPT_SHA=" + (Get-Sha256 "$W\logs\prompt_STITCH.txt"))
Write-Output ("RUNNER_SHA=" + (Get-Sha256 "$W\_runner\run_codex_stitch.ps1"))
Write-Output ("SETUP_SHA=" + (Get-Sha256 "$Stage\setup_stitch.ps1"))
Write-Output ("W_REF_G1_SHA=" + $wg1)
Write-Output ("W_REF_G2_SHA=" + $wg2)
Write-Output ("W_REF_G3_SHA=" + $wg3)
Write-Output 'SETUP_OK'
