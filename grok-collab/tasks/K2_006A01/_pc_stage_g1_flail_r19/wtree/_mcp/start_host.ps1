# Start background Blender MCP host on the G1_FLAIL_r19 work copy only. Loopback 127.0.0.1:9876. New host; do not reuse r18/r17/r16/r15/r14/r13/r12/r6/r5/r4/r3/r2 session/host or r1. Host must be official portable 5.2.4; do not fall back to 5.2.1.
param([string]$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r19',[int]$Port=9876,[int]$MaxMin=300)
$ErrorActionPreference='Stop'
$blender='C:\Users\Administrator\blender\blender-5.2.4-windows-x64\blender.exe'
$blend=Join-Path $W 'work\K2_006A01_greybox_g1_flail.blend'
$addon='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv\Lib\site-packages\blender_mcp\bundled\addon.py'
$state=Join-Path $W '_mcp\state'
$log=Join-Path $W ("logs\mcp_host_{0}.log" -f (Get-Date -Format 'yyyyMMdd_HHmmss'))
New-Item -ItemType Directory -Force $state | Out-Null
if (Test-Path "$state\host_ready.json") {
  $r = Get-Content "$state\host_ready.json" -Raw | ConvertFrom-Json
  if (Get-Process -Id $r.pid -ErrorAction SilentlyContinue) { if (-not (Test-Path "$state\host_exit.json") -or ((Get-Item "$state\host_exit.json").LastWriteTime -lt (Get-Item "$state\host_ready.json").LastWriteTime)) { Write-Output "HOST_ALREADY_RUNNING pid=$($r.pid)"; exit 0 } }
}
$busy = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
if ($busy) { Write-Output "PORT_BUSY $Port owner=$($busy.OwningProcess -join ',')"; exit 3 }
Remove-Item "$state\host_ready.json","$state\host_exit.json","$state\STOP" -ErrorAction SilentlyContinue
foreach($f in @($blender,$blend,$addon)){ if(-not(Test-Path $f)){ Write-Output "MISSING $f"; exit 2 } }
if ($blender -like '*\Blender Foundation\Blender 5.2\blender.exe') { Write-Output 'REFUSING_521_PATH'; exit 2 }
$verOut = & $blender --version 2>&1 | Out-String
Write-Output ("BLENDER_VERSION " + ($verOut -split "`n")[0])
if ($verOut -notmatch 'Blender 5\.2\.4') { Write-Output "BLENDER_VERSION_FAIL expected 5.2.4"; exit 2 }
$args2 = @('--background','--factory-startup',"`"$blend`"",'--python',"`"$W\_mcp\mcp_bg_host.py`"",'--','--addon',"`"$addon`"",'--host','127.0.0.1','--port',"$Port",'--state',"`"$state`"",'--max-min',"$MaxMin")
$p = Start-Process -FilePath $blender -ArgumentList $args2 -RedirectStandardOutput $log -RedirectStandardError "$log.err" -WindowStyle Hidden -PassThru
for($i=0;$i -lt 90;$i++){ if(Test-Path "$state\host_ready.json"){break}; if($p.HasExited){break}; Start-Sleep -Milliseconds 500 }
if (-not (Test-Path "$state\host_ready.json")) { Write-Output "HOST_START_FAIL exited=$($p.HasExited) log=$log"; exit 4 }
$ready = Get-Content "$state\host_ready.json" -Raw | ConvertFrom-Json
if ($ready.blender -and ([string]$ready.blender -notmatch '5\.2\.4')) { Write-Output "HOST_BPY_VERSION_FAIL $($ready.blender)"; New-Item "$state\STOP" -ItemType File -Force | Out-Null; exit 4 }
$l = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue | Select-Object LocalAddress,LocalPort,OwningProcess
$l | ConvertTo-Json | Set-Content (Join-Path $W 'qa\mcp_listen_check.json') -Encoding UTF8
$bad = $l | Where-Object { $_.LocalAddress -ne '127.0.0.1' }
if ($bad) { Write-Output "NON_LOOPBACK_LISTEN -> stopping"; New-Item "$state\STOP" -ItemType File | Out-Null; exit 5 }
Write-Output "HOST_STARTED pid=$($p.Id) port=$Port blender=$blender log=$log"
exit 0
