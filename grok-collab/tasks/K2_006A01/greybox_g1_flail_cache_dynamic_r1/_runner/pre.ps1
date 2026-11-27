# Dispatch PreScript: do NOT start Blender/MCP, do NOT copy work blend/cache (A is Codex after HEADER).
$ErrorActionPreference='Stop'
$W='C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726'
$R10='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10'
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$bl=Get-Process -Name blender -ErrorAction SilentlyContinue
if ($bl) { Write-Output 'PRE_BLENDER_RUNNING'; exit 2 }
$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($busy) { Write-Output 'PRE_PORT_9876_BUSY'; exit 2 }
$e=Get-Sha256 "$R10\EXIT_G1_FLAIL_r10.json"; if ($e -ne 'd075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a') { Write-Output "R10_EXIT_MUTATED $e"; exit 2 }
$r=Get-Sha256 "$R10\qa\cache_reopened.json"; if ($r -ne '6dcf2f7c5e7e64e8a710f89f53225b36175a8404904c5f07b2b38a0df1f467ab') { Write-Output "R10_CACHE_REOPENED_MUTATED $r"; exit 2 }
$b=Get-Sha256 "$R10\work\K2_006A01_greybox_g1_flail.blend"; if ($b -ne '16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8') { Write-Output "R10_BLEND_MUTATED $b"; exit 2 }
if (Test-Path "$R10\RUNNING.lock") { Write-Output 'R10_LIVE_LOCK_EXISTS'; exit 2 }
# Runner writes RUNNING.lock before PreScript; do not treat this session lock as unexpected.
New-Item -ItemType Directory -Force "$W\qa","$W\logs","$W\raw" | Out-Null
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); blender_started_by_runner=$false; mcp_started=$false; host_started_by_runner=$false; work_blend_copied_by_pre=$false; r10_exit=$e; r10_cache_reopened=$r; r10_blend=$b }
$o | ConvertTo-Json | Set-Content "$W\qa\dispatch_pre.json" -Encoding UTF8
Write-Output 'PRE_DYNAMIC_DISPATCH_OK NO_BLENDER NO_MCP NO_BLEND_COPY'
exit 0
