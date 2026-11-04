# Background waiter: every 10 min check PC is free, then start chain_mcp.bat once and exit.
# Free = PID 133152 gone + no live Inc-B/K2 RUNNING.lock (heartbeat <= 90 min) + no blender process.
param([int]$WaitPid=133152,[int]$IntervalSec=600,[int]$StaleMin=90,[int]$MaxHours=24)
$W='C:\Users\Administrator\k2_scn01\mcp_pilot_r1'
$log="$W\logs\waiter.log"; $wl="$W\_runner\waiter.lock"
function Now { (Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz') }
function Say($m){ Add-Content -Path $log -Value ("[{0}] {1}" -f (Now),$m) -Encoding UTF8 }
if (Test-Path $wl) {
  try { $o = Get-Content $wl -Raw | ConvertFrom-Json; if (Get-Process -Id $o.pid -ErrorAction SilentlyContinue) { Say "DUPLICATE: waiter pid $($o.pid) alive, I ($PID) exit"; exit 1 } } catch {}
  Say "stale waiter.lock replaced"
}
[IO.File]::WriteAllText($wl, (@{pid=$PID; started=(Now); wait_pid=$WaitPid; interval_sec=$IntervalSec} | ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Say "WAITER_START pid=$PID wait_pid=$WaitPid interval=${IntervalSec}s stale=${StaleMin}min"
$deadline=(Get-Date).AddHours($MaxHours)
try {
  while ((Get-Date) -lt $deadline) {
    $reasons=@()
    if (Get-Process -Id $WaitPid -ErrorAction SilentlyContinue) { $reasons += "pid $WaitPid alive" }
    $locks = Get-ChildItem C:\Users\Administrator -Recurse -Depth 4 -Filter RUNNING.lock -ErrorAction SilentlyContinue | ? { $_.FullName -notlike "$W*" }
    foreach ($l in $locks) {
      $hb = $l.LastWriteTime
      try { $j = Get-Content $l.FullName -Raw | ConvertFrom-Json; if ($j.heartbeat) { $hb = [DateTimeOffset]::Parse($j.heartbeat).LocalDateTime } } catch {}
      $age = ((Get-Date) - $hb).TotalMinutes
      if ($age -le $StaleMin) { $reasons += ("lock {0} hb {1:N0}min" -f $l.FullName,$age) } else { Say ("ignore stale lock {0} hb {1:N0}min" -f $l.FullName,$age) }
    }
    $b = Get-Process blender -ErrorAction SilentlyContinue
    if ($b) { $reasons += "blender pid " + (($b | % Id) -join ',') }
    if ($reasons.Count -eq 0) {
      if (Test-Path "$W\RUNNING.lock") { Say "pilot RUNNING.lock already exists -> not starting, exit"; break }
      Say "FREE -> start chain_mcp.bat"
      Start-Process -FilePath cmd.exe -ArgumentList '/c','start','""','/min',"$W\_runner\chain_mcp.bat" -WorkingDirectory $W -WindowStyle Hidden
      Say "CHAIN_STARTED; waiter exit"
      break
    }
    Say ("BUSY: " + ($reasons -join ' | '))
    Start-Sleep -Seconds $IntervalSec
  }
  if ((Get-Date) -ge $deadline) { Say "TIMEOUT ${MaxHours}h, chain NOT started" }
} finally {
  Remove-Item $wl -ErrorAction SilentlyContinue
  Say "WAITER_END pid=$PID"
}
