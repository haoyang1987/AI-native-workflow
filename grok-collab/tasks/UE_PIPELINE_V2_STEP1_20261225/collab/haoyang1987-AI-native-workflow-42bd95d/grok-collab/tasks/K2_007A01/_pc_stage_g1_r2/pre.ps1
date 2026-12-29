# G1_r2 PreScript: verify frozen SHAs, backup old EXIT/STATUS/review. No Blender, no MCP.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\work\K2_007A01_layout_l2_copy.blend'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expFilm='182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b'
$expBlend='9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92'
$expCol='7d03ab02bce589248c87bb21b21230b7fea68d09f78b62cf0301fa5e80d584b8'
$expL2='8bbe03d2dfd6ef33f0db4ccbb3893e9917e5d57b54116817cbc05a819e4df6f2'
$expExit='3353fe01f8be46e555d61e325c536e98092e201321ba0a54cdb38dcc840b37ef'
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
function Need([string]$p,[string]$exp,[string]$label){
  if (-not (Test-Path -LiteralPath $p)) { Write-Output "MISSING $label $p"; exit 2 }
  $s=Get-Sha256 $p
  if ($s -ne $exp) { Write-Output "SHA_MISMATCH $label expected=$exp actual=$s path=$p"; exit 2 }
  Write-Output "OK $label $s"
  return $s
}
New-Item -ItemType Directory -Force "$W\qa","$W\logs","$W\out","$W\qa\g5_playback_r2" | Out-Null
$ma=Need "$M\K2_SCN01_assembled_v3e_r9.blend" $expA 'assembled'
$mm=Need "$M\K2_SCN01_modules_v3e_r9.blend" $expM 'modules'
$film=Need "$W\out\K2_007A01_g1_S01-S04.mp4" $expFilm 'film'
$blend=Need "$W\work\K2_007A01_greybox_g1.blend" $expBlend 'blend'
$col=Need "$W\qa\K2_007A01_g1_collision_summary.json" $expCol 'collision'
$l2=Need $L2 $expL2 'l2copy'
if (Test-Path "$W\EXIT_G1.json") {
  $es=Get-Sha256 "$W\EXIT_G1.json"
  if ($es -ne $expExit) { Write-Output "SHA_MISMATCH orig_exit expected=$expExit actual=$es"; exit 2 }
  Write-Output "OK orig_exit $es"
}
$ts=Get-Date -Format 'yyyyMMdd_HHmmss'
$bakDir=Join-Path $W ("bak_g1_fail_$ts")
New-Item -ItemType Directory -Force $bakDir | Out-Null
foreach ($rel in @('EXIT_G1.json','EXIT_G1.validation.json','STATUS.md','qa\greybox_review.json')) {
  $src=Join-Path $W $rel
  if (Test-Path -LiteralPath $src) {
    $dest=Join-Path $bakDir (Split-Path $rel -Leaf)
    Copy-Item -LiteralPath $src -Destination $dest -Force
    Write-Output ("BACKED_UP $rel -> $dest sha=" + (Get-Sha256 $dest))
  }
}
# Also timestamped siblings next to originals (BRIEF requires bak with timestamp).
foreach ($pair in @(
  @("$W\EXIT_G1.json", "$W\EXIT_G1.json.bak_$ts"),
  @("$W\STATUS.md", "$W\STATUS.md.bak_$ts"),
  @("$W\qa\greybox_review.json", "$W\qa\greybox_review.json.bak_$ts")
)) {
  if (Test-Path -LiteralPath $pair[0]) { Copy-Item -LiteralPath $pair[0] -Destination $pair[1] -Force }
}
$csvSha='ABSENT'
if (Test-Path "$W\qa\K2_007A01_g1_collision_per_frame.csv") { $csvSha=Get-Sha256 "$W\qa\K2_007A01_g1_collision_per_frame.csv" }
$o=[ordered]@{
  checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  bak_dir=$bakDir
  mother_assembled=$ma
  mother_modules=$mm
  film=$film
  blend=$blend
  collision=$col
  collision_csv=$csvSha
  l2copy=$l2
  orig_exit=$expExit
  blender_started=$false
  mcp_started=$false
}
[IO.File]::WriteAllText("$W\qa\g1_r2_preflight.json", ($o|ConvertTo-Json -Depth 5), (New-Object Text.UTF8Encoding $false))
Write-Output "PRE_OK NO_BLENDER NO_MCP"
exit 0
