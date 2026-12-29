# Dispatch PostScript: do not start/restart host or MCP. Record end state. Blender may exist only if Codex started it after A passed (B). MCP/9876 is always forbidden.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_cache_dynamic_r1_20261117_1726'
$bl=Get-Process -Name blender -ErrorAction SilentlyContinue
$busy=Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
$hostReady=Test-Path "$W\_mcp\state\host_ready.json"
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); blender_running=[bool]$bl; port_9876_busy=[bool]$busy; host_ready_present=$hostReady }
New-Item -ItemType Directory -Force "$W\qa" | Out-Null
$o | ConvertTo-Json | Set-Content "$W\qa\dispatch_post.json" -Encoding UTF8
if ($hostReady) { Write-Output 'POST_UNEXPECTED_HOST_READY'; exit 2 }
if ($busy) { Write-Output 'POST_UNEXPECTED_PORT_9876'; exit 2 }
Write-Output 'POST_DYNAMIC_DISPATCH_OK NO_MCP'
exit 0
