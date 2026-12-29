# CDP helper for 006 v1.3 desktop verify round 8. Read-only plus temporary in-page listeners.
# Does not change page source on disk. Functions log with Write-Host / file, not Write-Output.
$ErrorActionPreference = 'Stop'

if (-not ([System.Management.Automation.PSTypeName]'CdpSessionR8').Type) {
Add-Type -TypeDefinition @"
using System;
using System.IO;
using System.Net.WebSockets;
using System.Text;
using System.Threading;
public class CdpSessionR8 : IDisposable {
  private ClientWebSocket ws;
  private int nextId = 1;
  public void Connect(string url, int timeoutMs) {
    ws = new ClientWebSocket();
    CancellationTokenSource cts = new CancellationTokenSource(timeoutMs);
    ws.ConnectAsync(new Uri(url), cts.Token).GetAwaiter().GetResult();
  }
  public string Call(string json, int id, int timeoutMs) {
    if (ws == null || ws.State != WebSocketState.Open) throw new InvalidOperationException("cdp not connected");
    byte[] bytes = Encoding.UTF8.GetBytes(json);
    ws.SendAsync(new ArraySegment<byte>(bytes), WebSocketMessageType.Text, true, CancellationToken.None).GetAwaiter().GetResult();
    DateTime deadline = DateTime.UtcNow.AddMilliseconds(timeoutMs);
    MemoryStream ms = new MemoryStream();
    string needle = "\"id\":" + id;
    string needleSp = "\"id\": " + id;
    while (DateTime.UtcNow < deadline) {
      TimeSpan remaining = deadline - DateTime.UtcNow;
      if (remaining.TotalMilliseconds < 1) break;
      CancellationTokenSource cts = new CancellationTokenSource(remaining);
      byte[] buf = new byte[65536];
      WebSocketReceiveResult result = ws.ReceiveAsync(new ArraySegment<byte>(buf), cts.Token).GetAwaiter().GetResult();
      ms.Write(buf, 0, result.Count);
      if (result.EndOfMessage) {
        string msg = Encoding.UTF8.GetString(ms.ToArray());
        ms.SetLength(0);
        if (msg.IndexOf(needle) >= 0 || msg.IndexOf(needleSp) >= 0) return msg;
      }
    }
    throw new TimeoutException("cdp timeout waiting for id " + id);
  }
  public int NextId() { return nextId++; }
  public void Dispose() {
    try {
      if (ws != null && ws.State == WebSocketState.Open) {
        CancellationTokenSource cts = new CancellationTokenSource(1000);
        ws.CloseAsync(WebSocketCloseStatus.NormalClosure, "done", cts.Token).GetAwaiter().GetResult();
      }
    } catch {}
    try { if (ws != null) ws.Dispose(); } catch {}
  }
}
"@
}

function Get-CdpLogPath {
  if ($script:CdpLogPath) { return $script:CdpLogPath }
  return (Join-Path $cap 'cdp_helper.log')
}
function CdpL([string]$msg) {
  $line = '[{0}] {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff'), $msg
  $p = Get-CdpLogPath
  try { Add-Content -LiteralPath $p -Value $line -Encoding UTF8 } catch {}
  Write-Host $line
}

function Find-CdpWsUrl([int]$debugPort, [int]$gamePort) {
  $listUrl = 'http://127.0.0.1:{0}/json/list' -f $debugPort
  $wc = New-Object System.Net.WebClient
  $wc.Encoding = [Text.Encoding]::UTF8
  $listRaw = $wc.DownloadString($listUrl)
  $outList = Join-Path $cap 'cdp_json_list.json'
  $listRaw | Set-Content -LiteralPath $outList -Encoding UTF8
  CdpL ('cdp_json_list_len=' + $listRaw.Length)
  $pages = $listRaw | ConvertFrom-Json
  $wsUrl = ''
  $pageUrl = ''
  $pageTitle = ''
  foreach ($pg in @($pages)) {
    $u = [string]$pg.url
    $wsu = [string]$pg.webSocketDebuggerUrl
    CdpL ('cdp_tab type=' + $pg.type + ' url=' + $u + ' title=' + $pg.title)
    if ($wsu -and $u -match ('127\.0\.0\.1:' + $gamePort) -and $u -notmatch 'audit=1') {
      if ((-not $wsUrl) -or ([string]$pg.type -eq 'page')) {
        $wsUrl = $wsu
        $pageUrl = $u
        $pageTitle = [string]$pg.title
      }
    }
  }
  return [pscustomobject]@{ WsUrl = $wsUrl; PageUrl = $pageUrl; Title = $pageTitle; Raw = $listRaw }
}

function Connect-CdpSession([string]$wsUrl) {
  if ($script:CdpSession) {
    try { $script:CdpSession.Dispose() } catch {}
    $script:CdpSession = $null
  }
  $s = New-Object CdpSessionR8
  $s.Connect($wsUrl, 8000)
  $script:CdpSession = $s
  $script:CdpWsUrl = $wsUrl
  CdpL ('cdp_connected ws=' + $wsUrl)
}

function Invoke-CdpRaw([string]$method, $paramsObj, [int]$timeoutMs = 8000) {
  if (-not $script:CdpSession) { throw 'cdp not connected' }
  $id = $script:CdpSession.NextId()
  $payload = @{ id = $id; method = $method }
  if ($null -ne $paramsObj) { $payload.params = $paramsObj }
  $json = $payload | ConvertTo-Json -Compress -Depth 12
  CdpL ('cdp_call id=' + $id + ' method=' + $method + ' json_len=' + $json.Length)
  $raw = $script:CdpSession.Call($json, $id, $timeoutMs)
  return $raw
}

function Invoke-CdpEvaluate([string]$expression, [int]$timeoutMs = 8000) {
  $raw = Invoke-CdpRaw 'Runtime.evaluate' @{ expression = $expression; returnByValue = $true; awaitPromise = $false } $timeoutMs
  $obj = $raw | ConvertFrom-Json
  $err = $null
  if ($obj.result -and $obj.result.exceptionDetails) {
    $err = [string]$obj.result.exceptionDetails.text
    CdpL ('cdp_eval_exception=' + $err)
  }
  $value = $null
  if ($obj.result -and $obj.result.result) {
    $value = $obj.result.result.value
  }
  return [pscustomobject]@{ Raw = $raw; Value = $value; Error = $err }
}

function Install-CdpHook {
  $jsPath = Join-Path $base 'scripts_r10\cdp_hook.js'
  $js = Get-Content -LiteralPath $jsPath -Raw -Encoding UTF8
  $res = Invoke-CdpEvaluate $js 8000
  CdpL ('cdp_hook_value=' + $res.Value + ' error=' + $res.Error)
  $res.Raw | Set-Content -LiteralPath (Join-Path $cap 'cdp_hook_raw.json') -Encoding UTF8
  return $res
}

function Save-CdpSnapshot([string]$label) {
  $jsPath = Join-Path $base 'scripts_r10\cdp_snapshot.js'
  $js = Get-Content -LiteralPath $jsPath -Raw -Encoding UTF8
  $res = Invoke-CdpEvaluate $js 8000
  $parsed = $null
  $valueText = [string]$res.Value
  if ($valueText) {
    try { $parsed = $valueText | ConvertFrom-Json } catch { CdpL ('cdp_snapshot_parse_fail=' + $_.Exception.Message) }
  }
  $snap = [ordered]@{
    label = $label
    time = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff')
    hasFocus = $(if ($parsed) { $parsed.hasFocus } else { $null })
    hidden = $(if ($parsed) { $parsed.hidden } else { $null })
    ready = $(if ($parsed) { [string]$parsed.ready } else { '' })
    visibilityState = $(if ($parsed) { [string]$parsed.visibilityState } else { '' })
    url = $(if ($parsed) { [string]$parsed.url } else { '' })
    title = $(if ($parsed) { [string]$parsed.title } else { '' })
    hooked = $(if ($parsed) { $parsed.hooked } else { $null })
    eventCount = $(if ($parsed) { $parsed.eventCount } else { $null })
    canvas = $(if ($parsed) { $parsed.canvas } else { $null })
    cssRect = $(if ($parsed) { $parsed.cssRect } else { $null })
    devicePixelRatio = $(if ($parsed) { $parsed.devicePixelRatio } else { $null })
    innerWidth = $(if ($parsed) { $parsed.innerWidth } else { $null })
    innerHeight = $(if ($parsed) { $parsed.innerHeight } else { $null })
    scrollX = $(if ($parsed) { $parsed.scrollX } else { $null })
    scrollY = $(if ($parsed) { $parsed.scrollY } else { $null })
    visualViewport = $(if ($parsed) { $parsed.visualViewport } else { $null })
    events = $(if ($parsed) { $parsed.events } else { @() })
    error = $res.Error
    raw = $res.Raw
  }
  $cssTxt = 'n/a'
  if ($snap.cssRect) {
    $cssTxt = ('{0},{1},{2},{3} w={4} h={5}' -f $snap.cssRect.left, $snap.cssRect.top, $snap.cssRect.right, $snap.cssRect.bottom, $snap.cssRect.width, $snap.cssRect.height)
  }
  $line = 'CDP[{0}] hasFocus={1} hidden={2} ready={3} visibility={4} hooked={5} eventCount={6} dpr={7} cssRect={8} url={9}' -f $label, $snap.hasFocus, $snap.hidden, $snap.ready, $snap.visibilityState, $snap.hooked, $snap.eventCount, $snap.devicePixelRatio, $cssTxt, $snap.url
  CdpL $line
  if (Get-Command L -ErrorAction SilentlyContinue) { L $line }

  $focusPath = Join-Path $cap 'cdp_focus.json'
  $arr = @()
  if (Test-Path -LiteralPath $focusPath) {
    try {
      $existing = Get-Content -LiteralPath $focusPath -Raw -Encoding UTF8 | ConvertFrom-Json
      if ($existing) { $arr = @($existing) }
    } catch {}
  }
  $arr += [pscustomobject]$snap
  $jsonText = $arr | ConvertTo-Json -Depth 12; [IO.File]::WriteAllText($focusPath, $jsonText, (New-Object System.Text.UTF8Encoding $false))

  $evPath = Join-Path $cap 'page_events.log'
  $header = '==== {0} {1} hasFocus={2} hidden={3} ready={4} eventCount={5} ====' -f $label, $snap.time, $snap.hasFocus, $snap.hidden, $snap.ready, $snap.eventCount
  Add-Content -LiteralPath $evPath -Value $header -Encoding UTF8
  if ($parsed -and $parsed.events) {
    foreach ($ev in @($parsed.events)) {
      $elog = ($ev | ConvertTo-Json -Compress -Depth 8)
      Add-Content -LiteralPath $evPath -Value $elog -Encoding UTF8
    }
  }
  if ($res.Error) {
    Add-Content -LiteralPath $evPath -Value ('ERROR ' + $res.Error) -Encoding UTF8
  }
  return [pscustomobject]$snap
}



function Get-CdpGeometry([string]$label = 'geometry') {
  $jsPath = Join-Path $base 'scripts_r10\cdp_geometry.js'
  $js = Get-Content -LiteralPath $jsPath -Raw -Encoding UTF8
  $res = Invoke-CdpEvaluate $js 8000
  $parsed = $null
  $valueText = [string]$res.Value
  if ($valueText) {
    try { $parsed = $valueText | ConvertFrom-Json } catch { CdpL ('cdp_geometry_parse_fail=' + $_.Exception.Message) }
  }
  $geo = [ordered]@{
    label = $label
    time = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff')
    cssRect = $(if ($parsed) { $parsed.cssRect } else { $null })
    canvas = $(if ($parsed) { $parsed.canvas } else { $null })
    devicePixelRatio = $(if ($parsed) { $parsed.devicePixelRatio } else { $null })
    innerWidth = $(if ($parsed) { $parsed.innerWidth } else { $null })
    innerHeight = $(if ($parsed) { $parsed.innerHeight } else { $null })
    scrollX = $(if ($parsed) { $parsed.scrollX } else { $null })
    scrollY = $(if ($parsed) { $parsed.scrollY } else { $null })
    visualViewport = $(if ($parsed) { $parsed.visualViewport } else { $null })
    hasFocus = $(if ($parsed) { $parsed.hasFocus } else { $null })
    hidden = $(if ($parsed) { $parsed.hidden } else { $null })
    ready = $(if ($parsed) { [string]$parsed.ready } else { '' })
    url = $(if ($parsed) { [string]$parsed.url } else { '' })
    title = $(if ($parsed) { [string]$parsed.title } else { '' })
    error = $res.Error
  }
  $cssTxt = 'n/a'
  if ($geo.cssRect) {
    $cssTxt = ('{0},{1},{2},{3} w={4} h={5}' -f $geo.cssRect.left, $geo.cssRect.top, $geo.cssRect.right, $geo.cssRect.bottom, $geo.cssRect.width, $geo.cssRect.height)
  }
  $vvTxt = 'n/a'
  if ($geo.visualViewport) {
    $vvTxt = ('off={0},{1} size={2}x{3} scale={4}' -f $geo.visualViewport.offsetLeft, $geo.visualViewport.offsetTop, $geo.visualViewport.width, $geo.visualViewport.height, $geo.visualViewport.scale)
  }
  $line = 'CDP_GEOM[{0}] dpr={1} cssRect={2} visualViewport={3} hasFocus={4} ready={5}' -f $label, $geo.devicePixelRatio, $cssTxt, $vvTxt, $geo.hasFocus, $geo.ready
  CdpL $line
  if (Get-Command L -ErrorAction SilentlyContinue) { L $line }

  $geoPath = Join-Path $cap 'css_geometry.json'
  $arr = @()
  if (Test-Path -LiteralPath $geoPath) {
    try {
      $existing = Get-Content -LiteralPath $geoPath -Raw -Encoding UTF8 | ConvertFrom-Json
      if ($existing) { $arr = @($existing) }
    } catch {}
  }
  $arr += [pscustomobject]$geo
  $jsonText = $arr | ConvertTo-Json -Depth 12; [IO.File]::WriteAllText($geoPath, $jsonText, (New-Object System.Text.UTF8Encoding $false))

  $focusPath = Join-Path $cap 'cdp_focus.json'
  $farr = @()
  if (Test-Path -LiteralPath $focusPath) {
    try {
      $existingF = Get-Content -LiteralPath $focusPath -Raw -Encoding UTF8 | ConvertFrom-Json
      if ($existingF) { $farr = @($existingF) }
    } catch {}
  }
  $geomSnap = [ordered]@{
    label = ('geometry:' + $label)
    time = $geo.time
    hasFocus = $geo.hasFocus
    hidden = $geo.hidden
    ready = $geo.ready
    url = $geo.url
    title = $geo.title
    cssRect = $geo.cssRect
    devicePixelRatio = $geo.devicePixelRatio
    innerWidth = $geo.innerWidth
    innerHeight = $geo.innerHeight
    scrollX = $geo.scrollX
    scrollY = $geo.scrollY
    visualViewport = $geo.visualViewport
    canvas = $geo.canvas
    error = $geo.error
  }
  $farr += [pscustomobject]$geomSnap
  $fjson = $farr | ConvertTo-Json -Depth 12; [IO.File]::WriteAllText($focusPath, $fjson, (New-Object System.Text.UTF8Encoding $false))
  return [pscustomobject]$geo
}

function Invoke-CdpRawText([string]$json, [int]$id, [int]$timeoutMs = 8000) {
  if (-not $script:CdpSession) { throw 'cdp not connected' }
  CdpL ('cdp_call id=' + $id + ' json=' + $json)
  $raw = $script:CdpSession.Call($json, $id, $timeoutMs)
  return $raw
}

function Invoke-CdpMouseEvent([string]$type, [double]$x, [double]$y, [string]$button, [int]$buttons, [int]$clickCount = 1) {
  if (-not $script:CdpSession) { throw 'cdp not connected' }
  $id = $script:CdpSession.NextId()
  $inv = [Globalization.CultureInfo]::InvariantCulture
  $xs = ([double]$x).ToString('0.###', $inv)
  $ys = ([double]$y).ToString('0.###', $inv)
  $json = '{{"id":{0},"method":"Input.dispatchMouseEvent","params":{{"type":"{1}","x":{2},"y":{3},"button":"{4}","buttons":{5},"clickCount":{6},"pointerType":"mouse"}}}}' -f $id, $type, $xs, $ys, $button, [int]$buttons, [int]$clickCount
  $raw = Invoke-CdpRawText $json $id 8000
  CdpL ('cdp_mouse type=' + $type + ' x=' + $xs + ' y=' + $ys + ' button=' + $button + ' buttons=' + $buttons + ' raw_len=' + $raw.Length)
  return $raw
}

function Invoke-CdpTouchEvent([string]$type, $points) {
  if (-not $script:CdpSession) { throw 'cdp not connected' }
  $id = $script:CdpSession.NextId()
  $inv = [Globalization.CultureInfo]::InvariantCulture
  $ptJson = New-Object System.Collections.Generic.List[string]
  foreach ($pt in @($points)) {
    if ($null -eq $pt) { continue }
    $xs = ([double]$pt.X).ToString('0.###', $inv)
    $ys = ([double]$pt.Y).ToString('0.###', $inv)
    $tid = 0
    try { if ($null -ne $pt.Id) { $tid = [int]$pt.Id } } catch {}
    $ptJson.Add(('{{"x":{0},"y":{1},"id":{2}}}' -f $xs, $ys, $tid))
  }
  $arr = '[]'
  if ($ptJson.Count -gt 0) { $arr = '[' + [string]::Join(',', $ptJson.ToArray()) + ']' }
  $json = '{{"id":{0},"method":"Input.dispatchTouchEvent","params":{{"type":"{1}","touchPoints":{2}}}}}' -f $id, $type, $arr
  $raw = Invoke-CdpRawText $json $id 8000
  CdpL ('cdp_touch type=' + $type + ' points=' + $ptJson.Count + ' raw_len=' + $raw.Length)
  return $raw
}

function Test-CssPointInRect([double]$x, [double]$y, $rect, [double]$pad = 1) {
  if ($null -eq $rect) { return $false }
  $l = [double]$rect.left
  $t = [double]$rect.top
  $r = [double]$rect.right
  $b = [double]$rect.bottom
  return [bool]($x -ge ($l + $pad) -and $x -le ($r - $pad) -and $y -ge ($t + $pad) -and $y -le ($b - $pad))
}

function Get-CssPoint([object]$rect, [double]$fx, [double]$fy) {
  if ($null -eq $rect) { return $null }
  $x = [double]$rect.left + ([double]$rect.width * $fx)
  $y = [double]$rect.top + ([double]$rect.height * $fy)
  return [pscustomobject]@{ X = $x; Y = $y; Fx = $fx; Fy = $fy }
}

function Get-PointerHitsFromSnap($snap, $rect, [string]$kind = 'pointerdown') {
  $hits = @()
  if ($null -eq $snap -or $null -eq $snap.events) { return $hits }
  foreach ($ev in @($snap.events)) {
    $tp = [string]$ev.type
    if ($tp -notmatch [regex]::Escape($kind)) { continue }
    $cx = $null
    $cy = $null
    try { if ($null -ne $ev.clientX) { $cx = [double]$ev.clientX } } catch {}
    try { if ($null -ne $ev.clientY) { $cy = [double]$ev.clientY } } catch {}
    if ($null -eq $cx -or $null -eq $cy) {
      try { if ($null -ne $ev.touch0X) { $cx = [double]$ev.touch0X } } catch {}
      try { if ($null -ne $ev.touch0Y) { $cy = [double]$ev.touch0Y } } catch {}
    }
    $inRect = $false
    if ($null -ne $cx -and $null -ne $cy -and $null -ne $rect) {
      $inRect = Test-CssPointInRect $cx $cy $rect 0
    }
    $tid = ''
    $ttag = ''
    try { $tid = [string]$ev.targetId } catch {}
    try { $ttag = [string]$ev.targetTag } catch {}
    $onGame = ($tid -eq 'game') -or ($ttag -match 'CANVAS')
    if ($inRect -or $onGame) {
      $hits += [pscustomobject]@{
        Type = $tp
        TargetId = $tid
        TargetTag = $ttag
        ClientX = $cx
        ClientY = $cy
        Button = $(if ($null -ne $ev.button) { $ev.button } else { $null })
        InRect = $inRect
        OnGame = $onGame
        Time = $(if ($null -ne $ev.t) { $ev.t } else { $null })
        Iso = $(if ($null -ne $ev.iso) { [string]$ev.iso } else { '' })
      }
    }
  }
  return @($hits)
}

function Close-CdpSession {
  if ($script:CdpSession) {
    try { $script:CdpSession.Dispose() } catch {}
    $script:CdpSession = $null
    CdpL 'cdp_disconnected'
  }
}
