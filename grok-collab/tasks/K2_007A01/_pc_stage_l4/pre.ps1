# Runner PreScript: re-verify frozen SHA and L4 work copy, write src_copy record, start loopback MCP host.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l4'
$RG2='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2'
$L3='C:\Users\Administrator\k2_replica\K2_007A01_layout_l3'
$ST='C:\Users\Administrator\k2_replica\K2_007A01_stitch'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expRG2='f5b286bb8123a8df76e6d87086dd4c8118ac78fa3f32813e4962e6b2e4750174'
$expCam='1423b2bef3edadac12df51d34e0e20524afa41b697ab1ada7b08c11dc8411681'
$expSquad='82e98117b09c688b96e5d831f591a56383e327ad1a5cb48f681962420a1a7282'
$expExitL3='9f827a0ce1c39d9e3dc18661307100fe6a6dc56e06898bdf3f291d799f742d84'
$expRG2film='0ee243796a9e2d4dd8bfdec131b2e64534f02be861a643aa1718b44d3d852c61'
$expExitRG2='b61b25b7c559cd4bd35d52f93904b808f111e792b07dee6c1f491173bb6f75ef'
$expFull='2a1c82f0b319922c5ab62d8c0ac9abb04fae84901a1ab2cfb5561d486d05c169'
$expRef='2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f'
New-Item -ItemType Directory -Force "$W\work","$W\qa","$W\logs","$W\out","$W\out\compare" | Out-Null
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
$rg2src="$RG2\work\K2_007A01_rerender_rg2.blend"
$rg2sha=Get-Sha256 $rg2src
if ($rg2sha -ne $expRG2) { Write-Output "RG2_SRC_SHA_MISMATCH $rg2sha"; exit 2 }
$rg2f=Get-Sha256 "$RG2\out\K2_007A01_rg2_S05-S06.mp4"
if ($rg2f -ne $expRG2film) { Write-Output "RG2_FILM_SHA_MISMATCH $rg2f"; exit 2 }
$exrg2=Get-Sha256 "$RG2\EXIT_RG2.json"
if ($exrg2 -ne $expExitRG2) { Write-Output "EXIT_RG2_SHA_MISMATCH $exrg2"; exit 2 }
$cam=Get-Sha256 "$L3\qa\camera_plan.json"
if ($cam -ne $expCam) { Write-Output "L3_CAMERA_PLAN_SHA_MISMATCH $cam"; exit 2 }
$sq=Get-Sha256 "$L3\qa\squad_timeline.json"
if ($sq -ne $expSquad) { Write-Output "L3_SQUAD_SHA_MISMATCH $sq"; exit 2 }
$exl3=Get-Sha256 "$L3\EXIT_L3.json"
if ($exl3 -ne $expExitL3) { Write-Output "EXIT_L3_SHA_MISMATCH $exl3"; exit 2 }
$full=Get-Sha256 "$ST\out\K2_007A01_full_0-26.mp4"
if ($full -ne $expFull) { Write-Output "FULL_0_26_SHA_MISMATCH $full"; exit 2 }
$ca="$W\work\K2_007A01_layout_l4.blend"
if (-not (Test-Path $ca)) { Write-Output "L4_BLEND_MISSING $ca"; exit 2 }
$got=Get-Sha256 $ca
if ($got -ne $expRG2) { Write-Output "L4_COPY_SHA_MISMATCH $got"; exit 2 }
$ref=Get-Sha256 "$W\ref\1614_20260917-150825.mp4"
if ($ref -ne $expRef) { Write-Output "REF_SHA_MISMATCH $ref"; exit 2 }
$before=[ordered]@{
  checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  src=$rg2src
  src_sha=$rg2sha
  copy_path=$ca
  copy_sha_at_start=$got
  rg2_film_sha=$rg2f
  exit_rg2_sha=$exrg2
  l3_camera_plan_sha=$cam
  l3_squad_timeline_sha=$sq
  exit_l3_sha=$exl3
  full_0_26_sha=$full
  mother_assembled=$ma
  mother_modules=$mm
  ref_sha=$ref
}
[IO.File]::WriteAllText("$W\qa\src_copy_sha_before.json", ($before|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
[IO.File]::WriteAllText("$W\qa\runner_input_sha.json", ($before|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK RG2_SRC_OK L4_COPY_OK copy=$got"
$venv='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv'
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) { Write-Output 'VENV_MISSING'; exit 3 }
& powershell -NoProfile -ExecutionPolicy Bypass -File "$W\_mcp\start_host.ps1"
exit $LASTEXITCODE
