# Company r1 four-point probe sequence. Does not modify official zip. Does not close Chrome.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-30\006_v1.3_effect_3_desktop_verify_company_r1'
$cap = Join-Path $base 'capture_r1'
$log = Join-Path $cap 'sequence.log'
function L([string]$msg) {
  $line = '[{0}] {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff'), $msg
  Add-Content -LiteralPath $log -Value $line -Encoding UTF8
  Write-Host $line
}
New-Item -ItemType Directory -Force -Path $cap | Out-Null
'9222' | Set-Content -LiteralPath (Join-Path $cap 'debug_port.txt') -Encoding ASCII
@{ port = 18066; debug_port = 9222 } | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $cap 'start_status.json') -Encoding UTF8

# start recorder if not already running
$recLog = Join-Path $cap 'record_frames.log'
$needRec = $true
if (Test-Path -LiteralPath $recLog) {
  $tail = Get-Content -LiteralPath $recLog -Tail 3 -ErrorAction SilentlyContinue
  if ($tail -and ($tail -join ' ') -match 'recorder_connected') { $needRec = $true }
}
if (-not (Test-Path -LiteralPath (Join-Path $cap 'frames_run1'))) { New-Item -ItemType Directory -Force -Path (Join-Path $cap 'frames_run1') | Out-Null }
$existing = @(Get-ChildItem -LiteralPath (Join-Path $cap 'frames_run1') -Filter 'frame_*.jpg' -ErrorAction SilentlyContinue)
L ('existing_frames=' + $existing.Count)
if ($existing.Count -lt 3) {
  $rec = Start-Process -FilePath 'powershell.exe' -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-File',(Join-Path $base 'scripts_r1\record_frames_r1.ps1')) -WindowStyle Hidden -PassThru
  $rec.Id | Set-Content -LiteralPath (Join-Path $cap 'recorder_pid.txt') -Encoding ASCII
  L ('recorder_pid=' + $rec.Id)
  Start-Sleep -Seconds 2
} else {
  L 'recorder already producing frames; not starting a second one'
}

$steps = @(
  @{ action='walk'; label='walk1_north_to_paifang'; fx0=0.285; fy0=0.70; fx1=0.285; fy1=0.46; holdMs=1000; beforeShot='03_walk1_before.png'; midShot='03_walk1_mid.png'; afterShot='03a_walk1_after.png' },
  @{ action='swing'; label='swing_paifang_bars'; fx0=0.70; fy0=0.66; fx1=0.90; fy1=0.42; holdMs=1800; beforeShot='04_swing_paifang_before.png'; midShot='04_swing_paifang_mid.png'; afterShot='04a_paifang_bars_after.png' },
  @{ action='walk'; label='walk3_north_through_gate'; fx0=0.285; fy0=0.70; fx1=0.285; fy1=0.46; holdMs=1000; beforeShot='05_walk3_before.png'; midShot='05_walk3_mid.png'; afterShot='05a_walk3_after.png' },
  @{ action='walk'; label='walk4_north_toward_inner_wall'; fx0=0.285; fy0=0.70; fx1=0.285; fy1=0.46; holdMs=800; beforeShot='05b_walk4_before.png'; midShot='05b_walk4_mid.png'; afterShot='05b_walk4_after.png' },
  @{ action='walk'; label='walk_south_for_spin_space'; fx0=0.285; fy0=0.70; fx1=0.285; fy1=0.86; holdMs=600; beforeShot='06_backup_before.png'; midShot='06_backup_mid.png'; afterShot='06_backup_after.png' },
  @{ action='walk'; label='walk5_north_back_into_court'; fx0=0.285; fy0=0.70; fx1=0.285; fy1=0.46; holdMs=750; beforeShot='06b_reenter_before.png'; midShot='06b_reenter_mid.png'; afterShot='06b_reenter_after.png' },
  @{ action='spin'; label='spin_full_chain_circle'; fx0=0.32; fy0=0.70; holdMs=3600; turns=2; beforeShot='07_spin_before.png'; midShot='07_spin_mid.png'; afterShot='07_spin_after.png' },
  @{ action='walk'; label='walk_east_off_bench'; fx0=0.285; fy0=0.70; fx1=0.465; fy1=0.70; holdMs=500; beforeShot='07b_east_before.png'; midShot='07b_east_mid.png'; afterShot='07b_east_after.png' },
  @{ action='walk'; label='walk_west_recenter'; fx0=0.285; fy0=0.70; fx1=0.105; fy1=0.70; holdMs=350; beforeShot='07c_west_before.png'; midShot='07c_west_mid.png'; afterShot='07c_west_after.png' },
  @{ action='walk'; label='nudge_east_recenter'; fx0=0.285; fy0=0.70; fx1=0.34; fy1=0.70; holdMs=300; beforeShot='07d_nudge_before.png'; midShot='07d_nudge_mid.png'; afterShot='07d_nudge_after.png' },
  @{ action='swing'; label='smash1_left_flick_inner_wall'; fx0=0.70; fy0=0.66; fx1=0.90; fy1=0.42; holdMs=1800; beforeShot='09_smash1_before.png'; midShot='09_smash1_inner_wall_mid.png'; afterShot='09_smash1_after.png' },
  @{ action='swing'; label='smash2_northward_flick'; fx0=0.75; fy0=0.70; fx1=0.82; fy1=0.32; holdMs=2000; beforeShot='09b_smash2_before.png'; midShot='09b_smash2_mid.png'; afterShot='09b_smash2_after.png' },
  @{ action='walk'; label='walk_north_test_breach'; fx0=0.285; fy0=0.70; fx1=0.285; fy1=0.46; holdMs=1000; beforeShot='10_breach_before.png'; midShot='10_breach_mid.png'; afterShot='10_breach_walk_after.png' },
  @{ action='walk'; label='nudge_east_in_room'; fx0=0.285; fy0=0.70; fx1=0.465; fy1=0.70; holdMs=350; beforeShot='11_room_nudge_before.png'; midShot='11_room_nudge_mid.png'; afterShot='11_room_nudge_after.png' },
  @{ action='swing_spin'; label='chain_arc_swing_circle'; fx0=0.75; fy0=0.58; holdMs=3600; turns=2; beforeShot='12_chain_arc_before.png'; midShot='12_chain_arc_mid.png'; afterShot='12_chain_arc_after.png' }
)

$probe = Join-Path $base 'scripts_r1\probe_r1.ps1'
$okCount = 0
foreach ($step in $steps) {
  L ('==== RUN ' + $step.label + ' action=' + $step.action + ' ====')
  if (Get-CimInstance Win32_Process -Filter "Name='LogonUI.exe'" -ErrorAction SilentlyContinue) {
    L 'STOP: LogonUI mid-sequence'
    'ABORTED:LOCK' | Set-Content -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt') -Encoding UTF8
    break
  }
  $step | ConvertTo-Json -Compress | Set-Content -LiteralPath (Join-Path $cap 'probe_request.json') -Encoding UTF8
  & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $probe
  $code = $LASTEXITCODE
  L ('probe_exit=' + $code + ' label=' + $step.label)
  $src = Join-Path $cap 'probe_result.json'
  if (Test-Path -LiteralPath $src) {
    Copy-Item -LiteralPath $src -Destination (Join-Path $cap ('probe_result_' + $step.label + '.json')) -Force
  }
  if ($code -ne 0) {
    L ('SEQUENCE_ABORT label=' + $step.label + ' code=' + $code)
    if (-not (Test-Path -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt'))) {
      'ABORTED:probe_exit' | Set-Content -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt') -Encoding UTF8
    }
    break
  }
  $okCount++
}
L ('SEQUENCE_DONE ok=' + $okCount + ' of ' + $steps.Count)
if ($okCount -eq $steps.Count) {
  'SEQUENCE_OK' | Set-Content -LiteralPath (Join-Path $cap 'SEQUENCE_RESULT.txt') -Encoding UTF8
} else {
  ('SEQUENCE_PARTIAL:' + $okCount) | Set-Content -LiteralPath (Join-Path $cap 'SEQUENCE_RESULT.txt') -Encoding UTF8
}
