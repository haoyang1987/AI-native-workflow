# Runner PreScript: re-verify frozen SHA and L4 r3 work copy, write src_copy record, start loopback MCP host.
# Do NOT Copy-Item measurements into qa/ (r2 failed freshness because Copy-Item kept old mtime).
# Codex must byte-rewrite qa\ref_timeline_26-end.json and qa\ref_contact_26-end.png in this session.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r3'
$RG2='C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2'
$L3='C:\Users\Administrator\k2_replica\K2_007A01_layout_l3'
$L4R2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l4_r2'
$ST='C:\Users\Administrator\k2_replica\K2_007A01_stitch'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expRG2='f5b286bb8123a8df76e6d87086dd4c8118ac78fa3f32813e4962e6b2e4750174'
$expR2Work='1027834c53a5ba7c5d2ae64a6d74bf83c9d2ceedb84f0bb31b034f63cca0fcb1'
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
$r2src="$L4R2\work\K2_007A01_layout_l4_r2.blend"
if (-not (Test-Path -LiteralPath $r2src)) { Write-Output "R2_BLEND_MISSING $r2src"; exit 2 }
$r2sha=Get-Sha256 $r2src
if ($r2sha -ne $expR2Work) { Write-Output "R2_LAYOUT_WORK_SHA_MISMATCH $r2sha"; exit 2 }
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
$ca="$W\work\K2_007A01_layout_l4_r3.blend"
if (-not (Test-Path $ca)) { Write-Output "L4_R3_BLEND_MISSING $ca"; exit 2 }
$got=Get-Sha256 $ca
if ($got -ne $expR2Work) { Write-Output "L4_R3_COPY_SHA_MISMATCH $got expected=$expR2Work"; exit 2 }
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
# Verify locked sources only. Do not place into qa/.
$srcTl=$null; $srcCt=$null
foreach ($c in @("$W\ref\l4_r2\ref_timeline_26-end.json","$W\ref\l4_r1\ref_timeline_26-end.json")) {
  if (Test-Path $c) { $s=Get-Sha256 $c; if ($s -eq $expTimeline) { $srcTl=$c; $tl=$s; break } }
}
foreach ($c in @("$W\ref\l4_r2\ref_contact_26-end.png","$W\ref\l4_r1\ref_contact_26-end.png")) {
  if (Test-Path $c) { $s=Get-Sha256 $c; if ($s -eq $expContact) { $srcCt=$c; $ct=$s; break } }
}
if (-not $srcTl) { Write-Output 'REUSE_TIMELINE_SOURCE_MISSING_OR_MISMATCH'; exit 2 }
if (-not $srcCt) { Write-Output 'REUSE_CONTACT_SOURCE_MISSING_OR_MISMATCH'; exit 2 }
if (Test-Path "$W\qa\ref_timeline_26-end.json") { Write-Output 'WARN_QA_TIMELINE_ALREADY_EXISTS (Codex must still byte-rewrite in session)' }
if (Test-Path "$W\qa\ref_contact_26-end.png") { Write-Output 'WARN_QA_CONTACT_ALREADY_EXISTS (Codex must still byte-rewrite in session)' }
Write-Output "REUSE_MEASUREMENT_SOURCES_OK timeline_src=$srcTl sha=$tl contact_src=$srcCt sha=$ct (not copied into qa/)"
$before=[ordered]@{
  checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  src=$r2src
  src_sha=$r2sha
  r2_layout_work_sha=$expR2Work
  rg2_work_sha=$rg2sha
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
  reuse_timeline_src=$srcTl
  reuse_timeline=$tl
  reuse_contact_src=$srcCt
  reuse_contact=$ct
}
[IO.File]::WriteAllText("$W\qa\src_copy_sha_before.json", ($before|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
[IO.File]::WriteAllText("$W\qa\runner_input_sha.json", ($before|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK RG2_SRC_OK L4_R3_COPY_OK AGENTS_OK CREATIVE_OK copy=$got"
$venv='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv'
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) { Write-Output 'VENV_MISSING'; exit 3 }
& powershell -NoProfile -ExecutionPolicy Bypass -File "$W\_mcp\start_host.ps1"
exit $LASTEXITCODE
