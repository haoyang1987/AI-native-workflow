# G1_PHYS_G5 PreScript: verify frozen SHAs. No Blender, no MCP. Do not modify original EXIT/validation/film/blend.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expMod='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expFilm='80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823'
$expBlend='3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23'
$expOrig='db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c'
$expVal='d6660ef0634383677a39fcf3a677f49b59e7c473dd635bdb8a1246cb931b8218'
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
function Need([string]$p,[string]$exp,[string]$label){
  if (-not (Test-Path -LiteralPath $p)) { Write-Output "MISSING $label $p"; exit 2 }
  $s=Get-Sha256 $p
  if ($s -ne $exp) { Write-Output "SHA_MISMATCH $label expected=$exp actual=$s path=$p"; exit 2 }
  Write-Output "OK $label $s"
  return $s
}
New-Item -ItemType Directory -Force "$W\qa","$W\logs","$W\out","$W\qa\g5_playback" | Out-Null
$ma=Need "$M\K2_SCN01_assembled_v3e_r9.blend" $expA 'assembled'
$mm=Need "$M\K2_SCN01_modules_v3e_r9.blend" $expMod 'modules'
$film=Need "$W\out\K2_006A01_g1_phys_L7.mp4" $expFilm 'film'
$blend=Need "$W\work\K2_006A01_greybox_g1_phys.blend" $expBlend 'blend'
$orig=Need "$W\EXIT_G1_PHYS.json" $expOrig 'orig_exit'
$oval=Need "$W\EXIT_G1_PHYS.validation.json" $expVal 'orig_validation'
if (-not (Test-Path "$W\qa\g5_playback\run_live_playback.py")) { Write-Output 'MISSING playback script'; exit 2 }
$pbSha=Get-Sha256 "$W\qa\g5_playback\run_live_playback.py"
if (Test-Path "$W\STATUS.md") {
  $ts=Get-Date -Format 'yyyyMMdd_HHmmss'
  Copy-Item -LiteralPath "$W\STATUS.md" -Destination "$W\STATUS.md.bak_g5_$ts" -Force
  Write-Output ("BACKED_UP_STATUS sha=" + (Get-Sha256 "$W\STATUS.md.bak_g5_$ts"))
}
$o=[ordered]@{
  checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  mother_assembled=$ma
  mother_modules=$mm
  film=$film
  blend=$blend
  orig_exit=$orig
  orig_validation=$oval
  playback_script_sha=$pbSha
  blender_started=$false
  mcp_started=$false
}
[IO.File]::WriteAllText("$W\qa\g1_phys_g5_preflight.json", ($o|ConvertTo-Json -Depth 5), (New-Object Text.UTF8Encoding $false))
Write-Output "PRE_OK NO_BLENDER NO_MCP"
exit 0
