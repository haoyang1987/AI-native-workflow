# Temporary loopback server for 006 v1.3 desktop verify round 6 only.
# Lives beside the work copy. Does not touch the official zip or r1/r2/r3/r4/r5 capture.
param([int]$Port = 18066)
$ErrorActionPreference = 'Stop'
$root = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\work\006_v1.3_playable'
$outDir = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\capture_r6'
New-Item -ItemType Directory -Force -Path $outDir | Out-Null
$logPath = Join-Path $outDir 'server.log'
$statusPath = Join-Path $outDir 'server-status.json'

function Write-Log([string]$msg) {
  $line = '[{0}] {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff'), $msg
  Add-Content -LiteralPath $logPath -Value $line -Encoding UTF8
}

function Get-Mime([string]$path) {
  $ext = [IO.Path]::GetExtension($path).ToLowerInvariant()
  switch ($ext) {
    '.html' { return 'text/html; charset=utf-8' }
    '.htm'  { return 'text/html; charset=utf-8' }
    '.js'   { return 'text/javascript; charset=utf-8' }
    '.mjs'  { return 'text/javascript; charset=utf-8' }
    '.ts'   { return 'text/javascript; charset=utf-8' }
    '.json' { return 'application/json; charset=utf-8' }
    '.glb'  { return 'model/gltf-binary' }
    '.wasm' { return 'application/wasm' }
    '.css'  { return 'text/css; charset=utf-8' }
    '.txt'  { return 'text/plain; charset=utf-8' }
    '.md'   { return 'text/plain; charset=utf-8' }
    default { return 'application/octet-stream' }
  }
}

function Resolve-LocalPath([string]$urlPath) {
  if ([string]::IsNullOrEmpty($urlPath) -or $urlPath -eq '/') { return (Join-Path $root 'index.html') }
  if ($urlPath -eq '/index.html') { return (Join-Path $root 'index.html') }
  if ($urlPath -eq '/audit/build') { return (Join-Path $root 'audit\build.json') }
  $rel = $urlPath.TrimStart('/').Replace('/','\')
  $full = [IO.Path]::GetFullPath((Join-Path $root $rel))
  $rootFull = [IO.Path]::GetFullPath($root)
  if (-not $full.StartsWith($rootFull, [StringComparison]::OrdinalIgnoreCase)) { return $null }
  return $full
}

function Handle-Client([System.Net.Sockets.TcpClient]$client) {
  $stream = $null
  try {
    $client.ReceiveTimeout = 8000
    $client.SendTimeout = 8000
    $stream = $client.GetStream()
    $buf = New-Object byte[] 8192
    $mem = New-Object System.IO.MemoryStream
    while ($true) {
      if ($mem.Length -gt 0) {
        $textSoFar = [Text.Encoding]::ASCII.GetString($mem.ToArray())
        if ($textSoFar.Contains("`r`n`r`n") -or $textSoFar.Contains("`n`n")) { break }
      }
      $n = $stream.Read($buf, 0, $buf.Length)
      if ($n -le 0) { break }
      $mem.Write($buf, 0, $n)
      if ($mem.Length -gt 65536) { break }
    }
    $reqText = [Text.Encoding]::ASCII.GetString($mem.ToArray())
    $first = ($reqText -split "`r`n|`n")[0]
    if (-not $first) { return }
    $parts = $first.Split(' ')
    $method = $parts[0]
    $rawPath = if ($parts.Length -ge 2) { $parts[1] } else { '/' }
    $urlPath = $rawPath.Split('?')[0]
    $file = Resolve-LocalPath $urlPath
    $status = 200
    $bytes = [byte[]]@()
    $ctype = 'text/plain; charset=utf-8'
    if ($method -ne 'GET' -and $method -ne 'HEAD') {
      $status = 405
      $bytes = [Text.Encoding]::UTF8.GetBytes('Method Not Allowed')
    } elseif (-not $file -or -not (Test-Path -LiteralPath $file)) {
      $status = 404
      $bytes = [Text.Encoding]::UTF8.GetBytes('Not Found')
    } else {
      $ctype = Get-Mime $file
      if ($method -eq 'GET') { $bytes = [IO.File]::ReadAllBytes($file) } else { $bytes = [byte[]]@() }
    }
    $reason = switch ($status) { 200 { 'OK' } 404 { 'Not Found' } 405 { 'Method Not Allowed' } default { 'Error' } }
    if ($status -eq 200 -and $method -eq 'HEAD') { $len = (Get-Item -LiteralPath $file).Length } else { $len = $bytes.Length }
    $header = "HTTP/1.1 $status $reason`r`nContent-Type: $ctype`r`nContent-Length: $len`r`nCache-Control: no-store`r`nConnection: close`r`n`r`n"
    $hb = [Text.Encoding]::ASCII.GetBytes($header)
    $stream.Write($hb, 0, $hb.Length)
    if ($method -eq 'GET' -and $bytes.Length -gt 0) { $stream.Write($bytes, 0, $bytes.Length) }
    $stream.Flush()
    Write-Log ("{0} {1} -> {2} {3}" -f $method, $urlPath, $status, $len)
  } catch {
    Write-Log ("handle error: {0}" -f $_.Exception.Message)
  } finally {
    if ($stream) { try { $stream.Close() } catch {} }
    try { $client.Close() } catch {}
  }
}

Write-Log ("root=$root")
$listener = New-Object System.Net.Sockets.TcpListener ([Net.IPAddress]::Loopback, $Port)
try {
  $listener.Start()
} catch {
  Write-Log ("bind $Port failed: {0}" -f $_.Exception.Message)
  '{"ok":false,"error":"bind_failed"}' | Set-Content -LiteralPath $statusPath -Encoding UTF8
  throw
}
$url = "http://127.0.0.1:$Port/"
@{ port = $Port; url = $url; root = $root; pid = $PID; started = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss') } |
  ConvertTo-Json | Set-Content -LiteralPath $statusPath -Encoding UTF8
Write-Log ("listening $url pid=$PID")
Write-Host "SERVER_READY $url"

while ($true) {
  try {
    $client = $listener.AcceptTcpClient()
    Handle-Client $client
  } catch {
    Write-Log ("accept error: {0}" -f $_.Exception.Message)
    Start-Sleep -Milliseconds 50
  }
}
