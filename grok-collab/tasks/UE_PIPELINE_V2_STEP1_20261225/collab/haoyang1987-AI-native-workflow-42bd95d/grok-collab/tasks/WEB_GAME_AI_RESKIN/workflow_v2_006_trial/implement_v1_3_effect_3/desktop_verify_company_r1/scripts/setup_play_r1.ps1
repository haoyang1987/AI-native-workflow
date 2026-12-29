# 006 v1.3 desktop verify round 8 SETUP PLAY.
# Does the initial real-mouse canvas click, secondary-screen title-bar switch, click-back,
# maximize confirm, hook/geometry snapshots, and starts the GDI recorder.
# Stops after 03_before_pointer.png. Does not walk, swing, or smash.
# Does not modify official zip, launcher, freeze, CONFIG, or r1-r7 evidence.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-30\006_v1.3_effect_3_desktop_verify_company_r1'
. (Join-Path $base 'scripts_r1\lib_play_r1.ps1')

# -------------------- main --------------------
L '==== desktop_verify_company_r1 play phase ===='
L ('time=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
$logon = Get-LogonUICount
$fg = Get-FgInfo
L ('LogonUI_count=' + $logon)
L ('fg_pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)
FL ('play_start name=' + $fg.Name + ' pid=' + $fg.Pid + ' title=' + $fg.Title)

if ($logon -gt 0) {
  L 'STOP: lock screen at play start; not sending keys or pointer'
  $avg = Save-PrimaryShot (Join-Path $cap '02_locked_before_play.png')
  L ('shot_avg=' + $avg)
  Write-Fail 'LOCKED'
  exit 20
}

if (-not (Test-GameForeground)) {
  L 'STOP: verify Chrome is not the foreground window on the primary display; not sending input, not stealing focus'
  $avg = Save-PrimaryShot (Join-Path $cap '02_not_foreground_before_play.png')
  L ('shot_avg=' + $avg)
  Save-AllScreens '02_not_fg_screens'
  Write-Fail 'NOT_FOREGROUND'
  exit 21
}

$gameHwnd = Get-VerifyChromeHandle
if ($gameHwnd -eq [IntPtr]::Zero) {
  L 'STOP: verify Chrome handle missing at play start'
  Write-Fail 'NO_GAME_HWND'
  exit 21
}

if (-not (Restore-MaximizeIfNeeded $gameHwnd 'play_start')) {
  L 'STOP: could not get maximized 9:16 layout at play start; not probing a restored window'
  Write-Fail 'NOT_MAXIMIZED_AT_START'
  exit 23
}

Initialize-CdpForPlay
Get-CdpSnapSafe 'play_start_before_click' | Out-Null
$geo0 = Get-GeoSafe 'play_start_before_click'
[void](Set-ActiveCssRect $geo0 'play_start_before_click')

$preClick = Join-Path $cap '01b_before_click.png'
$avgPre = Save-PrimaryShot $preClick
L ('shot_before_click_avg=' + $avgPre)
$win0 = Get-WindowLayout $gameHwnd
$script:layout = Get-LayoutFromShot $preClick $win0
L ('layout_before_click window=' + $win0.Left + ',' + $win0.Top + ',' + $win0.Right + ',' + $win0.Bottom + ' maximized=' + $win0.IsMaximized)

# Courtyard empty ground: historically (1919,1000) on canvas ~1369-2470 / 130-1440, i.e. fx=0.50 fy=0.664. Avoid top HUD.
$ptClick0 = Get-PointFromCanvas $script:layout.Canvas 0.50 0.664
$safeClick = Find-SafePoint $ptClick0.X $ptClick0.Y $win0 $script:layout.Canvas 'click'
if ($safeClick.Ok -ne $true) {
  L 'STOP: computed click point is not on the actual canvas / not a non-black sample; not sending input'
  Write-Fail 'CLICK_POINT_NOT_ON_CANVAS'
  exit 22
}
$clickX = [int]$safeClick.X
$clickY = [int]$safeClick.Y
L ('click_target_physical=' + $clickX + ',' + $clickY + ' (recomputed courtyard empty ground; not a reused r4 point unless layout matches)')

[NativePlayR8]::SetCursorPos($clickX, $clickY) | Out-Null
Start-Sleep -Milliseconds 40
[NativePlayR8]::mouse_event(0x0002, 0, 0, 0, [UIntPtr]::Zero)
Start-Sleep -Milliseconds 40
[NativePlayR8]::mouse_event(0x0004, 0, 0, 0, [UIntPtr]::Zero)
L ('clicked_canvas=' + $clickX + ',' + $clickY)
Start-Sleep -Milliseconds 250

if ((Get-LogonUICount) -gt 0) {
  L 'STOP: lock screen after canvas click; not sending more input'
  Write-Fail 'LOCKED'
  exit 20
}
if (-not (Test-GameForeground)) {
  L 'STOP: lost foreground after canvas click; not sending more input, not stealing focus back'
  $avg = Save-PrimaryShot (Join-Path $cap '02_lost_fg_after_click.png')
  L ('shot_avg=' + $avg)
  Write-Fail 'LOST_FG_AFTER_CLICK'
  exit 21
}

$afterClick = Join-Path $cap '02a_after_click.png'
$avgClick = Save-PrimaryShot $afterClick
L ('shot_after_click_avg=' + $avgClick)
Save-TopCrop $afterClick (Join-Path $cap '02a_after_click_topbar.png') 140
Save-ClickCrop $afterClick (Join-Path $cap '02a_after_click_crop.png') $clickX $clickY 200

$pix = Get-ShotPixel $afterClick $clickX $clickY
if ($null -eq $pix) {
  L 'STOP: click sample is outside the primary screenshot'
  Write-Fail 'CLICK_SAMPLE_OUT_OF_SHOT'
  exit 22
}
$distBlack = Get-ColorDist $pix 23 26 27
$onCanvasX = Test-PointInRect $clickX $clickY $script:layout.Canvas 4
$onCanvasColor = ($distBlack -ge 30)
$onCanvas = ($onCanvasX -and $onCanvasColor)
L ('click_pixel=' + $clickX + ',' + $clickY + ' RGB=' + $pix.R + ',' + $pix.G + ',' + $pix.B)
L ('click_on_canvas_geom=' + $onCanvasX + ' color_not_black_margin=' + $onCanvasColor + ' dist_from_margin=' + $distBlack + ' on_canvas=' + $onCanvas)

$fg = Get-FgInfo
L ('fg_after_click pid=' + $fg.Pid + ' name=' + $fg.Name + ' title=' + $fg.Title + ' rect=' + $fg.Left + ',' + $fg.Top + ',' + $fg.Right + ',' + $fg.Bottom)
$titleOk = ([string]$fg.Title -match '裂巷救援|127\.0\.0\.1|18066|18067|18068|18069|18070')
L ('address_or_title_still_loopback_or_game=' + $titleOk + ' title=' + $fg.Title)
$winAfterClick = Get-WindowLayout $gameHwnd
L ('window_after_click rect=' + $winAfterClick.Left + ',' + $winAfterClick.Top + ',' + $winAfterClick.Right + ',' + $winAfterClick.Bottom + ' maximized=' + $winAfterClick.IsMaximized)
$snapAfterClick = Get-CdpSnapSafe 'after_click'
$geoClick = Get-GeoSafe 'after_click'
[void](Set-ActiveCssRect $geoClick 'after_click')
Test-PointerDownInGame $snapAfterClick $script:cssRect 'after_real_mouse_click' | Out-Null

if (-not $onCanvas) {
  L 'STOP: click did not land on the 9:16 canvas; not sending more input'
  Write-Fail 'CLICK_NOT_ON_CANVAS'
  exit 22
}

$rec = Join-Path $base 'scripts_r1\record_frames_r10.ps1'
$recOut = Join-Path $cap 'record_frames-stdout.txt'
$recErr = Join-Path $cap 'record_frames-stderr.txt'
$frameDir = Join-Path $cap 'frames_run1'
New-Item -ItemType Directory -Force -Path $frameDir | Out-Null
$recProc = Start-Process -FilePath 'powershell.exe' -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-File', $rec) -PassThru -WindowStyle Hidden -RedirectStandardOutput $recOut -RedirectStandardError $recErr
L ('gdi_recorder_pid=' + $recProc.Id)
Start-Sleep -Milliseconds 800

$aborted = $false
$probeMotion = $false
$walkMotion = $false
$swingMotion = $false
$focusSwitchDone = $false
$switchbackMaximized = $false
$validPointerLanded = $false
$snapAfterClick = $null
$snapDuringSwitch = $null
$snapAfterSwitchImmediate = $null
$snapAfterSwitchMax = $null
$snapAfterProbe = $null
$script:switchMethod = 'none'
$script:switchAwayOk = $false
$script:pageFocusCondition = $false
$script:switchAwayTs = 0
# do not reset cdpOk here; Initialize-CdpForPlay already ran
try {
  $script:switchMethod = 'none'
  $script:switchAwayOk = $false
  $script:pageFocusCondition = $false
  $script:switchAwayTs = 0
  $side = Get-SideWindowCandidate
  $gameHwnd = Get-VerifyChromeHandle
  if ($null -eq $side -or $side.Handle -eq [IntPtr]::Zero) {
    L 'STOP: no already-open secondary window found for title-bar click switch; not creating one, not typing'
    $script:abortReason = 'NO_SIDE_WINDOW'
    $aborted = $true
    Save-PrimaryShot (Join-Path $cap '02b_no_side_window.png') | Out-Null
  } elseif ($gameHwnd -eq [IntPtr]::Zero) {
    L 'STOP: verify Chrome handle missing before focus switch'
    $script:abortReason = 'NO_GAME_HWND'
    $aborted = $true
  } else {
    $fgBeforeSwitch = Get-FgInfo
    L ('focus_switch_target name=' + $side.Name + ' pid=' + $side.Pid + ' title=' + $side.Title + ' rect=' + $side.Left + ',' + $side.Top + ',' + $side.Right + ',' + $side.Bottom)
    L ('fg_before_switch pid=' + $fgBeforeSwitch.Pid + ' name=' + $fgBeforeSwitch.Name + ' title=' + $fgBeforeSwitch.Title + ' rect=' + $fgBeforeSwitch.Left + ',' + $fgBeforeSwitch.Top + ',' + $fgBeforeSwitch.Right + ',' + $fgBeforeSwitch.Bottom)
    $tb = Get-TitleBarClickPoint $side
    L ('titlebar_click_point=' + $tb.X + ',' + $tb.Y + ' (real mouse; not SetForegroundWindow)')
    $script:switchAwayTs = [int64]([DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds())
    Click-ScreenPoint ([int]$tb.X) ([int]$tb.Y) 'switch_away_titlebar'
    Start-Sleep -Milliseconds 450
    $fgOnSide = Get-FgInfo
    L ('fg_after_titlebar_click pid=' + $fgOnSide.Pid + ' name=' + $fgOnSide.Name + ' title=' + $fgOnSide.Title + ' rect=' + $fgOnSide.Left + ',' + $fgOnSide.Top + ',' + $fgOnSide.Right + ',' + $fgOnSide.Bottom)
    $awayOk = $false
    if (($fgOnSide.Handle -eq $side.Handle) -or ($fgOnSide.Pid -eq $side.Pid) -or (([string]$fgOnSide.Title) -eq ([string]$side.Title) -and $side.Title)) {
      $awayOk = $true
      $script:switchMethod = 'title_bar_click'
    }
    if (-not $awayOk) {
      L 'title-bar click did not take system foreground; trying Alt+Tab once (still no ShowWindow, no typing)'
      Send-AltTab
      Start-Sleep -Milliseconds 450
      $fgOnSide = Get-FgInfo
      L ('fg_after_alttab pid=' + $fgOnSide.Pid + ' name=' + $fgOnSide.Name + ' title=' + $fgOnSide.Title + ' rect=' + $fgOnSide.Left + ',' + $fgOnSide.Top + ',' + $fgOnSide.Right + ',' + $fgOnSide.Bottom)
      $stillGame = $false
      if (Test-IsVerifyChromePid ([uint32]$fgOnSide.Pid)) { $stillGame = $true }
      if (-not $stillGame -and $fgOnSide.Handle -ne $gameHwnd) {
        $awayOk = $true
        $script:switchMethod = 'alt_tab'
      } else {
        L 'Alt+Tab still left the game in foreground (or failed); not stealing focus with SetForegroundWindow'
      }
    }
    $script:switchAwayOk = $awayOk
    L ('switch_away_ok=' + $awayOk + ' switch_method=' + $script:switchMethod)
    Save-PrimaryShot (Join-Path $cap '02b_during_focus_switch.png') | Out-Null
    Save-AllScreens '02b_during_switch_screens'
    $snapDuringSwitch = Get-CdpSnapSafe 'during_switch'
    if ((Get-LogonUICount) -gt 0) {
      L 'STOP: lock screen during focus switch; not unlocking, not sending more input'
      $script:abortReason = 'LOCK'
      $aborted = $true
    } elseif (-not $awayOk) {
      L 'STOP: could not move focus off the game window by title-bar click or Alt+Tab; not stealing focus with SetForegroundWindow; not probing as if a blur/focus cycle happened'
      $script:abortReason = 'SWITCH_AWAY_FAILED'
      $aborted = $true
    } else {
      $winMid = Get-WindowLayout $gameHwnd
      L ('rect_before_clickback=' + $winMid.Left + ',' + $winMid.Top + ',' + $winMid.Right + ',' + $winMid.Bottom + ' maximized=' + $winMid.IsMaximized)
      $tmpShot = Join-Path $cap '02b2_before_clickback.png'
      Save-PrimaryShot $tmpShot | Out-Null
      $layoutMid = Get-LayoutFromShot $tmpShot $winMid
      $ptBack = Get-PointFromCanvas $layoutMid.Canvas 0.50 0.664
      $safeBack = Find-SafePoint $ptBack.X $ptBack.Y $winMid $layoutMid.Canvas 'clickback'
      if ($safeBack.Ok -ne $true) {
        L 'STOP: recomputed click-back point is not on the actual canvas; not pressing, not stealing focus'
        $script:abortReason = 'CLICKBACK_POINT_NOT_ON_CANVAS'
        $aborted = $true
      } else {
        L ('clickback_canvas_point=' + $safeBack.X + ',' + $safeBack.Y + ' (real mouse click on canvas; not SetForegroundWindow)')
        Click-ScreenPoint ([int]$safeBack.X) ([int]$safeBack.Y) 'switchback_canvas'
        Start-Sleep -Milliseconds 500
        if ((Get-LogonUICount) -gt 0) {
          L 'STOP: lock screen after click-back; not unlocking, not sending more input'
          $script:abortReason = 'LOCK'
          $aborted = $true
        } else {
          $winBack0 = Get-WindowLayout $gameHwnd
          L ('rect_immediately_after_switchback=' + $winBack0.Left + ',' + $winBack0.Top + ',' + $winBack0.Right + ',' + $winBack0.Bottom + ' maximized=' + $winBack0.IsMaximized)
          $fgBack = Get-FgInfo
          L ('fg_after_switchback pid=' + $fgBack.Pid + ' name=' + $fgBack.Name + ' title=' + $fgBack.Title + ' rect=' + $fgBack.Left + ',' + $fgBack.Top + ',' + $fgBack.Right + ',' + $fgBack.Bottom)
          $afterSwitch = Join-Path $cap '02c_after_switchback.png'
          $avgSw = Save-PrimaryShot $afterSwitch
          L ('shot_after_switchback_avg=' + $avgSw)
          Save-TopCrop $afterSwitch (Join-Path $cap '02c_after_switchback_topbar.png') 140
          $titleBack = ([string]$fgBack.Title -match '裂巷救援|127\.0\.0\.1|18066|18067|18068|18069|18070')
          L ('switchback_title_loopback_or_game=' + $titleBack + ' title=' + $fgBack.Title)
          $midX = [int](($fgBack.Left + $fgBack.Right) / 2)
          L ('switchback_fg_midX=' + $midX)
          $snapAfterSwitchImmediate = Get-CdpSnapSafe 'after_switchback'
          if (-not (Test-GameForeground)) {
            L 'STOP: after canvas click-back, verify Chrome is not foreground; not sending pointer, not stealing focus again'
            $script:abortReason = 'LOST_FG_AFTER_SWITCHBACK'
            $aborted = $true
          } elseif ($midX -lt 0) {
            L 'STOP: after switchback, foreground midX is on secondary; not sending pointer'
            $script:abortReason = 'FG_ON_SECONDARY_AFTER_SWITCHBACK'
            $aborted = $true
          } else {
            $maxOk = Restore-MaximizeIfNeeded $gameHwnd 'after_switchback'
            if (-not $maxOk) {
              L 'STOP: after switchback the window is not maximized, and SW_MAXIMIZE=3 did not restore the maximized 9:16 layout; not probing a 1280x720 restored window'
              $script:abortReason = 'NOT_MAXIMIZED_AFTER_SWITCHBACK'
              $aborted = $true
              $afterMaxFail = Join-Path $cap '02d_not_maximized_after_switchback.png'
              Save-PrimaryShot $afterMaxFail | Out-Null
              Save-TopCrop $afterMaxFail (Join-Path $cap '02d_not_maximized_topbar.png') 140
            } else {
              $switchbackMaximized = $true
              Start-Sleep -Milliseconds 400
              $afterMax = Join-Path $cap '02d_after_switchback_maximized.png'
              $avgMax = Save-PrimaryShot $afterMax
              L ('shot_after_switchback_maximized_avg=' + $avgMax)
              Save-TopCrop $afterMax (Join-Path $cap '02d_after_switchback_maximized_topbar.png') 140
              $winBack = Get-WindowLayout $gameHwnd
              $script:layout = Get-LayoutFromShot $afterMax $winBack
              L ('layout_recomputed_after_switchback window=' + $winBack.Left + ',' + $winBack.Top + ',' + $winBack.Right + ',' + $winBack.Bottom + ' maximized=' + $winBack.IsMaximized + ' canvas=' + $script:layout.Canvas.Left + ',' + $script:layout.Canvas.Top + ',' + $script:layout.Canvas.Right + ',' + $script:layout.Canvas.Bottom + ' swing_split_x=' + $script:layout.SwingSplitX)
              $fgBack2 = Get-FgInfo
              L ('fg_after_maximize_confirm pid=' + $fgBack2.Pid + ' name=' + $fgBack2.Name + ' title=' + $fgBack2.Title)
              $snapAfterSwitchMax = Get-CdpSnapSafe 'after_switchback_maximized'
              $geoMax = Get-GeoSafe 'after_switchback_maximized'
              [void](Set-ActiveCssRect $geoMax 'after_switchback_maximized')
              if (-not (Test-GameForeground)) {
                L 'STOP: lost foreground after maximize confirm; not sending pointer, not stealing focus again'
                $script:abortReason = 'LOST_FG_AFTER_SWITCHBACK'
                $aborted = $true
              } else {
                $hasF = (Test-CdpHasFocusFlag $snapAfterSwitchMax) -or (Test-CdpHasFocusFlag $snapAfterSwitchImmediate)
                $gotFoc = (Test-CdpEventType $snapAfterSwitchMax 'window.focus' $script:switchAwayTs) -or (Test-CdpEventType $snapAfterSwitchImmediate 'window.focus' $script:switchAwayTs)
                L ('switchback_hasFocus=' + $hasF + ' window.focus_seen=' + $gotFoc)
                if (-not $hasF -and -not $gotFoc) {
                  L 'STOP: after switch-back, CDP did not record hasFocus()=true or window.focus; not starting canvas probes'
                  $script:abortReason = 'SWITCHBACK_PAGE_FOCUS_NOT_CONFIRMED'
                  $aborted = $true
                } else {
                  $focusSwitchDone = $true
                  L ('focus_switch_completed_verified_maximized_layout_recomputed method=' + $script:switchMethod)
                }
              }
            }
          }
        }
      }
    }
  }

  $beforePointer = Join-Path $cap '03_before_pointer.png'
  if ($aborted -ne $true) {
    $avgB = Save-PrimaryShot $beforePointer
    L ('shot_before_pointer_avg=' + $avgB)
  }

  if ($aborted -eq $true) {
    L ('SETUP aborted before follow-the-hero walks: ' + $script:abortReason)
    $code = 'ABORTED:' + $script:abortReason
    $code | Set-Content -LiteralPath (Join-Path $cap 'SETUP_RESULT.txt') -Encoding UTF8
    $code | Set-Content -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt') -Encoding UTF8
    L ('SETUP_RESULT=' + $code)
    L ('PLAY_RESULT=' + $code + ' (abort only; not RAN)')
    try { Get-CdpSnapSafe 'setup_abort' | Out-Null } catch {}
    try { Close-CdpSession } catch {}
    exit 30
  }

  $geoReady = Get-GeoSafe 'setup_ready_for_follow'
  [void](Set-ActiveCssRect $geoReady 'setup_ready_for_follow')
  $snapReady = Get-CdpSnapSafe 'setup_ready_for_follow'
  $hasF2 = Test-CdpHasFocusFlag $snapReady
  L ('setup_ready hasFocus=' + $hasF2 + ' maximized=' + $switchbackMaximized + ' method=' + $script:switchMethod)

  $state = [ordered]@{
    time = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff')
    setup_result = 'READY'
    switch_method = [string]$script:switchMethod
    switchback_maximized = [bool]$switchbackMaximized
    focus_switch_done = [bool]$focusSwitchDone
    hasFocus = $hasF2
    cssRect = $(if ($script:cssRect) { $script:cssRect } else { $null })
    devicePixelRatio = $(if ($geoReady) { $geoReady.devicePixelRatio } else { $null })
    visualViewport = $(if ($geoReady) { $geoReady.visualViewport } else { $null })
    url = $(if ($geoReady) { [string]$geoReady.url } else { '' })
    ready = $(if ($geoReady) { [string]$geoReady.ready } else { '' })
  }
  $stateJson = $state | ConvertTo-Json -Depth 8
  [IO.File]::WriteAllText((Join-Path $cap 'setup_state.json'), $stateJson, (New-Object System.Text.UTF8Encoding $false))
  'READY' | Set-Content -LiteralPath (Join-Path $cap 'SETUP_RESULT.txt') -Encoding UTF8
  L 'SETUP_RESULT=READY (chrome, temp server, GDI recorder left running; no walk yet; PLAY_RESULT not written)'
  try { Close-CdpSession } catch {}
  L '==== desktop_verify_company_r1 setup phase end (ready for follow-the-hero probes) ===='
  exit 0
} catch {
  L ('SETUP uncaught error: ' + $_.Exception.Message)
  'ABORTED:SETUP_ERROR' | Set-Content -LiteralPath (Join-Path $cap 'SETUP_RESULT.txt') -Encoding UTF8
  'ABORTED:SETUP_ERROR' | Set-Content -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt') -Encoding UTF8
  try { Close-CdpSession } catch {}
  exit 31
}
