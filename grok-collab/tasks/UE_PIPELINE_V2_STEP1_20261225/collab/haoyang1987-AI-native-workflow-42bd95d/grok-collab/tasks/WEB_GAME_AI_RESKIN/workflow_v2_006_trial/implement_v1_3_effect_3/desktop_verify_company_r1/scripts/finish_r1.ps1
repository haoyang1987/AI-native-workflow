# 006 v1.3 desktop verify round 8 finish: final still, stop recorder, close only r8 chrome and temp server.
# Does not delete files, does not touch r1-r7, official zip, launcher, or secondary Grok Bot / Bilibili Chrome.
# Does not write PLAY_RESULT=RAN here if a result already exists. If none exists, writes a placeholder only after stills.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-30\006_v1.3_effect_3_desktop_verify_company_r1'
. (Join-Path $base 'scripts_r1\lib_play_r1.ps1')

L '==== desktop_verify_company_r1 finish ===='
L ('time=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
L ('LogonUI_count=' + (Get-LogonUICount))
$fg = Get-FgInfo
L ('fg_pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)
L ('wow_procs=' + ((Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match 'Wow|Warcraft' }).Count))

try { Initialize-CdpForPlay } catch { L ('cdp_init_warn=' + $_.Exception.Message) }
try { Get-CdpSnapSafe 'final' | Out-Null } catch {}
try { Get-GeoSafe 'final' | Out-Null } catch {}

$avg = Save-PrimaryShot (Join-Path $cap '12_final.png')
L ('shot_12_final_avg=' + $avg)
try { Save-TopCrop (Join-Path $cap '12_final.png') (Join-Path $cap '12_final_topbar.png') 140 } catch {}
Save-AllScreens '12_final_screens'

$gameHwnd = Get-VerifyChromeHandle
if ($gameHwnd -ne [IntPtr]::Zero) {
  $win = Get-WindowLayout $gameHwnd
  L ('final_window rect=' + $win.Left + ',' + $win.Top + ',' + $win.Right + ',' + $win.Bottom + ' maximized=' + $win.IsMaximized)
}

try { Close-CdpSession } catch {}

Stop-Recorder
Start-Sleep -Milliseconds 800

$zip = Join-Path $base 'work_copy\006_v1.3_effect_3_playable.zip'
$zh = (Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash.ToLowerInvariant()
$zlen = (Get-Item -LiteralPath $zip).Length
L ('official_zip_sha256_end=' + $zh)
L ('official_zip_length_end=' + $zlen)
$zh | Set-Content -LiteralPath (Join-Path $cap 'official_zip_sha256_end.txt') -Encoding ASCII

try {
  $mine = @(Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like '*chrome_profile_company_r1*' })
  L ('verify_chrome_procs=' + $mine.Count)
  foreach ($p in $mine) {
    try { Stop-Process -Id $p.ProcessId -ErrorAction SilentlyContinue; L ('stopped_verify_chrome_pid=' + $p.ProcessId) } catch {}
  }
} catch { L ('chrome_stop_error=' + $_.Exception.Message) }
Start-Sleep -Milliseconds 400

try {
  $pidFile = Join-Path $cap 'server_pid.txt'
  if (Test-Path -LiteralPath $pidFile) {
    $sp = [int]((Get-Content -LiteralPath $pidFile -Raw -Encoding UTF8).Trim())
    L ('server_pid_file=' + $sp)
    if ($sp -gt 0) {
      $proc = Get-Process -Id $sp -ErrorAction SilentlyContinue
      if ($proc) {
        Stop-Process -Id $sp -ErrorAction SilentlyContinue
        L ('stopped_loopback_pid=' + $sp)
      } else {
        L 'loopback pid already gone'
      }
    }
  } else { L 'server_pid.txt missing; not killing other python' }
} catch { L ('server_stop_error=' + $_.Exception.Message) }

Start-Sleep -Milliseconds 400
L ('LogonUI_end=' + (Get-LogonUICount))
$fg = Get-FgInfo
L ('fg_end pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)

Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowTitle -match '哔哩哔哩|Grok Bot' } | ForEach-Object {
  L ('still_open pid=' + $_.Id + ' name=' + $_.ProcessName + ' title=' + $_.MainWindowTitle)
}

$frames = Join-Path $cap 'frames_run1'
$n = 0
if (Test-Path -LiteralPath $frames) { $n = @(Get-ChildItem -LiteralPath $frames -File -Filter 'frame_*.jpg').Count }
L ('frames_run1_count=' + $n)

if (-not (Test-Path -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt'))) {
  'RAN' | Set-Content -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt') -Encoding UTF8
  L 'PLAY_RESULT=RAN written by finish (flow finished without losing foreground; does NOT mean four points passed)'
} else {
  L ('PLAY_RESULT already present, not overwriting: ' + (Get-Content -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt') -Raw))
}

$hashFile = Join-Path $cap 'capture_sha256.txt'
Get-ChildItem -LiteralPath $cap -File | ForEach-Object {
  $h = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
  $row = '{0}  {1}  {2}' -f $h, $_.Length, $_.Name
  Add-Content -LiteralPath $hashFile -Value $row -Encoding UTF8
}
L '==== finish end ===='
