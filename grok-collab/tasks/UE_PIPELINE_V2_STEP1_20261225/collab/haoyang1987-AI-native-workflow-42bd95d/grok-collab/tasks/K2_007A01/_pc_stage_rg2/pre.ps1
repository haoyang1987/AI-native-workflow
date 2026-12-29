# Runner PreScript: re-verify frozen SHA and RG2 work copy, write src_copy record, start loopback MCP host.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2'
$RG1='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1'
$L3='C:\Users\Administrator\k2_replica\K2_007A01_layout_l3'
$G1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expSrc='c7c796e05353c1f546da7c7b0acf9af71e917a8b01950e4e92f5620e2aa001d0'
$expL3='b1df2dc80afbc9f258bcf1e9b67711e6a72a4760cef4e8167e55a48ecc2a8fa5'
$expG2film='e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15'
$expG1film='182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b'
$expRef='2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f'
$expCam='1423b2bef3edadac12df51d34e0e20524afa41b697ab1ada7b08c11dc8411681'
$expSquad='82e98117b09c688b96e5d831f591a56383e327ad1a5cb48f681962420a1a7282'
$expHorde='a9e7259a50f6e00ea1125c7ba24a5b22ce435909701c6d3a1799744ac7bc740d'
$expExitL3='9f827a0ce1c39d9e3dc18661307100fe6a6dc56e06898bdf3f291d799f742d84'
$expCamEnd='ee238505b997b88ea3d413eb6186fb8f288010e918f0267c8e32572c6c97d135'
$expExitRg1='6ce55548de41547ad55526e63dc22c1eee4fa849bd0cd713ffe9a0ab45906699'
$expRg1film='8f3a4aed5adb31d9c5972aa3cee10f5039addd772a9e9e6db58efc6904b333bf'
New-Item -ItemType Directory -Force "$W\work","$W\qa","$W\logs","$W\out","$W\out\compare" | Out-Null
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
$rg1src="$RG1\work\K2_007A01_rerender_rg1.blend"
$rg1sha=Get-Sha256 $rg1src
if ($rg1sha -ne $expSrc) { Write-Output "RG1_SRC_SHA_MISMATCH $rg1sha"; exit 2 }
$l3sha=Get-Sha256 "$L3\work\K2_007A01_layout_l3.blend"
if ($l3sha -ne $expL3) { Write-Output "L3_WORK_SHA_MISMATCH $l3sha"; exit 2 }
$g2f=Get-Sha256 "$G2\out\K2_007A01_g2_S05-S06.mp4"
if ($g2f -ne $expG2film) { Write-Output "G2_FILM_SHA_MISMATCH $g2f"; exit 2 }
$g1f=Get-Sha256 "$G1\out\K2_007A01_g1_S01-S04.mp4"
if ($g1f -ne $expG1film) { Write-Output "G1_FILM_SHA_MISMATCH $g1f"; exit 2 }
$rg1f=Get-Sha256 "$RG1\out\K2_007A01_rg1_S01-S04.mp4"
if ($rg1f -ne $expRg1film) { Write-Output "RG1_FILM_SHA_MISMATCH $rg1f"; exit 2 }
$exrg1=Get-Sha256 "$RG1\EXIT_RG1.json"
if ($exrg1 -ne $expExitRg1) { Write-Output "EXIT_RG1_SHA_MISMATCH $exrg1"; exit 2 }
$camEndSrc=Get-Sha256 "$RG1\qa\camera_end_16s.json"
if ($camEndSrc -ne $expCamEnd) { Write-Output "CAMERA_END_SRC_SHA_MISMATCH $camEndSrc"; exit 2 }
$ca="$W\work\K2_007A01_rerender_rg2.blend"
if (-not (Test-Path $ca)) { Write-Output "RG2_BLEND_MISSING $ca"; exit 2 }
$got=Get-Sha256 $ca
if ($got -ne $expSrc) { Write-Output "RG2_COPY_SHA_MISMATCH $got"; exit 2 }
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
$camEndRef=Get-Sha256 "$W\ref\rg1\camera_end_16s.json"
if ($camEndRef -ne $expCamEnd) { Write-Output "CAMERA_END_REF_SHA_MISMATCH $camEndRef"; exit 2 }
# source trees themselves must still equal the locks (do not write them)
$camSrc=Get-Sha256 "$L3\qa\camera_plan.json"
$sqSrc=Get-Sha256 "$L3\qa\squad_timeline.json"
$hoSrc=Get-Sha256 "$L3\qa\horde_plan.json"
$exSrc=Get-Sha256 "$L3\EXIT_L3.json"
if ($camSrc -ne $expCam -or $sqSrc -ne $expSquad -or $hoSrc -ne $expHorde -or $exSrc -ne $expExitL3) {
  Write-Output "L3_LOCKS_MUTATED cam=$camSrc squad=$sqSrc horde=$hoSrc exit=$exSrc"; exit 2
}
$before=[ordered]@{
  checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  src=$rg1src
  src_sha=$rg1sha
  copy_path=$ca
  copy_sha_at_start=$got
  camera_end_16s_sha=$camEndRef
  exit_rg1_sha=$exrg1
  rg1_film_sha=$rg1f
  g2_film_sha=$g2f
  g1_film_sha=$g1f
  l3_work_sha=$l3sha
  mother_assembled=$ma
  mother_modules=$mm
  ref_sha=$ref
  camera_plan_sha=$cam
  squad_timeline_sha=$sq
  horde_plan_sha=$ho
  exit_l3_sha=$ex
}
[IO.File]::WriteAllText("$W\qa\src_copy_sha_before.json", ($before|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); mother_assembled=$ma; mother_modules=$mm; rg1_src=$rg1src; rg1_src_sha=$rg1sha; copy_path=$ca; copy_sha_at_start=$got; camera_end_16s=$camEndRef; rg1_film=$rg1f; g2_film=$g2f; g1_film=$g1f; l3_work=$l3sha; ref=$ref }
[IO.File]::WriteAllText("$W\qa\runner_input_sha.json", ($o|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK RG1_SRC_OK RG2_COPY_OK copy=$got"
$venv='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv'
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) { Write-Output 'VENV_MISSING'; exit 3 }
& powershell -NoProfile -ExecutionPolicy Bypass -File "$W\_mcp\start_host.ps1"
exit $LASTEXITCODE
