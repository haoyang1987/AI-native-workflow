# G3_PHYS_G5 PreScript: verify frozen SHAs. No Blender, no MCP. Do NOT copy or overwrite work blend / film / original EXIT.
# Move leftover G5 evidence out of the way so the official script can run. Backup STATUS.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expMod='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expFilm='043a94f720d0a47fc7e5aa2752b910b60495c38da5d1c213a18822aa4579b39a'
$expBlend='6287ef7918a1236900429972d95a8a5d3269974f8ee53ac253ad84512b92cb3c'
$expOrig='b7ccb1af4b3d85d4ac97cb283abf301263a342ec4ec00f05fe0c989a876e0fe4'
$expVal='f33f7085a07f308dc1bfac4222ea69c995c2e7c8e3a609c7351f9cd12340370e'
$expScript='11a1773f7b05982c9b6d35b106a781914898ac984c7b312de32e37de6e9b92fb'
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }
function Need([string]$p,[string]$exp,[string]$label){
  if (-not (Test-Path -LiteralPath $p)) { Write-Output "MISSING $label $p"; exit 2 }
  $s=Get-Sha256 $p
  if ($s -ne $exp) { Write-Output "SHA_MISMATCH $label expected=$exp actual=$s path=$p"; exit 2 }
  Write-Output "OK $label $s"
  return $s
}
New-Item -ItemType Directory -Force "$W\qa","$W\logs","$W\out","$W\qa\g5_playback","$W\ref" | Out-Null
$ma=Need "$M\K2_SCN01_assembled_v3e_r9.blend" $expA 'assembled'
$mm=Need "$M\K2_SCN01_modules_v3e_r9.blend" $expMod 'modules'
$film=Need "$W\out\K2_006A01_g3_phys_L11.mp4" $expFilm 'film'
$blend=Need "$W\work\K2_006A01_greybox_g3_phys.blend" $expBlend 'blend'
$orig=Need "$W\EXIT_G3_PHYS.json" $expOrig 'orig_exit'
$oval=Need "$W\EXIT_G3_PHYS.validation.json" $expVal 'orig_validation'
$pbSha=Need "$W\ref\run_live_playback.py" $expScript 'playback_script_after'
# Move leftover playback evidence so the official script will start. Do not delete.
$bak="FAKESECRET_k1l2m3n4o5p6q7r8s9t0"
$moved=@()
$candidates=@(
  "$W\qa\g5_playback\start.png",
  "$W\qa\g5_playback\end.png",
  "$W\qa\g5_playback\result.json",
  "$W\qa\g5_playback\ffplay_stderr.log",
  "$W\qa\g5_playback.json"
)
$needMove=$false
foreach ($c in $candidates) { if (Test-Path -LiteralPath $c) { $needMove=$true } }
if ($needMove) {
  New-Item -ItemType Directory -Force $bak | Out-Null
  foreach ($c in $candidates) {
    if (Test-Path -LiteralPath $c) {
      $dest = Join-Path $bak (Split-Path $c -Leaf)
      if (Test-Path -LiteralPath $dest) { $dest = $dest + '.bak_' + (Get-Date -Format 'HHmmss') }
      Move-Item -LiteralPath $c -Destination $dest
      $moved += $dest
      Write-Output ("MOVED_G5_LEFTOVER " + $c + " -> " + $dest)
    }
  }
}
# confirm playback dir is clear of the four guarded names
foreach ($n in @('result.json','start.png','end.png','ffplay_stderr.log')) {
  if (Test-Path -LiteralPath (Join-Path "$W\qa\g5_playback" $n)) {
    Write-Output ("G5_DIR_STILL_HAS $n"); exit 2
  }
}
if (Test-Path "$W\STATUS.md") {
  $ts=Get-Date -Format 'yyyyMMdd_HHmmss'
  Copy-Item -LiteralPath "$W\STATUS.md" -Destination "$W\STATUS.md.bak_g5_$ts" -Force
  Write-Output ("BACKED_UP_STATUS sha=" + (Get-Sha256 "$W\STATUS.md.bak_g5_$ts"))
}
# Re-confirm frozen files unchanged after moves/backups
[void](Need "$W\out\K2_006A01_g3_phys_L11.mp4" $expFilm 'film_after_pre')
[void](Need "$W\work\K2_006A01_greybox_g3_phys.blend" $expBlend 'blend_after_pre')
[void](Need "$W\EXIT_G3_PHYS.json" $expOrig 'orig_exit_after_pre')
[void](Need "$W\EXIT_G3_PHYS.validation.json" $expVal 'orig_validation_after_pre')
$o=[ordered]@{
  checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  mother_assembled=$ma
  mother_modules=$mm
  film=$film
  blend=$blend
  orig_exit=$orig
  orig_validation=$oval
  playback_script_sha=$pbSha
  playback_script_sha_before='16d52274fa11865673369bc8943995461edbdedec02f20f57476c390ffd052c3'
  leftover_moved=$moved
  blender_started=$false
  mcp_started=$false
}
[IO.File]::WriteAllText("$W\qa\g3_phys_g5_preflight.json", ($o|ConvertTo-Json -Depth 5), (New-Object Text.UTF8Encoding $false))
Write-Output "PRE_OK NO_BLENDER NO_MCP"
exit 0
