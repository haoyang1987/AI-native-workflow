$ErrorActionPreference='Continue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r2'
$R1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail'
$G1P='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
function Get-Sha256($f){ (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash.ToLower() }

Write-Output '=== HEADER ==='
Get-Content "$W\logs\HEADER_G1_FLAIL_r2.txt" -Raw -Encoding UTF8
Write-Output '=== LOCK ==='
Get-Content "$W\RUNNING.lock" -Raw -Encoding UTF8
Write-Output '=== PRE.out ==='
if (Test-Path "$W\logs\PRE.out.log") { Get-Content "$W\logs\PRE.out.log" -Raw -Encoding UTF8 } else { 'NO_PRE' }
Write-Output '=== host_ready ==='
Get-Content "$W\_mcp\state\host_ready.json" -Raw -Encoding UTF8
Write-Output '=== SHA ==='
$ca="$W\work\K2_006A01_greybox_g1_flail.blend"
$src="$G1P\work\K2_006A01_greybox_g1_phys.blend"
Write-Output ("work_blend=" + (Get-Sha256 $ca) + " size=" + (Get-Item $ca).Length)
Write-Output ("g1_phys_src=" + (Get-Sha256 $src))
Write-Output ("r1_exit=" + (Get-Sha256 "$R1\EXIT_G1_FLAIL.json"))
Write-Output ("r1_val=" + (Get-Sha256 "$R1\EXIT_G1_FLAIL.validation.json"))
Write-Output ("r1_status=" + (Get-Sha256 "$R1\STATUS.md"))
Write-Output ("g5script=" + (Get-Sha256 "$W\ref\run_live_playback.py"))
Write-Output ("brief=" + (Get-Sha256 "$W\BRIEF.md") + " mtime=" + (Get-Item "$W\BRIEF.md").LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'))
Write-Output ("task=" + (Get-Sha256 "$W\TASK.md") + " mtime=" + (Get-Item "$W\TASK.md").LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss'))

Write-Output '=== PIDS ==='
# runner 31084, lock codex 41744, host 24304
foreach($id in @(31084,41744,24304,20640,36816)){
  $p=Get-Process -Id $id -ErrorAction SilentlyContinue
  if($p){
    $cmd=''
    try { $cmd=(Get-CimInstance Win32_Process -Filter ("ProcessId="+$id)).CommandLine } catch {}
    if($cmd.Length -gt 300){ $cmd=$cmd.Substring(0,300)+'...' }
    Write-Output ("PID="+$id+" name="+$p.ProcessName+" start="+$p.StartTime.ToString('yyyy-MM-dd HH:mm:ss')+" cmd="+$cmd)
  } else { Write-Output ("PID="+$id+" GONE") }
}

Write-Output '=== codex.exe children of 41744 ==='
Get-CimInstance Win32_Process | Where-Object { $_.ParentProcessId -eq 41744 -or $_.ParentProcessId -eq 31084 -or ($_.Name -match 'codex|blender|ffplay') } | ForEach-Object {
  $cmd=$_.CommandLine; if($cmd -and $cmd.Length -gt 350){ $cmd=$cmd.Substring(0,350)+'...' }
  Write-Output ("PID="+$_.ProcessId+" parent="+$_.ParentProcessId+" name="+$_.Name+" cmd="+$cmd)
}

Write-Output '=== blender cmdline ==='
Get-CimInstance Win32_Process -Filter "Name='blender.exe'" | ForEach-Object {
  Write-Output ("blender PID="+$_.ProcessId+" parent="+$_.ParentProcessId+" cmd="+$_.CommandLine)
}

Write-Output '=== leftover 20640 36816 still ==='
foreach($id in @(20640,36816)){
  $p=Get-Process -Id $id -ErrorAction SilentlyContinue
  Write-Output ("leftover "+$id+" alive="+[bool]$p)
}

Write-Output '=== port 9876 owners ==='
Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue | ForEach-Object {
  Write-Output ("9876 state="+$_.State+" addr="+$_.LocalAddress+" pid="+$_.OwningProcess)
}

Write-Output '=== r1 tree not written (mtime EXIT) ==='
$e=Get-Item "$R1\EXIT_G1_FLAIL.json"
Write-Output ("r1 EXIT mtime="+$e.LastWriteTime.ToString('yyyy-MM-dd HH:mm:ss')+" size="+$e.Length)
Write-Output 'DONE'
