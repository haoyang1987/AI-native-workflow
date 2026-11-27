# SLG_INTEL feishu_internal S1r2 read-only pull. ASCII only; group names live in config\groups.json (UTF-8).
# lark-cli read subcommands only (im +chat-search, im +chat-messages-list), --as user. No auth/send/group changes.
# Writes only under raw\, state\, evidence\ of $Root. Exit 0 = done, 10 = NEEDS_LOGIN, 2 = error.
param([string]$Root = $PSScriptRoot, [string]$Since = '2026-11-04T00:00:00+08:00', [string]$Until = '', [string]$Tag = 'run1')
$ErrorActionPreference = 'Stop'; $Cli = 'C:\Users\Administrator\AppData\Roaming\npm\lark-cli.cmd'
[Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false); $U8 = New-Object System.Text.UTF8Encoding($false); $Tz = [TimeSpan]::FromHours(8)
if (-not $Until) { $Until = [DateTimeOffset]::Now.ToOffset($Tz).ToString('yyyy-MM-ddTHH:mm:sszzz') }
foreach ($d in 'raw','state','evidence') { New-Item -ItemType Directory -Force (Join-Path $Root $d) | Out-Null }; $Ev = Join-Path $Root 'evidence'; $St = Join-Path $Root 'state'; $Raw = Join-Path $Root 'raw'
$CmdLog = Join-Path $Ev "commands_$Tag.log"; [IO.File]::WriteAllText($CmdLog, '', $U8)
$TokRe = '(?i)(access_token|refresh_token|app_secret|tenant_access_token)(["'']?\s*[:=]\s*["'']?)[^"''\s,}]+|Bearer\s+[A-Za-z0-9._\-]{10,}|\b(?:u|t|a|ur)-[A-Za-z0-9_\-\.]{30,}'
function Mask([string]$s) { [regex]::Replace($s, $TokRe, '***REDACTED***') }
function Lark([string[]]$a, [string]$shown) {
  $ErrorActionPreference = 'Continue'
  [IO.File]::AppendAllText($CmdLog, ([DateTimeOffset]::Now.ToOffset($Tz).ToString('o') + ' lark-cli ' + $shown + "`r`n"), $U8)
  $out = (& $Cli @a 2>&1 | ForEach-Object { "$_" }) -join "`n"
  if ($out -match 'token_missing|need_user_authorization|not logged in|login required|invalid_grant|refresh token') { throw 'NEEDS_LOGIN' }
  $i = $out.IndexOf('{'); $k = $out.LastIndexOf('}')
  if ($i -lt 0 -or $k -le $i) { throw ('NON_JSON: ' + (Mask $out.Substring(0, [Math]::Min(200, $out.Length)))) }
  $j = $out.Substring($i, $k - $i + 1) | ConvertFrom-Json
  if ($j.ok -eq $false) { throw ('API_ERROR: ' + (Mask (($j.error | ConvertTo-Json -Compress -Depth 5)))) }
  return $j
}
function Collect($n, [string]$key, $acc) {
  if ($null -eq $n) { return }; if ($n -is [System.Array]) { foreach ($x in $n) { Collect $x $key $acc }; return }
  if ($n -is [System.Management.Automation.PSCustomObject]) {
    if ($n.PSObject.Properties.Name -contains $key) { [void]$acc.Add($n); return }
    foreach ($p in $n.PSObject.Properties) { Collect $p.Value $key $acc }
  }
}
function ToSh($v) {
  $s = [string]$v; if (-not $s) { return $null }
  if ($s -match '^\d{13}$') { return [DateTimeOffset]::FromUnixTimeMilliseconds([long]$s).ToOffset($Tz) }
  if ($s -match '^\d{10}$') { return [DateTimeOffset]::FromUnixTimeSeconds([long]$s).ToOffset($Tz) }
  try { return [DateTimeOffset]::Parse($s).ToOffset($Tz) } catch { return $null }
}
$Cfg = [IO.File]::ReadAllText((Join-Path $Root 'config\groups.json'), [Text.Encoding]::UTF8) | ConvertFrom-Json
$SeenP = Join-Path $St 'seen.json'; $CurP = Join-Path $St 'cursor.json'; $res = @(); $status = 'PASS'
$Seen = @{}; if (Test-Path $SeenP) { ([IO.File]::ReadAllText($SeenP, $U8) | ConvertFrom-Json).PSObject.Properties | ForEach-Object { $Seen[$_.Name] = [string]$_.Value } }
$Cur = [ordered]@{}; if (Test-Path $CurP) { ([IO.File]::ReadAllText($CurP, $U8) | ConvertFrom-Json).PSObject.Properties | ForEach-Object { $Cur[$_.Name] = $_.Value } }
foreach ($g in $Cfg.groups) {
  $r = [ordered]@{ slug = $g.slug; verified = $false; chat_id = ''; count_fetched = 0; count_new = 0; count_updated = 0; first_time = ''; last_time = ''; files = @(); error = '' }
  try {
    $j = Lark @('im','+chat-search','--as','user','--query',[string]$g.name,'--disable-search-by-user','--page-size','50','--format','json') ("im +chat-search --as user --query <" + $g.slug + "> --disable-search-by-user --page-size 50 --format json")
    $acc = New-Object System.Collections.ArrayList; Collect $j 'chat_id' $acc
    $hit = @($acc | Where-Object { ([string]$(if ($_.name) { $_.name } else { $_.chat_name })).Trim() -eq ([string]$g.name).Trim() } | Select-Object -ExpandProperty chat_id -Unique)
    if ($hit.Count -ne 1) { $r.error = 'UNVERIFIED exact_name_matches=' + $hit.Count + ' candidates=' + $acc.Count; $res += $r; continue }
    $r.verified = $true; $r.chat_id = [string]$hit[0]
    $j = Lark @('im','+chat-messages-list','--as','user','--chat-id',$r.chat_id,'--start',$Since,'--end',$Until,'--order','asc','--page-all','--page-limit','100','--no-reactions','--format','json') ("im +chat-messages-list --as user --chat-id <id> --start $Since --end $Until --order asc --page-all --page-limit 100 --no-reactions --format json")
    $msgs = New-Object System.Collections.ArrayList; Collect $j 'message_id' $msgs; $r.count_fetched = $msgs.Count
    $byDay = @{}
    foreach ($m in $msgs) {
      $t = ToSh $m.create_time; $day = if ($t) { $t.ToString('yyyyMMdd') } else { 'unknown' }
      $id = [string]$m.message_id; $ut = [string]$m.update_time; $key = $g.slug + '|' + $id
      if (-not $Seen.ContainsKey($key)) { $r.count_new++ } elseif ($Seen[$key] -ne $ut) { $r.count_updated++ }
      $Seen[$key] = $ut
      $o = [ordered]@{ message_id = $id; chat_id = $r.chat_id; create_time = $(if ($t) { $t.ToString('o') } else { [string]$m.create_time }); update_time = $ut; msg_type = $m.msg_type; sender = $m.sender; item = $m }
      if (-not $byDay.ContainsKey($day)) { $byDay[$day] = [ordered]@{} }; $byDay[$day][$id] = $o
      if ($t -and (-not $r.first_time -or $t.ToString('o') -lt $r.first_time)) { $r.first_time = $t.ToString('o') }
      if ($t -and $t.ToString('o') -gt $r.last_time) { $r.last_time = $t.ToString('o'); $Cur[$g.slug] = $r.last_time }
    }
    $dir = Join-Path $Raw $g.slug; New-Item -ItemType Directory -Force $dir | Out-Null
    foreach ($day in $byDay.Keys) {
      $f = Join-Path $dir ($day + '.jsonl'); $all = [ordered]@{}
      if (Test-Path $f) { foreach ($ln in [IO.File]::ReadAllLines($f, $U8)) { if ($ln.Trim()) { $x = $ln | ConvertFrom-Json; $all[[string]$x.message_id] = $ln } } }
      foreach ($id in $byDay[$day].Keys) { $all[$id] = Mask ($byDay[$day][$id] | ConvertTo-Json -Depth 30 -Compress) }
      [IO.File]::WriteAllText($f, (($all.Values | ForEach-Object { $_ }) -join "`n") + "`n", $U8); $r.files += $f
    }
  } catch { $r.error = Mask ([string]$_.Exception.Message); if ($r.error -eq 'NEEDS_LOGIN') { $status = 'NEEDS_LOGIN' } }
  $res += $r; if ($status -eq 'NEEDS_LOGIN') { break }
}
[IO.File]::WriteAllText($SeenP, ($Seen | ConvertTo-Json -Depth 3), $U8); [IO.File]::WriteAllText($CurP, ($Cur | ConvertTo-Json -Depth 3), $U8)
[IO.File]::WriteAllText($CmdLog, (Mask ([IO.File]::ReadAllText($CmdLog, $U8))), $U8)
if ($status -ne 'NEEDS_LOGIN' -and @($res | Where-Object { $_.verified }).Count -eq 0) { $status = 'FAIL' } elseif ($status -eq 'PASS' -and @($res | Where-Object { $_.error }).Count -gt 0) { $status = 'PARTIAL' }
$man = @(Get-ChildItem $Raw -Recurse -File -Filter *.jsonl | Sort-Object FullName | ForEach-Object { (Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower() + '  ' + $_.FullName.Substring($Root.Length).TrimStart('\') })
[IO.File]::WriteAllText((Join-Path $Ev "manifest_$Tag.sha256"), (($man -join "`r`n") + "`r`n"), $U8)
$sum = [ordered]@{ tag = $Tag; status = $status; since = $Since; until = $Until; groups = $res; raw_files = $man.Count }; [IO.File]::WriteAllText((Join-Path $Ev "summary_$Tag.json"), (Mask ($sum | ConvertTo-Json -Depth 6)), $U8)
Write-Output ("STATUS=$status raw_files=" + $man.Count)
if ($status -eq 'NEEDS_LOGIN') { exit 10 } elseif ($status -eq 'FAIL') { exit 2 } else { exit 0 }
