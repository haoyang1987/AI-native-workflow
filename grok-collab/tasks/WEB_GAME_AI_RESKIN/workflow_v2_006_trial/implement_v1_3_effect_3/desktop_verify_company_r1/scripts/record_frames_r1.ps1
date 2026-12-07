# CDP viewport JPEG recorder for company r1. CopyFromScreen is invalid on this token.
# Stops on STOP_RECORD_R1.txt or after 900s. Does not delete files. Does not touch official zip.
param()
$ErrorActionPreference = 'Stop'
$cap = 'C:\Users\Administrator\Documents\Codex\2026-11-30\006_v1.3_effect_3_desktop_verify_company_r1\capture_r1'
$outDir = Join-Path $cap 'frames_run1'
$log = Join-Path $cap 'record_frames.log'
$stopFile = Join-Path $cap 'STOP_RECORD_R1.txt'
$seconds = 900
$fps = 12
New-Item -ItemType Directory -Force -Path $outDir | Out-Null
function L([string]$m) {
  $line = '[{0}] {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff'), $m
  Add-Content -LiteralPath $log -Value $line -Encoding UTF8
  Write-Host $line
}
Add-Type -TypeDefinition @"
using System;
using System.IO;
using System.Net.WebSockets;
using System.Text;
using System.Threading;
public class CdpRecordR1 : IDisposable {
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
      CancellationTokenSource cts = new CancellationTokenSource((int)remaining.TotalMilliseconds);
      byte[] buf = new byte[262144];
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
  public bool IsOpen() { return ws != null && ws.State == WebSocketState.Open; }
  public void Dispose() {
    try { if (ws != null && ws.State == WebSocketState.Open) ws.CloseAsync(WebSocketCloseStatus.NormalClosure, "done", CancellationToken.None).GetAwaiter().GetResult(); } catch {}
    try { if (ws != null) ws.Dispose(); } catch {}
  }
}
"@
$list = (Invoke-WebRequest -Uri 'http://127.0.0.1:9222/json/list' -UseBasicParsing -TimeoutSec 5).Content | ConvertFrom-Json
$page = $list | Where-Object { $_.type -eq 'page' -and $_.url -like '*127.0.0.1:18066*' } | Select-Object -First 1
if (-not $page) { throw 'recorder: game page not found on 9222' }
L ('ws=' + $page.webSocketDebuggerUrl)
$cdp = New-Object CdpRecordR1
$cdp.Connect($page.webSocketDebuggerUrl, 8000)
L 'recorder_connected'
$sw = [Diagnostics.Stopwatch]::StartNew()
$i = 0
$interval = 1000.0 / $fps
$reason = 'time'
$fail = 0
while ($sw.Elapsed.TotalSeconds -lt $seconds) {
  if (Test-Path -LiteralPath $stopFile) { $reason = 'stop_file'; break }
  try {
    $id = $cdp.NextId()
    $payload = @{ id = $id; method = 'Page.captureScreenshot'; params = @{ format = 'jpeg'; quality = 80; fromSurface = $true } } | ConvertTo-Json -Compress -Depth 6
    $raw = $cdp.Call($payload, $id, 8000)
    $obj = $raw | ConvertFrom-Json
    if ($obj.result -and $obj.result.data) {
      $bytes = [Convert]::FromBase64String($obj.result.data)
      $path = Join-Path $outDir ('frame_{0:D4}.jpg' -f $i)
      [IO.File]::WriteAllBytes($path, $bytes)
      $i++
      $fail = 0
    } else {
      $fail++
      L ('empty_frame i=' + $i)
    }
  } catch {
    $fail++
    L ('frame_fail i=' + $i + ' err=' + $_.Exception.Message)
    if ($fail -ge 20) { $reason = 'too_many_failures'; break }
    Start-Sleep -Milliseconds 200
  }
  $target = $interval * $i
  $delay = [int]($target - $sw.Elapsed.TotalMilliseconds)
  if ($delay -gt 1) { Start-Sleep -Milliseconds $delay }
}
try { $cdp.Dispose() } catch {}
L ('done frames=' + $i + ' elapsed_ms=' + $sw.Elapsed.TotalMilliseconds + ' reason=' + $reason)
