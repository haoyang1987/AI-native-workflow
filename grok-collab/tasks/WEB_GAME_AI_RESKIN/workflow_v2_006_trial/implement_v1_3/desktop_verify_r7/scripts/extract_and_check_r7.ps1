$ErrorActionPreference = 'Stop'
$dest = 'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\scripts_r7'
$zip = Join-Path $dest 'scripts_r7_bundle.zip'
Add-Type -AssemblyName System.IO.Compression.FileSystem
$archive = [System.IO.Compression.ZipFile]::OpenRead($zip)
foreach ($entry in $archive.Entries) {
  if (-not $entry.Name) { continue }
  $out = Join-Path $dest $entry.Name
  $inStream = $entry.Open()
  $outStream = [System.IO.File]::Open($out, [System.IO.FileMode]::Create)
  $inStream.CopyTo($outStream)
  $outStream.Close()
  $inStream.Close()
  Write-Host ('extracted ' + $entry.Name + ' len=' + (Get-Item -LiteralPath $out).Length)
}
$archive.Dispose()
$files = @('idle_check_r7.ps1','serve_tmp_r7.ps1','record_frames_r7.ps1','start_r7.ps1','play_r7.ps1','closeout_r7.ps1','pack_r7.ps1','cdp_r7.ps1','cdp_hook.js','cdp_snapshot.js','cdp_geometry.js')
foreach ($f in $files) {
  $p = Join-Path $dest $f
  $errs = $null
  $tok = $null
  [void][System.Management.Automation.Language.Parser]::ParseFile($p, [ref]$tok, [ref]$errs)
  if ($errs -and $errs.Count -gt 0) {
    Write-Host ('SYNTAX_FAIL ' + $f)
    foreach ($e in $errs) { Write-Host ($e.ToString()) }
  } else {
    Write-Host ('SYNTAX_OK ' + $f)
  }
}
