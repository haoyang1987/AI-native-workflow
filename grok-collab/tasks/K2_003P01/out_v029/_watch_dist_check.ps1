Write-Output "===DIST_LIST==="
$eng = "C:\Users\Admin\playable_k2\k2b_v0_2_9"
if (Test-Path (Join-Path $eng "dist")) {
  Get-ChildItem (Join-Path $eng "dist") -Recurse -File | Select-Object -First 30 FullName, Length | ForEach-Object {
    Write-Output ("{0} len={1}" -f $_.FullName, $_.Length)
  }
} else {
  Write-Output "dist_dir_MISSING"
}
Write-Output "===FIND_HTML==="
Get-ChildItem $eng -Recurse -Filter "*.html" -File -ErrorAction SilentlyContinue | Where-Object { $_.FullName -match "dist|v0\.2\.9|index" } | Select-Object -First 20 FullName, Length | ForEach-Object {
  Write-Output ("{0} len={1}" -f $_.FullName, $_.Length)
}
Write-Output "===LOCK_AGAIN==="
Get-Content "C:\Users\Admin\Documents\Codex\k2b_v0_2_9\RUNNING.lock" -Encoding utf8
Write-Output "===EXIT_AGAIN==="
if (Test-Path "C:\Users\Admin\Documents\Codex\k2b_v0_2_9\EXIT_k2b029.flag") {
  Get-Content "C:\Users\Admin\Documents\Codex\k2b_v0_2_9\EXIT_k2b029.flag" -Encoding utf8
} else { Write-Output "NO_EXIT" }
