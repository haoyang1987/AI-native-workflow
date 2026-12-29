# Install G3_PHYS_G5 runner into the existing G3_PHYS tree.
# Does not start Blender. Does not wipe work/out/qa (except relocating leftover G5 evidence).
# Does not touch original EXIT_G3_PHYS.json / validation / film / work blend.
# Does NOT write RUNNING.lock (the runner writes it after launch).
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_g3_phys_g5_stage'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
if (-not (Test-Path $W)) { Write-Output "W_MISSING $W"; exit 2 }
if (Test-Path "$W\RUNNING.lock") { Write-Output 'G3_PHYS_G5_LOCK_EXISTS'; exit 1 }

$expFilm='043a94f720d0a47fc7e5aa2752b910b60495c38da5d1c213a18822aa4579b39a'
$expBlend='6287ef7918a1236900429972d95a8a5d3269974f8ee53ac253ad84512b92cb3c'
$expOrig='b7ccb1af4b3d85d4ac97cb283abf301263a342ec4ec00f05fe0c989a876e0fe4'
$expVal='f33f7085a07f308dc1bfac4222ea69c995c2e7c8e3a609c7351f9cd12340370e'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expMod='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expScriptBefore='16d52274fa11865673369bc8943995461edbdedec02f20f57476c390ffd052c3'
$expScriptAfter='11a1773f7b05982c9b6d35b106a781914898ac984c7b312de32e37de6e9b92fb'
$expBrief='d484697783e08bb2e635cebbeb06318cab00ae685b8823145641bebcc70a9226'
$expAgents='0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$expTask='3774fa664b49b2926dca3980e2f9335c7ea7abc85dac82d0e3674bbb1ad2576b'

Write-Output '=== SETUP PRE-SHA ==='
foreach ($pair in @(
  @("$M\K2_SCN01_assembled_v3e_r9.blend", $expA, 'assembled'),
  @("$M\K2_SCN01_modules_v3e_r9.blend", $expMod, 'modules'),
  @("$W\out\K2_006A01_g3_phys_L11.mp4", $expFilm, 'film'),
  @("$W\work\K2_006A01_greybox_g3_phys.blend", $expBlend, 'blend'),
  @("$W\EXIT_G3_PHYS.json", $expOrig, 'orig_exit'),
  @("$W\EXIT_G3_PHYS.validation.json", $expVal, 'orig_validation'),
  @("$W\ref\run_live_playback.py", $expScriptBefore, 'script_before')
)) {
  if (-not (Test-Path -LiteralPath $pair[0])) { Write-Output ("PRESETUP_MISSING " + $pair[2] + " " + $pair[0]); exit 2 }
  $s=Get-Sha256 $pair[0]
  if ($s -ne $pair[1]) { Write-Output ("PRESETUP_SHA_MISMATCH {0} expected={1} actual={2}" -f $pair[2], $pair[1], $s); exit 2 }
  Write-Output ("PRE_OK " + $pair[2] + " " + $s)
}

# Backup original BRIEF / TASK / official script (do not lose G3_PHYS files)
$ts=Get-Date -Format 'yyyyMMdd_HHmmss'
if (Test-Path "$W\BRIEF.md") { Copy-Item "$W\BRIEF.md" "$W\BRIEF.md.bak_g3_phys_before_g5_$ts" -Force }
if (Test-Path "$W\TASK.md") { Copy-Item "$W\TASK.md" "$W\TASK.md.bak_g3_phys_before_g5_$ts" -Force }
$scriptBak="$W\ref\run_live_playback.py.bak_autoexit_16d52274fa118656"
if (-not (Test-Path $scriptBak)) {
  Copy-Item -LiteralPath "$W\ref\run_live_playback.py" -Destination $scriptBak -Force
}
$sb=Get-Sha256 $scriptBak
if ($sb -ne $expScriptBefore) { Write-Output "SCRIPT_BAK_SHA_MISMATCH $sb"; exit 2 }
Write-Output "SCRIPT_BAK_OK $sb"

# Relocate leftover G5 evidence (do not delete)
$bakRoot = Join-Path $W ('qa\g5_playback_g3_phys_fail_' + $ts)
$cands=@(
  "$W\qa\g5_playback\start.png",
  "$W\qa\g5_playback\end.png",
  "$W\qa\g5_playback\result.json",
  "$W\qa\g5_playback\ffplay_stderr.log",
  "$W\qa\g5_playback.json"
)
$any=$false
foreach ($c in $cands) { if (Test-Path -LiteralPath $c) { $any=$true } }
if ($any) {
  New-Item -ItemType Directory -Force $bakRoot | Out-Null
  foreach ($c in $cands) {
    if (Test-Path -LiteralPath $c) {
      $dest = Join-Path $bakRoot (Split-Path $c -Leaf)
      Move-Item -LiteralPath $c -Destination $dest
      Write-Output ("MOVED " + $c + " -> " + $dest + " sha=" + (Get-Sha256 $dest))
    }
  }
}

foreach ($p in @("$W\_runner","$W\_rules","$W\ref","$W\logs","$W\qa","$W\out","$W\qa\g5_playback")) {
  New-Item -ItemType Directory -Force -Path $p | Out-Null
}

# Backup G3 validator so we do not lose it; G5 validator will take validate_exit.ps1
if (Test-Path "$W\_runner\validate_exit.ps1") {
  Copy-Item "$W\_runner\validate_exit.ps1" "$W\_runner\validate_exit.g3_phys.bak_$ts.ps1" -Force
}

Copy-Item "$Stage\BRIEF.md" "$W\BRIEF.md" -Force
Copy-Item "$Stage\TASK.md" "$W\TASK.md" -Force
Copy-Item "$Stage\AGENTS.md" "$W\_rules\AGENTS.md" -Force
Copy-Item "$Stage\K2.md" "$W\_rules\K2.md" -Force
Copy-Item "$Stage\run_codex_g3_phys_g5.ps1" "$W\_runner\run_codex_g3_phys_g5.ps1" -Force
Copy-Item "$Stage\validate_exit.ps1" "$W\_runner\validate_exit.ps1" -Force
Copy-Item "$Stage\launch.ps1" "$W\_runner\launch.ps1" -Force
Copy-Item "$Stage\launch_if_free.ps1" "$W\_runner\launch_if_free.ps1" -Force
Copy-Item "$Stage\pre.ps1" "$W\_runner\pre.ps1" -Force
Copy-Item "$Stage\post.ps1" "$W\_runner\post.ps1" -Force
Copy-Item "$Stage\prompt_G3_PHYS_G5.txt" "$W\logs\prompt_G3_PHYS_G5.txt" -Force
Copy-Item "$Stage\check_header.ps1" "$W\_runner\check_header.ps1" -Force
Copy-Item "$Stage\wait_header.ps1" "$W\_runner\wait_header.ps1" -Force
Copy-Item "$Stage\run_live_playback.py" "$W\ref\run_live_playback.py" -Force

$b=Get-Sha256 "$W\BRIEF.md"; if ($b -ne $expBrief) { Write-Output "BRIEF_SHA_MISMATCH $b"; exit 2 }
$a=Get-Sha256 "$W\_rules\AGENTS.md"; if ($a -ne $expAgents) { Write-Output "AGENTS_SHA_MISMATCH $a"; exit 2 }
$k=Get-Sha256 "$W\_rules\K2.md"; if ($k -ne $expK2) { Write-Output "K2_SHA_MISMATCH $k"; exit 2 }
$t=Get-Sha256 "$W\TASK.md"; if ($t -ne $expTask) { Write-Output "TASK_SHA_MISMATCH $t"; exit 2 }
$sa=Get-Sha256 "$W\ref\run_live_playback.py"; if ($sa -ne $expScriptAfter) { Write-Output "SCRIPT_AFTER_SHA_MISMATCH $sa"; exit 2 }
$sb2=Get-Sha256 $scriptBak; if ($sb2 -ne $expScriptBefore) { Write-Output "SCRIPT_BAK_MUTATED $sb2"; exit 2 }
Write-Output ("BRIEF_OK $b")
Write-Output ("AGENTS_OK $a")
Write-Output ("K2_OK $k")
Write-Output ("TASK_OK $t")
Write-Output ("SCRIPT_AFTER_OK $sa")

# BRIEF must be newer than TASK; touch mtime only, do not change bytes
$ti=(Get-Item "$W\TASK.md").LastWriteTime
(Get-Item "$W\BRIEF.md").LastWriteTime = $ti.AddMinutes(1)
$b2=Get-Sha256 "$W\BRIEF.md"
if ($b2 -ne $expBrief) { Write-Output "BRIEF_SHA_CHANGED_AFTER_TOUCH $b2"; exit 2 }

# Frozen files must still match after all copies
foreach ($pair in @(
  @("$W\EXIT_G3_PHYS.json", $expOrig, 'orig_exit'),
  @("$W\EXIT_G3_PHYS.validation.json", $expVal, 'orig_validation'),
  @("$W\out\K2_006A01_g3_phys_L11.mp4", $expFilm, 'film'),
  @("$W\work\K2_006A01_greybox_g3_phys.blend", $expBlend, 'blend'),
  @("$M\K2_SCN01_assembled_v3e_r9.blend", $expA, 'assembled'),
  @("$M\K2_SCN01_modules_v3e_r9.blend", $expMod, 'modules')
)) {
  $s=Get-Sha256 $pair[0]
  if ($s -ne $pair[1]) { Write-Output ("POSTCOPY_SHA_MISMATCH {0} {1}" -f $pair[2], $s); exit 2 }
}

Write-Output ("BRIEF_MTIME=" + (Get-Item "$W\BRIEF.md").LastWriteTime.ToString('s') + " TASK_MTIME=" + (Get-Item "$W\TASK.md").LastWriteTime.ToString('s'))
Write-Output ("VALIDATE_SHA=" + (Get-Sha256 "$W\_runner\validate_exit.ps1"))
Write-Output ("PROMPT_SHA=" + (Get-Sha256 "$W\logs\prompt_G3_PHYS_G5.txt"))
Write-Output ("PLAYBACK_SHA_AFTER=" + (Get-Sha256 "$W\ref\run_live_playback.py"))
Write-Output ("PLAYBACK_SHA_BEFORE_BAK=" + (Get-Sha256 $scriptBak))
Write-Output ("RUNNER_SHA=" + (Get-Sha256 "$W\_runner\run_codex_g3_phys_g5.ps1"))
Write-Output 'SETUP_OK'
