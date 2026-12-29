# Runner PreScript: re-verify frozen SHA and L4 r2 work copy, write src_copy record, place reused measurements, start loopback MCP host.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r2'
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
$expAgents='96e8dd079231c590b9d494a7b146a2a330f23c538e1bf9edadc9d28e4b6ed733'
$expK2='6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505'
$expCreative='34b5ee981f0dfd0da0d94a391dae63a52cbf4193995a518e9bdbb3939645578b'
$expTimeline='640d45486b15fa1424502d2d17f8015f17816c885f7336b9bb7770be6872df1f'
$expContact='b2ad55e17be7c9c0d2a319512ce8fcdfc897a3ff6ee52811ef140bb95f0ede18'
$expShot='8b98815278b989dc6160c0447bef08c35127e88c76d380cc42850f1335bde200'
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
$ca="$W\work\K2_007A01_layout_l4_r2.blend"
if (-not (Test-Path $ca)) { Write-Output "L4_R2_BLEND_MISSING $ca"; exit 2 }
$got=Get-Sha256 $ca
if ($got -ne $expRG2) { Write-Output "L4_R2_COPY_SHA_MISMATCH $got"; exit 2 }
$ref=Get-Sha256 "$W\ref\1614_20260917-150825.mp4"
if ($ref -ne $expRef) { Write-Output "REF_SHA_MISMATCH $ref"; exit 2 }
$agents=Get-Sha256 "$W\_rules\AGENTS.md"
if ($agents -ne $expAgents) { Write-Output "AGENTS_SHA_MISMATCH $agents"; exit 2 }
$k2=Get-Sha256 "$W\_rules\K2.md"
if ($k2 -ne $expK2) { Write-Output "K2_SHA_MISMATCH $k2"; exit 2 }
$creative=Get-Sha256 "$W\ref\CREATIVE_breakdown_v0.md"
if ($creative -ne $expCreative) { Write-Output "CREATIVE_SHA_MISMATCH $creative"; exit 2 }
$shot=Get-Sha256 "$W\ref\l2\K2_007A01_shotlist.json"
if ($shot -ne $expShot) { Write-Output "SHOTLIST_SHA_MISMATCH $shot"; exit 2 }
$srcTl="$W\ref\l4_r1\ref_timeline_26-end.json"
$srcCt="$W\ref\l4_r1\ref_contact_26-end.png"
$tl=Get-Sha256 $srcTl
if ($tl -ne $expTimeline) { Write-Output "REUSE_TIMELINE_SHA_MISMATCH $tl"; exit 2 }
$ct=Get-Sha256 $srcCt
if ($ct -ne $expContact) { Write-Output "REUSE_CONTACT_SHA_MISMATCH $ct"; exit 2 }
Copy-Item -LiteralPath $srcTl -Destination "$W\qa\ref_timeline_26-end.json" -Force
Copy-Item -LiteralPath $srcCt -Destination "$W\qa\ref_contact_26-end.png" -Force
$tl2=Get-Sha256 "$W\qa\ref_timeline_26-end.json"
$ct2=Get-Sha256 "$W\qa\ref_contact_26-end.png"
if ($tl2 -ne $expTimeline) { Write-Output "QA_TIMELINE_SHA_MISMATCH $tl2"; exit 2 }
if ($ct2 -ne $expContact) { Write-Output "QA_CONTACT_SHA_MISMATCH $ct2"; exit 2 }
Write-Output "REUSE_MEASUREMENTS_PLACED timeline=$tl2 contact=$ct2"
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
  rules_agents=$agents
  rules_k2=$k2
  ref_creative=$creative
  ref_shotlist=$shot
  reuse_timeline=$tl2
  reuse_contact=$ct2
}
[IO.File]::WriteAllText("$W\qa\src_copy_sha_before.json", ($before|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
[IO.File]::WriteAllText("$W\qa\runner_input_sha.json", ($before|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK RG2_SRC_OK L4_R2_COPY_OK AGENTS_OK CREATIVE_OK copy=$got"
$venv='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv'
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) { Write-Output 'VENV_MISSING'; exit 3 }
& powershell -NoProfile -ExecutionPolicy Bypass -File "$W\_mcp\start_host.ps1"
exit $LASTEXITCODE
