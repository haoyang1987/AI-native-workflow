# Install G1_FLAIL_r2 tree from _g1_flail_r2_stage + verified refs. Does not start Blender or copy the work blend (pre.ps1 does that). Never writes r1 K2_006A01_greybox_g1_flail or greybox_g1_phys.
# Does NOT write RUNNING.lock (the runner writes it after launch, with PID and heartbeat).
# Must not write into greybox_g1 / greybox_g1_phys / greybox_g2 / greybox_g2_phys / greybox_g3 / greybox_g3_phys / r1 greybox_g1_flail / stitch trees.
$ErrorActionPreference='Stop'
$Stage='C:\Users\Administrator\k2_replica\_g1_flail_r2_stage'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2'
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
$expSrc='3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'
$expBrief='ecbb5f78a366fc7d5f98764864aab89fa259e43f361adadf7a75060cff505f71'
$expAgents='0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$expTask='4b09963bc993bbf7486af188ab59127cacd88f41ea20fe67af25227d3a3048df'
$expRef='42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671'
$expScript='336c3e384fa9877146b3b8b2b4ffb65b2608d3bc0ede3f452aee6eb846536458'
$expG1Pfilm='80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'
$expG1Pexit='db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c'
$expG1PexitG5='58dc182cd86394d752f59f0e845a9a3d3cd40214b5067afde26e5c019688656c'
$expG1Pcam='a487f6ebeaa0a58a5ad52d0a2c6f6db67d847c5c83c6189daf4109a4e084f2ca'
$expShot='a977e47f3eae1e3e5f85d1a76e0820432732c4d971246e6e2592a842e6b56975'

if (Test-Path "$W\RUNNING.lock") { Write-Output 'W_LOCK_EXISTS_ABORT'; exit 2 }
if (Test-Path $W) {
  # New tree must be empty of prior work; refuse if a previous blend/EXIT already sits there.
  if ((Test-Path "$W\work\K2_006A01_greybox_g1_flail.blend") -or (Test-Path "$W\EXIT_G1_FLAIL_r2.json") -or (Test-Path "$W\EXIT_G1_FLAIL.json")) {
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

Write-Output '=== SETUP PRE-SHA mother / G1_PHYS (must already match, do not write) ==='
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
Write-Output "MOTHER_OK a=$ma m=$mm"
$R1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail'
$expR1exit='24b4ae88e1277a0ee8250a9a86a36d168ddf00f2cad51b7dd8bbe46e40857c9d'
$expR1val='b5515af803fb53ed71ccc349c867c955c3d370044ee55f102a88975c537a0998'
$expR1status='8618c0663c93e9908ffcaaf1fb3642fa61abbbb9c94801e10dd684289108fd3e'
$expR1bak='c7b64ef289fa8b13eee40126918de2cf1d9c5b79a72eee46ab3808e293ee5f00'
if ($W -eq $R1) { Write-Output 'SETUP_REFUSING_R1_W'; exit 2 }
if (Test-Path "$R1\RUNNING.lock") { Write-Output 'R1_LOCK_EXISTS'; exit 2 }
foreach ($row in @(
  @("$R1\EXIT_G1_FLAIL.json",$expR1exit,'R1_EXIT'),
  @("$R1\EXIT_G1_FLAIL.validation.json",$expR1val,'R1_VAL'),
  @("$R1\STATUS.md",$expR1status,'R1_STATUS'),
  @("$R1\EXIT_G1_FLAIL.json.bak_20261113_234157",$expR1bak,'R1_EXIT_BAK')
)) {
  $fp=$row[0]; $ex=$row[1]; $lb=$row[2]
  if (-not (Test-Path $fp)) { Write-Output "$lb`_MISSING $fp"; exit 2 }
  $s=Get-Sha256 $fp
  if ($s -ne $ex) { Write-Output "$lb`_SHA_MISMATCH $s"; exit 2 }
  Write-Output "$lb`_OK $s"
}

foreach ($row in @(
  @("$G1P\work\K2_006A01_greybox_g1_phys.blend",$expSrc,'G1_PHYS_BLEND'),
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
Copy-Stage 'run_codex_g1_flail_r2.ps1' "$W\_runner\run_codex_g1_flail_r2.ps1"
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
Copy-Stage 'prompt_G1_FLAIL_r2.txt' "$W\logs\prompt_G1_FLAIL_r2.txt"
Copy-Stage 'run_live_playback.py' "$W\ref\run_live_playback.py" $expScript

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
  "$G1P\ref\1614_3588154883786494088.mp4",
  "$G2P\ref\1614_3588154883786494088.mp4",
  "$G3\ref\1614_3588154883786494088.mp4",
  "$G3P\ref\1614_3588154883786494088.mp4",
  "$G2\ref\1614_3588154883786494088.mp4",
  "$G1\ref\1614_3588154883786494088.mp4",
  "$Stage\ref\1614_3588154883786494088.mp4"
) "$W\ref\1614_3588154883786494088.mp4" $expRef

# Optional shotlist (do not fail the whole setup if missing; Codex can still work from BRIEF)
try {
  Copy-Verified @(
    "$G1P\ref\K2_006A01_shotlist.json",
    "$G1P\ref\layouts\K2_006A01_shotlist.json",
    "$G2P\ref\K2_006A01_shotlist.json",
    "$G3P\ref\K2_006A01_shotlist.json",
    "$Stage\ref\K2_006A01_shotlist.json"
  ) "$W\ref\K2_006A01_shotlist.json" $expShot
} catch {
  Write-Output ("SHOTLIST_OPTIONAL_SKIP " + $_)
}

# Read-only copy of accepted G1_PHYS film for comparison (into W\ref only)
Copy-Verified @(
  "$G1P\out\K2_006A01_g1_phys_L7.mp4"
) "$W\ref\K2_006A01_g1_phys_L7.mp4" $expG1Pfilm

# Re-confirm G1_PHYS source tree untouched after our copies
$srcNow=Get-Sha256 "$G1P\work\K2_006A01_greybox_g1_phys.blend"
if ($srcNow -ne $expSrc) { Write-Output "G1_PHYS_BLEND_MUTATED_DURING_SETUP $srcNow"; exit 2 }
$filmNow=Get-Sha256 "$G1P\out\K2_006A01_g1_phys_L7.mp4"
if ($filmNow -ne $expG1Pfilm) { Write-Output "G1_PHYS_FILM_MUTATED_DURING_SETUP $filmNow"; exit 2 }
$ma2=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm2=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma2 -ne $expA -or $mm2 -ne $expM) { Write-Output "MOTHER_MUTATED_DURING_SETUP"; exit 2 }

# Confirm packed playback has no -autoexit
$scriptTxt = Get-Content "$W\ref\run_live_playback.py" -Raw -Encoding UTF8
# only fail if the ffplay CMD list contains -autoexit (comments may mention the prohibition)
$cmdMatch = [regex]::Match($scriptTxt, 'CMD\s*=\s*\[(.*?)\]', [Text.RegularExpressions.RegexOptions]::Singleline)
if ($cmdMatch.Success -and ($cmdMatch.Groups[1].Value -match '-autoexit')) { Write-Output 'G5_SCRIPT_CMD_HAS_AUTOEXIT'; exit 2 }
Write-Output ("G5SCRIPT_SHA=" + (Get-Sha256 "$W\ref\run_live_playback.py"))
Write-Output ("VALIDATE_SHA=" + (Get-Sha256 "$W\_runner\validate_exit.ps1"))
Write-Output ("PROMPT_SHA=" + (Get-Sha256 "$W\logs\prompt_G1_FLAIL_r2.txt"))
Write-Output ("RUNNER_SHA=" + (Get-Sha256 "$W\_runner\run_codex_g1_flail_r2.ps1"))
Write-Output ("BRIEF_SHA=" + (Get-Sha256 "$W\BRIEF.md"))
Write-Output ("TASK_SHA=" + (Get-Sha256 "$W\TASK.md"))
# Re-confirm r1 FAIL EXIT / G1_PHYS untouched after pack install
$r1now=Get-Sha256 "$R1\EXIT_G1_FLAIL.json"
if ($r1now -ne $expR1exit) { Write-Output "R1_EXIT_MUTATED_DURING_SETUP $r1now"; exit 2 }
$srcNow2=Get-Sha256 "$G1P\work\K2_006A01_greybox_g1_phys.blend"
if ($srcNow2 -ne $expSrc) { Write-Output "G1_PHYS_BLEND_MUTATED_END $srcNow2"; exit 2 }
# Parser check: validate_exit.ps1 must be UTF-8 BOM so PS 5.1 accepts Chinese literals
$valFile="$W\_runner\validate_exit.ps1"
$bom = Get-Content -LiteralPath $valFile -Encoding Byte -TotalCount 3
if (-not ($bom.Length -ge 3 -and $bom[0] -eq 0xEF -and $bom[1] -eq 0xBB -and $bom[2] -eq 0xBF)) { Write-Output 'VALIDATE_MISSING_UTF8_BOM'; exit 2 }
$tok=$null; $err=$null
[void][System.Management.Automation.Language.Parser]::ParseFile($valFile, [ref]$tok, [ref]$err)
if ($err -and $err.Count -gt 0) { Write-Output ('VALIDATE_PARSE_FAIL ' + ($err | ForEach-Object { $_.ToString() } | Select-Object -First 5)); exit 2 }
Write-Output 'VALIDATE_PARSE_OK UTF8_BOM'
Write-Output 'SETUP_OK'
