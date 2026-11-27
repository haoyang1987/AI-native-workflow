$ErrorActionPreference = 'Continue'
function Get-Sha256([string]$Path) {
  if (-not (Test-Path -LiteralPath $Path)) { return 'MISSING' }
  return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}
function Say([string]$s) { Write-Output $s }

Say ("PREFLIGHT_START " + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))

$expA = '9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM = '17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$Mo = 'C:\Users\Administrator\k2_scn01\v3e_r9_build'
Say ("MOTHER_ASSEMBLED " + (Get-Sha256 "$Mo\K2_SCN01_assembled_v3e_r9.blend"))
Say ("MOTHER_MODULES " + (Get-Sha256 "$Mo\K2_SCN01_modules_v3e_r9.blend"))
Say ("MOTHER_EXPECT_A $expA")
Say ("MOTHER_EXPECT_M $expM")

$srcs = [ordered]@{
  'G1_MP4' = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\out\K2_006A01_g1_L7.mp4'
  'G1_MP4_ALT' = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\K2_006A01_g1_L7.mp4'
  'G2_MP4' = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\out\K2_006A01_g2_L10.mp4'
  'G3_MP4' = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\out\K2_006A01_g3_L11.mp4'
  'G1_BLEND' = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\work\K2_006A01_greybox_g1.blend'
  'G1_BLEND_ALT' = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\K2_006A01_greybox_g1.blend'
  'G2_BLEND' = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\work\K2_006A01_greybox_g2.blend'
  'G3_BLEND' = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\work\K2_006A01_greybox_g3.blend'
  'L2_BLEND' = 'C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\work\K2_007A01_layout_l2_copy.blend'
  'REF006' = 'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\ref\1614_3588154883786494088.mp4'
  'REF007' = 'C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\ref\1614_20260917-150825.mp4'
}
foreach ($k in $srcs.Keys) {
  $p = $srcs[$k]
  $ex = Test-Path -LiteralPath $p
  $sz = if ($ex) { (Get-Item -LiteralPath $p).Length } else { 0 }
  Say ("SRC $k exists=$ex size=$sz sha=$(Get-Sha256 $p) path=$p")
}

$lockRoots = @(
  'C:\Users\Administrator\k2_replica\K2_006A01_stitch',
  'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2',
  'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3',
  'C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
)
foreach ($r in $lockRoots) {
  $lp = Join-Path $r 'RUNNING.lock'
  if (Test-Path -LiteralPath $lp) {
    Say ("LOCK_PRESENT $lp")
    Say ("LOCK_BODY " + ((Get-Content -LiteralPath $lp -Raw -ErrorAction SilentlyContinue) -replace "`r`n",' | '))
  } else {
    Say ("LOCK_ABSENT $lp")
  }
}

Say 'PROCESS_BLENDER'
$bl = Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match '^(blender|Blender)' }
if ($bl) { $bl | ForEach-Object { Say ("BLENDER pid=$($_.Id) name=$($_.ProcessName) start=$($_.StartTime)") } } else { Say 'BLENDER none' }

Say 'PROCESS_CODEX'
Get-CimInstance Win32_Process -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -match 'codex|blender' -or ($_.CommandLine -and $_.CommandLine -match 'codex|blender|9876') } |
  ForEach-Object {
    Say ("PROC pid=$($_.ProcessId) parent=$($_.ParentProcessId) name=$($_.Name) start=$($_.CreationDate) cmd=$($_.CommandLine)")
  }

Say 'PORT_9876'
$conns = Get-NetTCPConnection -LocalPort 9876 -ErrorAction SilentlyContinue
if ($conns) { $conns | ForEach-Object { Say ("PORT state=$($_.State) addr=$($_.LocalAddress) pid=$($_.OwningProcess)") } } else { Say 'PORT_FREE' }

$ffmpegCands = @(
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe',
  'C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe'
)
foreach ($c in $ffmpegCands) { Say ("TOOL exists=$(Test-Path $c) path=$c") }
$py = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
Say ("PYTHON exists=$(Test-Path $py) path=$py")
$blpath = 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
Say ("BLENDER_EXE exists=$(Test-Path $blpath) path=$blpath")

$codexRoot = Get-ChildItem 'C:\Program Files\WindowsApps' -Directory -ErrorAction SilentlyContinue |
  Where-Object { $_.Name -like 'OpenAI.Codex_*' } |
  Sort-Object LastWriteTime -Descending |
  Select-Object -First 1
if ($codexRoot) {
  $cx = Join-Path $codexRoot.FullName 'app\resources\codex.exe'
  Say ("CODEX_DIR $($codexRoot.FullName)")
  Say ("CODEX_EXE exists=$(Test-Path $cx) path=$cx")
} else {
  Say 'CODEX_DIR MISSING'
}

Say ("PREFLIGHT_END " + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz'))
