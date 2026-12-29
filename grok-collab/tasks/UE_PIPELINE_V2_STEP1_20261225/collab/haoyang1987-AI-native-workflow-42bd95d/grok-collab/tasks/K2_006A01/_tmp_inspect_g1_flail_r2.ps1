$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$out = @()
function L($s){ $script:out += $s; Write-Output $s }

L "==== TIME ===="
L ((Get-Date).ToString('yyyy-MM-dd HH:mm:ss zzz'))
L ("COMPUTERNAME=" + $env:COMPUTERNAME)
L ("USER=" + $env:USERNAME)

L "==== BOX-SIDE EXPECTED LOCK PATHS ON PC ===="
$paths = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_stitch_phys\RUNNING.lock',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
)
foreach($p in $paths){
  if(Test-Path -LiteralPath $p){
    $i = Get-Item -LiteralPath $p
    L ("EXISTS " + $p + " | isdir=" + $i.PSIsContainer + " size=" + $i.Length + " mtime=" + $i.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'))
    if(-not $i.PSIsContainer -and $i.Name -eq 'RUNNING.lock'){
      L '--- lock content ---'
      L ((Get-Content -LiteralPath $p -Raw -Encoding UTF8))
    }
  } else {
    L ("MISSING " + $p)
  }
}

L "==== SEARCH RUNNING.lock under k2_replica ===="
$locks = Get-ChildItem -Path 'C:\Users\Administrator\k2_replica' -Filter 'RUNNING.lock' -Recurse -ErrorAction SilentlyContinue
if($locks){
  foreach($lck in $locks){
    L ("LOCK " + $lck.FullName + " mtime=" + $lck.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss') + " size=" + $lck.Length)
    L ((Get-Content -LiteralPath $lck.FullName -Raw -Encoding UTF8))
  }
} else {
  L "NO RUNNING.lock under k2_replica"
}

L "==== PORT 9876 ===="
try {
  $tcp = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
  if($tcp){
    foreach($t in $tcp){
      L ("9876 state=" + $t.State + " pid=" + $t.OwningProcess + " local=" + $t.LocalAddress)
      try { $pr = Get-Process -Id $t.OwningProcess -ErrorAction Stop; L ("  proc=" + $pr.ProcessName + " start=" + $pr.StartTime) } catch { L "  proc gone" }
    }
  } else { L "9876 free (no connection objects)" }
} catch { L ("Get-NetTCPConnection err: " + $_) }
$netstat = netstat -ano | Select-String ':9876'
if($netstat){ $netstat | ForEach-Object { L ("NETSTAT " + $_.Line) } } else { L "netstat: no 9876" }

L "==== PROCESSES of interest ===="
$names = 'blender','codex','ffplay','python','powershell','cmd','ChatGPT','Echo'
Get-Process | Where-Object { $names -contains $_.ProcessName -or $_.ProcessName -like '*codex*' -or $_.ProcessName -like '*ChatGPT*' -or $_.ProcessName -like '*Echo*' -or $_.ProcessName -like '*blender*' -or $_.ProcessName -like '*ffplay*' } | ForEach-Object {
  $cmd = ''
  try { $cmd = (Get-CimInstance Win32_Process -Filter ("ProcessId=" + $_.Id)).CommandLine } catch {}
  L ("PID=" + $_.Id + " name=" + $_.ProcessName + " start=" + $_.StartTime + " cmd=" + $cmd)
}

L "==== G1_PHYS blend SHA ===="
$src = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\work\K2_006A01_greybox_g1_phys.blend'
if(Test-Path -LiteralPath $src){
  $h = Get-FileHash -LiteralPath $src -Algorithm SHA256
  $fi = Get-Item -LiteralPath $src
  L ("SRC exists size=" + $fi.Length + " mtime=" + $fi.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss') + " sha=" + $h.Hash.ToLower())
} else { L "SRC MISSING" }

L "==== r1 tree status (do not write) ===="
$r1 = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail'
if(Test-Path $r1){
  Get-ChildItem -LiteralPath $r1 -Force | ForEach-Object { L ("r1 " + $_.Name + " isdir=" + $_.PSIsContainer + " size=" + $_.Length + " mtime=" + $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss')) }
  $exit = Join-Path $r1 'EXIT_G1_FLAIL.json'
  if(Test-Path $exit){
    $eh = Get-FileHash -LiteralPath $exit -Algorithm SHA256
    L ("r1 EXIT sha=" + $eh.Hash.ToLower())
  }
}

L "==== leftover stage dirs ===="
Get-ChildItem 'C:\Users\Administrator\k2_replica' -Directory | ForEach-Object { L ("dir " + $_.Name + " mtime=" + $_.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss')) }
$stageCandidates = Get-ChildItem 'C:\Users\Administrator' -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -like '*stage*' -or $_.Name -like '*g1_flail*' }
# also search common stage locations
$more = @(
  'C:\Users\Administrator\k2_replica\_g1_flail_stage',
  'C:\Users\Administrator\k2_replica\_g1_flail_r2_stage',
  'C:\Users\Administrator\_g1_flail_stage'
)
Get-ChildItem 'C:\Users\Administrator\k2_replica' -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -like '*stage*' -or $_.Name -like '*g1_flail*' } | ForEach-Object { L ("stageish " + $_.FullName) }

L "==== CODEEX path ===="
$cands = @(
  'C:\Users\Administrator\AppData\Local\Programs\Codex\codex.exe',
  'C:\Program Files\Codex\codex.exe',
  'C:\Users\Administrator\AppData\Roaming\npm\codex.exe'
)
Get-Command codex -ErrorAction SilentlyContinue | ForEach-Object { L ("Get-Command " + $_.Source) }
Get-ChildItem 'C:\Users\Administrator\AppData\Local' -Recurse -Filter 'codex.exe' -ErrorAction SilentlyContinue | Select-Object -First 10 | ForEach-Object { L ("found " + $_.FullName + " mtime=" + $_.LastWriteTime) }

L "==== DONE ===="
$dest = 'C:\Users\Administrator\k2_replica\_tmp_inspect_g1_flail_r2.out.txt'
$script:out -join "`r`n" | Out-File -FilePath $dest -Encoding utf8
L ("wrote " + $dest)
