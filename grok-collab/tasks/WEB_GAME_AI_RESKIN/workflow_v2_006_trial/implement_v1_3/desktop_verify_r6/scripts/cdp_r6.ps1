# CDP helper for 006 v1.3 desktop verify round 6. Read-only plus temporary in-page listeners.
# Does not change page source on disk. Functions log with Write-Host / file, not Write-Output.
$ErrorActionPreference = 'Stop'

if (-not ([System.Management.Automation.PSTypeName]'CdpSessionR6').Type) {
Add-Type -TypeDefinition @"
using System;
using System.IO;
using System.Net.WebSockets;
using System.Text;
using System.Threading;
public class CdpSessionR6 : IDisposable {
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
  $s = New-Object CdpSessionR6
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
  $jsPath = Join-Path $base 'scripts_r6\cdp_hook.js'
  $js = Get-Content -LiteralPath $jsPath -Raw -Encoding UTF8
  $res = Invoke-CdpEvaluate $js 8000
  CdpL ('cdp_hook_value=' + $res.Value + ' error=' + $res.Error)
  $res.Raw | Set-Content -LiteralPath (Join-Path $cap 'cdp_hook_raw.json') -Encoding UTF8
  return $res
}

function Save-CdpSnapshot([string]$label) {
  $jsPath = Join-Path $base 'scripts_r6\cdp_snapshot.js'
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
    events = $(if ($parsed) { $parsed.events } else { @() })
    error = $res.Error
    raw = $res.Raw
  }
  $line = 'CDP[{0}] hasFocus={1} hidden={2} ready={3} visibility={4} hooked={5} eventCount={6} url={7}' -f $label, $snap.hasFocus, $snap.hidden, $snap.ready, $snap.visibilityState, $snap.hooked, $snap.eventCount, $snap.url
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

function Close-CdpSession {
  if ($script:CdpSession) {
    try { $script:CdpSession.Dispose() } catch {}
    $script:CdpSession = $null
    CdpL 'cdp_disconnected'
  }
}
