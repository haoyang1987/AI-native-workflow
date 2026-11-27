# Diagnostic PostScript: do not start/restart host. Record whether any Blender/MCP appeared (must not).
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_g1_flail_cache_cause_r1'
$bl=Get-Process -Name blender -ErrorAction SilentlyContinue
$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
$hostReady=Test-Path "$W\_mcp\state\host_ready.json"
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); blender_running=[bool]$bl; port_9876_busy=[bool]$busy; host_ready_present=$hostReady }
New-Item -ItemType Directory -Force "$W\qa" | Out-Null
$o | ConvertTo-Json | Set-Content "$W\qa\diag_post.json" -Encoding UTF8
if ($bl) { Write-Output 'POST_UNEXPECTED_BLENDER'; exit 2 }
if ($hostReady) { Write-Output 'POST_UNEXPECTED_HOST_READY'; exit 2 }
Write-Output 'POST_DIAGNOSTIC_OK NO_BLENDER NO_HOST'
exit 0
