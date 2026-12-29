$ErrorActionPreference = 'Continue'
$base = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify'
$cap = Join-Path $base 'capture_r8'
$out = Join-Path $cap 'inventory_r8.txt'
$sb = New-Object System.Text.StringBuilder
[void]$sb.AppendLine('=== chrome ===')
Get-Process chrome -ErrorAction SilentlyContinue | ForEach-Object {
  [void]$sb.AppendLine(('chrome pid=' + $_.Id + ' title=' + $_.MainWindowTitle))
}
[void]$sb.AppendLine('=== grok ===')
Get-Process 'Grok Bot' -ErrorAction SilentlyContinue | ForEach-Object {
  [void]$sb.AppendLine(('grok pid=' + $_.Id + ' title=' + $_.MainWindowTitle))
}
[void]$sb.AppendLine('=== capture files ===')
Get-ChildItem -LiteralPath $cap -File | Sort-Object Name | ForEach-Object {
  [void]$sb.AppendLine(('{0}`t{1}' -f $_.Length, $_.Name))
}
$frames = Join-Path $cap 'frames_run2'
$fs = @(Get-ChildItem -LiteralPath $frames -File -Filter 'frame_*.jpg' | Sort-Object Name)
$sum = ($fs | Measure-Object Length -Sum).Sum
[void]$sb.AppendLine('=== frames_run2 ===')
[void]$sb.AppendLine(('count=' + $fs.Count))
[void]$sb.AppendLine(('bytes=' + $sum))
if ($fs.Count -gt 0) {
  [void]$sb.AppendLine(('first=' + $fs[0].Name + ' len=' + $fs[0].Length))
  [void]$sb.AppendLine(('last=' + $fs[-1].Name + ' len=' + $fs[-1].Length))
}
# sample frame size
[void]$sb.AppendLine('=== folders ===')
Get-ChildItem -LiteralPath $base -Directory | ForEach-Object {
  [void]$sb.AppendLine($_.Name)
}
$text = $sb.ToString()
[System.IO.File]::WriteAllText($out, $text, [System.Text.Encoding]::UTF8)
Write-Host $text
