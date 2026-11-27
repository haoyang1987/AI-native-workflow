# Runner PreScript: re-verify frozen SHA and RG1 work copy, write src_copy record, start loopback MCP host.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1'
$L3='C:\Users\Administrator\k2_replica\K2_007A01_layout_l3'
$G1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expSrc='b1df2dc80afbc9f258bcf1e9b67711e6a72a4760cef4e8167e55a48ecc2a8fa5'
$expG2film='e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15'
$expG1film='182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b'
$expRef='2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f'
$expCam='1423b2bef3edadac12df51d34e0e20524afa41b697ab1ada7b08c11dc8411681'
$expSquad='82e98117b09c688b96e5d831f591a56383e327ad1a5cb48f681962420a1a7282'
$expHorde='a9e7259a50f6e00ea1125c7ba24a5b22ce435909701c6d3a1799744ac7bc740d'
$expExitL3='9f827a0ce1c39d9e3dc18661307100fe6a6dc56e06898bdf3f291d799f742d84'
New-Item -ItemType Directory -Force "$W\work","$W\qa","$W\logs","$W\out","$W\out\compare" | Out-Null
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
$l3src="$L3\work\K2_007A01_layout_l3.blend"
$l3sha=Get-Sha256 $l3src
if ($l3sha -ne $expSrc) { Write-Output "L3_SRC_SHA_MISMATCH $l3sha"; exit 2 }
$g2f=Get-Sha256 "$G2\out\K2_007A01_g2_S05-S06.mp4"
if ($g2f -ne $expG2film) { Write-Output "G2_FILM_SHA_MISMATCH $g2f"; exit 2 }
$g1f=Get-Sha256 "$G1\out\K2_007A01_g1_S01-S04.mp4"
if ($g1f -ne $expG1film) { Write-Output "G1_FILM_SHA_MISMATCH $g1f"; exit 2 }
$ca="$W\work\K2_007A01_rerender_rg1.blend"
if (-not (Test-Path $ca)) { Write-Output "RG1_BLEND_MISSING $ca"; exit 2 }
$got=Get-Sha256 $ca
if ($got -ne $expSrc) { Write-Output "RG1_COPY_SHA_MISMATCH $got"; exit 2 }
$ref=Get-Sha256 "$W\ref\1614_20260917-150825.mp4"
if ($ref -ne $expRef) { Write-Output "REF_SHA_MISMATCH $ref"; exit 2 }
$cam=Get-Sha256 "$W\ref\l3\camera_plan.json"
if ($cam -ne $expCam) { Write-Output "CAM_REF_SHA_MISMATCH $cam"; exit 2 }
$sq=Get-Sha256 "$W\ref\l3\squad_timeline.json"
if ($sq -ne $expSquad) { Write-Output "SQUAD_REF_SHA_MISMATCH $sq"; exit 2 }
$ho=Get-Sha256 "$W\ref\l3\horde_plan.json"
if ($ho -ne $expHorde) { Write-Output "HORDE_REF_SHA_MISMATCH $ho"; exit 2 }
$ex=Get-Sha256 "$W\ref\l3\EXIT_L3.json"
if ($ex -ne $expExitL3) { Write-Output "EXITL3_REF_SHA_MISMATCH $ex"; exit 2 }
# L3 source itself must still equal the lock (do not write L3)
$camSrc=Get-Sha256 "$L3\qa\camera_plan.json"
$sqSrc=Get-Sha256 "$L3\qa\squad_timeline.json"
$hoSrc=Get-Sha256 "$L3\qa\horde_plan.json"
$exSrc=Get-Sha256 "$L3\EXIT_L3.json"
if ($camSrc -ne $expCam -or $sqSrc -ne $expSquad -or $hoSrc -ne $expHorde -or $exSrc -ne $expExitL3) {
  Write-Output "L3_LOCKS_MUTATED cam=$camSrc squad=$sqSrc horde=$hoSrc exit=$exSrc"; exit 2
}
$before=[ordered]@{
  checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  src=$l3src
  src_sha=$l3sha
  copy_path=$ca
  copy_sha_at_start=$got
  g2_film_sha=$g2f
  g1_film_sha=$g1f
  mother_assembled=$ma
  mother_modules=$mm
  ref_sha=$ref
  camera_plan_sha=$cam
  squad_timeline_sha=$sq
  horde_plan_sha=$ho
  exit_l3_sha=$ex
}
[IO.File]::WriteAllText("$W\qa\src_copy_sha_before.json", ($before|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); mother_assembled=$ma; mother_modules=$mm; l3_src=$l3src; l3_src_sha=$l3sha; copy_path=$ca; copy_sha_at_start=$got; g2_film=$g2f; g1_film=$g1f; ref=$ref }
[IO.File]::WriteAllText("$W\qa\runner_input_sha.json", ($o|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK L3_SRC_OK RG1_COPY_OK copy=$got"
$venv='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv'
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) { Write-Output 'VENV_MISSING'; exit 3 }
& powershell -NoProfile -ExecutionPolicy Bypass -File "$W\_mcp\start_host.ps1"
exit $LASTEXITCODE
