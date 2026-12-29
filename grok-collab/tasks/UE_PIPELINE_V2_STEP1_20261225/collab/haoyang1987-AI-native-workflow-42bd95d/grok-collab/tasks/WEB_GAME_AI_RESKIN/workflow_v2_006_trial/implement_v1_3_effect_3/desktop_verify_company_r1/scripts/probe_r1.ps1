# 006 v1.3 desktop verify round 8 follow-the-hero probe.
# One action per run, parameters from capture_r1\probe_request.json.
# Re-reads live #game CSS rect before dispatching CDP Input.dispatchMouseEvent.
# Does not use user32 mouse_event for walk/swing. Does not modify official zip or r1-r7.
# Does not write PLAY_RESULT=RAN. On abort writes ABORTED:... and probe_result.json.
$ErrorActionPreference = 'Stop'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-30\006_v1.3_effect_3_desktop_verify_company_r1'
. (Join-Path $base 'scripts_r1\lib_play_r1.ps1')

function Save-PreviewJpeg([string]$srcPng, [string]$dstJpg, [int]$width = 960) {
  if (-not (Test-Path -LiteralPath $srcPng)) { return }
  $src = Open-BitmapUnlocked $srcPng
  if ($null -eq $src) { return }
  $height = [Math]::Max(1, [int]([double]$src.Height * $width / $src.Width))
  $dst = New-Object System.Drawing.Bitmap $width, $height
  $g = [System.Drawing.Graphics]::FromImage($dst)
  $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $g.DrawImage($src, 0, 0, $width, $height)
  $encoder = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' }
  $ep = New-Object System.Drawing.Imaging.EncoderParameters(1)
  $ep.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter([System.Drawing.Imaging.Encoder]::Quality, [long]82)
  $dst.Save($dstJpg, $encoder, $ep)
  $g.Dispose(); $dst.Dispose(); $src.Dispose()
}

function Save-NamedShot([string]$name) {
  if ([string]::IsNullOrWhiteSpace($name)) { return $null }
  if (-not [IO.Path]::IsPathRooted($name)) { $name = Join-Path $cap $name }
  $avg = Save-PrimaryShot $name
  L ('shot=' + $name + ' avg=' + $avg)
  $jpg = [IO.Path]::ChangeExtension($name, '.jpg')
  try { Save-PreviewJpeg $name $jpg 960 } catch { L ('preview_fail=' + $_.Exception.Message) }
  if ($null -ne $script:layout -and $script:layout.Canvas) {
    $c = $script:layout.Canvas
    $cx = [int](($c.Left + $c.Right) / 2)
    $cy = [int](($c.Top + $c.Bottom) / 2)
    $crop = [IO.Path]::ChangeExtension($name, $null) + '_crop.png'
    try { Save-ClickCrop $name $crop $cx $cy 280 } catch {}
  }
  return $name
}

function Write-ProbeResult($obj) {
  $path = Join-Path $cap 'probe_result.json'
  $json = $obj | ConvertTo-Json -Depth 8
  [IO.File]::WriteAllText($path, $json, (New-Object System.Text.UTF8Encoding $false))
  L ('probe_result written status=' + $obj.status)
}

function Get-DirOffsets([string]$dir) {
  $dx = 0.0
  $dy = 0.0
  switch ($dir.ToUpperInvariant()) {
    'N'  { $dy = -0.24 }
    'S'  { $dy =  0.16 }
    'E'  { $dx =  0.18 }
    'W'  { $dx = -0.18 }
    'NE' { $dx =  0.14; $dy = -0.20 }
    'NW' { $dx = -0.14; $dy = -0.20 }
    'SE' { $dx =  0.14; $dy =  0.14 }
    'SW' { $dx = -0.14; $dy =  0.14 }
    default { return $null }
  }
  return [pscustomobject]@{ Dx = $dx; Dy = $dy }
}

function Clamp-Joy([double]$fx, [double]$fy) {
  if ($fx -lt 0.08) { $fx = 0.08 }
  if ($fx -gt 0.50) { $fx = 0.50 }
  if ($fy -lt 0.40) { $fy = 0.40 }
  if ($fy -gt 0.88) { $fy = 0.88 }
  return [pscustomobject]@{ Fx = $fx; Fy = $fy }
}

L '==== desktop_verify_company_r1 probe ===='
L ('time=' + (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))

$reqPath = Join-Path $cap 'probe_request.json'
if (-not (Test-Path -LiteralPath $reqPath)) {
  L 'STOP: probe_request.json missing'
  Write-ProbeResult ([ordered]@{ status = 'ERROR'; reason = 'NO_REQUEST' })
  exit 40
}
$req = Get-Content -LiteralPath $reqPath -Raw -Encoding UTF8 | ConvertFrom-Json
$action = [string]$req.action
$label = [string]$req.label
if (-not $label) { $label = $action }
L ('action=' + $action + ' label=' + $label)

if ((Get-LogonUICount) -gt 0) {
  L 'STOP: LogonUI at probe start; not unlocking, not sending input'
  Save-NamedShot ('99_locked_' + $label + '.png') | Out-Null
  Write-ProbeResult ([ordered]@{ status = 'ABORTED'; reason = 'LOCK'; label = $label })
  'ABORTED:LOCK' | Set-Content -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt') -Encoding UTF8
  exit 20
}
if (-not (Test-GameForeground)) {
  L 'STOP: verify Chrome is not foreground; not stealing focus, not sending input'
  Save-NamedShot ('99_lost_fg_' + $label + '.png') | Out-Null
  Write-ProbeResult ([ordered]@{ status = 'ABORTED'; reason = 'lost_foreground'; label = $label })
  'ABORTED:lost_foreground' | Set-Content -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt') -Encoding UTF8
  exit 21
}

$gameHwnd = Get-VerifyChromeHandle
if ($gameHwnd -eq [IntPtr]::Zero) {
  L 'STOP: verify Chrome handle missing'
  Write-ProbeResult ([ordered]@{ status = 'ABORTED'; reason = 'NO_GAME_HWND'; label = $label })
  exit 21
}
if (-not (Restore-MaximizeIfNeeded $gameHwnd ('probe_' + $label))) {
  L 'STOP: window not maximized; not probing a restored window'
  Save-NamedShot ('99_not_max_' + $label + '.png') | Out-Null
  Write-ProbeResult ([ordered]@{ status = 'ABORTED'; reason = 'NOT_MAXIMIZED'; label = $label })
  exit 23
}

Initialize-CdpForPlay
if ($script:cdpOk -ne $true) {
  L 'STOP: CDP not connected'
  Write-ProbeResult ([ordered]@{ status = 'ABORTED'; reason = 'CDP_NOT_CONNECTED'; label = $label })
  exit 24
}

$geo = Get-GeoSafe ('probe_before_' + $label)
if (-not (Set-ActiveCssRect $geo ('probe_before_' + $label))) {
  L 'STOP: no #game CSS rect; not guessing physical/150%'
  Write-ProbeResult ([ordered]@{ status = 'ABORTED'; reason = 'no_css_rect'; label = $label })
  try { Close-CdpSession } catch {}
  exit 25
}
$snap0 = Get-CdpSnapSafe ('probe_before_' + $label)
$hasF = Test-CdpHasFocusFlag $snap0
L ('probe_before hasFocus=' + $hasF + ' ready=' + $(if ($geo) { $geo.ready } else { '' }) + ' url=' + $(if ($geo) { $geo.url } else { '' }))
if (-not $hasF) {
  L 'STOP: hasFocus is not true; not dispatching canvas probes'
  Write-ProbeResult ([ordered]@{ status = 'ABORTED'; reason = 'PAGE_FOCUS_NOT_CONFIRMED'; label = $label; hasFocus = $hasF })
  try { Close-CdpSession } catch {}
  exit 26
}

$win = Get-WindowLayout $gameHwnd
$shotBeforeName = [string]$req.beforeShot
if ($shotBeforeName) {
  $beforePath = Save-NamedShot $shotBeforeName
  $script:layout = Get-LayoutFromShot $beforePath $win
} elseif ($action -ne 'geo') {
  $tmpBefore = Join-Path $cap ('probe_tmp_before_' + $label + '.png')
  $beforePath = Save-NamedShot $tmpBefore
  $script:layout = Get-LayoutFromShot $beforePath $win
}

$rect = $script:cssRect
$held = $true
$usedFx0 = $null; $usedFy0 = $null; $usedFx1 = $null; $usedFy1 = $null
$usedX0 = $null; $usedY0 = $null; $usedX1 = $null; $usedY1 = $null
$button = 'left'
if ($req.button) { $button = [string]$req.button }
$holdMs = 1000
if ($req.holdMs) { $holdMs = [int]$req.holdMs }
$midShot = [string]$req.midShot
$afterShot = [string]$req.afterShot
$midPath = $null
if ($midShot) {
  if (-not [IO.Path]::IsPathRooted($midShot)) { $midPath = Join-Path $cap $midShot } else { $midPath = $midShot }
}

try {
  if ($action -eq 'shot' -or $action -eq 'geo') {
    $held = $true
    L ('action is ' + $action + '; no pointer dispatch')
  } elseif ($action -eq 'walk' -or $action -eq 'swing' -or $action -eq 'rbutton' -or $action -eq 'drag') {
    $fx0 = $null; $fy0 = $null; $fx1 = $null; $fy1 = $null
    if ($null -ne $req.fx0) { $fx0 = [double]$req.fx0 }
    if ($null -ne $req.fy0) { $fy0 = [double]$req.fy0 }
    if ($null -ne $req.fx1) { $fx1 = [double]$req.fx1 }
    if ($null -ne $req.fy1) { $fy1 = [double]$req.fy1 }

    if ($action -eq 'walk') {
      if ($null -eq $fx0) { $fx0 = 0.285 }
      if ($null -eq $fy0) { $fy0 = 0.70 }
      if (($null -eq $fx1 -or $null -eq $fy1) -and $req.dir) {
        $off = Get-DirOffsets ([string]$req.dir)
        if ($null -eq $off) { throw 'unknown walk dir' }
        $fx1 = $fx0 + $off.Dx
        $fy1 = $fy0 + $off.Dy
      }
      $c0 = Clamp-Joy $fx0 $fy0
      $c1 = Clamp-Joy $fx1 $fy1
      $fx0 = $c0.Fx; $fy0 = $c0.Fy; $fx1 = $c1.Fx; $fy1 = $c1.Fy
    } elseif ($action -eq 'swing' -or $action -eq 'drag') {
      if ($null -eq $fx0) { $fx0 = 0.785 }
      if ($null -eq $fy0) { $fy0 = 0.58 }
      if ($null -eq $fx1) { $fx1 = $fx0 }
      if ($null -eq $fy1) { $fy1 = $fy0 }
      # right 43% of the canvas (fx 0.57-0.97), avoid extreme edges and the 10-gold sticker
      if ($fx0 -lt 0.58) { $fx0 = 0.58 }
      if ($fx0 -gt 0.95) { $fx0 = 0.95 }
      if ($fx1 -lt 0.58) { $fx1 = 0.58 }
      if ($fx1 -gt 0.95) { $fx1 = 0.95 }
      if ($fy0 -lt 0.20) { $fy0 = 0.20 }
      if ($fy0 -gt 0.88) { $fy0 = 0.88 }
      if ($fy1 -lt 0.20) { $fy1 = 0.20 }
      if ($fy1 -gt 0.88) { $fy1 = 0.88 }
    } elseif ($action -eq 'rbutton') {
      if ($null -eq $fx0) { $fx0 = 0.70 }
      if ($null -eq $fy0) { $fy0 = 0.626 }
      if ($null -eq $fx1) { $fx1 = $fx0 }
      if ($null -eq $fy1) { $fy1 = $fy0 }
      $button = 'right'
    }

    $p0 = Get-CssPoint $rect $fx0 $fy0
    $p1 = Get-CssPoint $rect $fx1 $fy1
    $usedFx0 = $fx0; $usedFy0 = $fy0; $usedFx1 = $fx1; $usedFy1 = $fy1
    $usedX0 = $p0.X; $usedY0 = $p0.Y; $usedX1 = $p1.X; $usedY1 = $p1.Y
    L ('css_probe action=' + $action + ' fx0,fy0=' + $fx0 + ',' + $fy0 + ' fx1,fy1=' + $fx1 + ',' + $fy1 + ' xy0=' + $p0.X + ',' + $p0.Y + ' xy1=' + $p1.X + ',' + $p1.Y + ' holdMs=' + $holdMs + ' button=' + $button)
    $held = Hold-CdpMouseSafe ([double]$p0.X) ([double]$p0.Y) ([double]$p1.X) ([double]$p1.Y) $holdMs $button $midPath
    if ($held -eq $true -and $midPath -and (Test-Path -LiteralPath $midPath)) {
      try { Save-PreviewJpeg $midPath ([IO.Path]::ChangeExtension($midPath, '.jpg')) 960 } catch {}
    }
  } elseif ($action -eq 'spin') {
    $fxc = 0.30
    $fyc = 0.70
    if ($null -ne $req.fx0) { $fxc = [double]$req.fx0 }
    if ($null -ne $req.fy0) { $fyc = [double]$req.fy0 }
    $c = Clamp-Joy $fxc $fyc
    $center = Get-CssPoint $rect $c.Fx $c.Fy
    $radius = [double]$rect.width * 0.136
    if ($req.radiusPx) { $radius = [double]$req.radiusPx }
    if ($radius -lt 24) { $radius = 24 }
    $turns = 2
    if ($req.turns) { $turns = [int]$req.turns }
    $usedFx0 = $c.Fx; $usedFy0 = $c.Fy; $usedX0 = $center.X; $usedY0 = $center.Y
    L ('css_spin center=' + $center.X + ',' + $center.Y + ' r=' + $radius + ' turns=' + $turns + ' holdMs=' + $holdMs)
    $held = Hold-CdpJoystickCircleCss ([double]$center.X) ([double]$center.Y) $radius $holdMs $turns $midPath
    if ($held -eq $true -and $midPath -and (Test-Path -LiteralPath $midPath)) {
      try { Save-PreviewJpeg $midPath ([IO.Path]::ChangeExtension($midPath, '.jpg')) 960 } catch {}
    }
  } elseif ($action -eq 'swing_spin') {
    $fxc = 0.75
    $fyc = 0.58
    if ($null -ne $req.fx0) { $fxc = [double]$req.fx0 }
    if ($null -ne $req.fy0) { $fyc = [double]$req.fy0 }
    if ($fxc -lt 0.58) { $fxc = 0.58 }
    if ($fxc -gt 0.95) { $fxc = 0.95 }
    if ($fyc -lt 0.20) { $fyc = 0.20 }
    if ($fyc -gt 0.88) { $fyc = 0.88 }
    $center = Get-CssPoint $rect $fxc $fyc
    $radius = [double]$rect.width * 0.136
    if ($req.radiusPx) { $radius = [double]$req.radiusPx }
    if ($radius -lt 24) { $radius = 24 }
    $turns = 2
    if ($req.turns) { $turns = [int]$req.turns }
    $usedFx0 = $fxc; $usedFy0 = $fyc; $usedX0 = $center.X; $usedY0 = $center.Y
    L ('css_swing_spin center=' + $center.X + ',' + $center.Y + ' r=' + $radius + ' turns=' + $turns + ' holdMs=' + $holdMs)
    $held = Hold-CdpJoystickCircleCss ([double]$center.X) ([double]$center.Y) $radius $holdMs $turns $midPath
    if ($held -eq $true -and $midPath -and (Test-Path -LiteralPath $midPath)) {
      try { Save-PreviewJpeg $midPath ([IO.Path]::ChangeExtension($midPath, '.jpg')) 960 } catch {}
    }
  } else {
    L ('STOP: unknown action ' + $action)
    Write-ProbeResult ([ordered]@{ status = 'ERROR'; reason = 'UNKNOWN_ACTION'; action = $action; label = $label })
    try { Close-CdpSession } catch {}
    exit 41
  }

  if ($held -ne $true) {
    L ('probe aborted during dispatch: ' + $script:abortReason)
    if ($afterShot) { Save-NamedShot $afterShot | Out-Null }
    $snapA = Get-CdpSnapSafe ('probe_abort_' + $label)
    Write-ProbeResult ([ordered]@{
      status = 'ABORTED'
      reason = [string]$script:abortReason
      action = $action
      label = $label
      fx0 = $usedFx0; fy0 = $usedFy0; fx1 = $usedFx1; fy1 = $usedFy1
      x0 = $usedX0; y0 = $usedY0; x1 = $usedX1; y1 = $usedY1
      hasFocus = $hasF
    })
    if (-not (Test-Path -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt'))) {
      ('ABORTED:' + $script:abortReason) | Set-Content -LiteralPath (Join-Path $cap 'PLAY_RESULT.txt') -Encoding UTF8
    }
    try { Close-CdpSession } catch {}
    exit 30
  }

  if ($afterShot) { Save-NamedShot $afterShot | Out-Null }
  $snap1 = Get-CdpSnapSafe ('probe_after_' + $label)
  $geo1 = Get-GeoSafe ('probe_after_' + $label)
  [void](Set-ActiveCssRect $geo1 ('probe_after_' + $label))
  $ptrOk = $false
  $ptrDetail = ''
  if ($action -eq 'shot' -or $action -eq 'geo') {
    $ptrOk = $true
    $ptrDetail = 'no_dispatch'
  } else {
    $ptrOk = Test-PointerDownInGame $snap1 $rect ('probe_after_' + $label)
    $ptrDetail = [string]$script:pointerDownDetail
  }
  $hasF2 = Test-CdpHasFocusFlag $snap1
  $mot = $null
  if ($shotBeforeName -and $afterShot) {
    $a = $shotBeforeName
    $b = $afterShot
    if (-not [IO.Path]::IsPathRooted($a)) { $a = Join-Path $cap $a }
    if (-not [IO.Path]::IsPathRooted($b)) { $b = Join-Path $cap $b }
    if ((Test-Path -LiteralPath $a) -and (Test-Path -LiteralPath $b) -and $script:layout) {
      $mot = Get-CanvasMotion $a $b $script:layout.Canvas
      L ('motion label=' + $label + ' maxd=' + $mot.maxd + ' pct_gt20=' + $mot.pct + ' mean=' + $mot.mean)
    }
  }

  Write-ProbeResult ([ordered]@{
    status = 'OK'
    action = $action
    label = $label
    pointerDownInGame = [bool]$ptrOk
    pointerDetail = $ptrDetail
    inputPath = [string]$script:inputPath
    hasFocusBefore = $hasF
    hasFocusAfter = $hasF2
    fx0 = $usedFx0; fy0 = $usedFy0; fx1 = $usedFx1; fy1 = $usedFy1
    x0 = $usedX0; y0 = $usedY0; x1 = $usedX1; y1 = $usedY1
    holdMs = $holdMs
    button = $button
    cssRect = $rect
    devicePixelRatio = $(if ($geo) { $geo.devicePixelRatio } else { $null })
    motionMax = $(if ($mot) { $mot.maxd } else { $null })
    motionPct = $(if ($mot) { $mot.pct } else { $null })
    motionMean = $(if ($mot) { $mot.mean } else { $null })
    time = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff')
  })
  L ('PROBE_OK label=' + $label + ' pointerDownInGame=' + $ptrOk + ' detail=' + $ptrDetail)
  try { Close-CdpSession } catch {}
  L '==== probe end ===='
  exit 0
} catch {
  L ('PROBE uncaught error: ' + $_.Exception.Message)
  Write-ProbeResult ([ordered]@{ status = 'ERROR'; reason = $_.Exception.Message; action = $action; label = $label })
  try { Close-CdpSession } catch {}
  exit 31
}
