# Diagnostic PreScript: verify no Blender/MCP will be or is running. Do not start host, do not load blend, do not copy work blend.
$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_006A01_g1_flail_cache_cause_r1'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$bl=Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { Write-Output 'PRE_BLENDER_RUNNING'; exit 2 }
$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { Write-Output 'PRE_PORT_9876_BUSY'; exit 2 }
# freeze r10 (read-only)
$expExit='d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a'; $expVal='1fa47b8390ef448a4cbb9be3557d38c010ce65c126b60998f228f8c9efd86304'; $expAsk='39c15693d193fe27896bb6ed1e6d2ab6c29782c8bd6189b45894872d4f28a1ea'; $expBlend='16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8'
$e=Get-Sha256 "$R10\EXIT_G1_FLAIL_r10.json"; if ($e -ne $expExit) { Write-Output "R10_EXIT_MUTATED $e"; exit 2 }
$v=Get-Sha256 "$R10\EXIT_G1_FLAIL_r10.validation.json"; if ($v -ne $expVal) { Write-Output "R10_VAL_MUTATED $v"; exit 2 }
$a=Get-Sha256 "$R10\ASK_G1_FLAIL_r10.json"; if ($a -ne $expAsk) { Write-Output "R10_ASK_MUTATED $a"; exit 2 }
$b=Get-Sha256 "$R10\work\K2_006A01_greybox_g1_flail.blend"; if ($b -ne $expBlend) { Write-Output "R10_BLEND_MUTATED $b"; exit 2 }
if (Test-Path "$R10\RUNNING.lock") { Write-Output 'R10_LIVE_LOCK_EXISTS'; exit 2 }
New-Item -ItemType Directory -Force "$W\qa","$W\logs","$W\raw" | Out-Null
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); blender_started=$false; mcp_started=$false; host_started=$false; work_blend_loaded=$false; r10_exit=$e; r10_val=$v; r10_ask=$a; r10_blend=$b }
$o | ConvertTo-Json | Set-Content "$W\qa\diag_pre.json" -Encoding UTF8
Write-Output 'PRE_DIAGNOSTIC_OK NO_BLENDER NO_MCP'
exit 0
