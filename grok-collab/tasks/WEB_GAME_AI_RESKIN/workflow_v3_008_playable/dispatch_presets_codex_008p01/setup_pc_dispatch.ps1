$ErrorActionPreference = "Stop"
$src = "C:\Users\Administrator\k2_008p01\dispatch"
$dst = "C:\Users\Administrator\k2_008p01\dispatch_presets"
New-Item -ItemType Directory -Force -Path $dst, "$dst\logs", "$dst\evidence", "$dst\materials", "$dst\_rules", "$dst\Staging" | Out-Null
Copy-Item -Force "$src\run_codex_impl.ps1" "$dst\run_codex_presets.ps1"
Copy-Item -Force "$src\validate_exit.ps1" "$dst\validate_exit.ps1"
$r = [IO.File]::ReadAllText("$dst\run_codex_presets.ps1")
$old = "f97a01c038caee91d89f2ba3be7a4284d8e2cd0e"
$new = "dbdf988bab2689434712e36fb5f191f524a15bff"
if ($r.IndexOf($old) -lt 0) { throw "old baseline string missing in runner" }
$r2 = $r.Replace($old, $new)
$r2 = $r2.Replace("C:\Users\Administrator\k2_008p01\dispatch'", "C:\Users\Administrator\k2_008p01\dispatch_presets'")
[IO.File]::WriteAllText("$dst\run_codex_presets.ps1", $r2, (New-Object Text.UTF8Encoding $false))
if (Test-Path "$src\Staging\K2_008P01_v1.0.0.html") {
  Copy-Item -Force "$src\Staging\K2_008P01_v1.0.0.html" "$dst\Staging\K2_008P01_v1.0.0.html"
}
if (Test-Path "$dst\RUNNING.lock") { throw "unexpected lock in new dispatch_presets" }
if (Test-Path "$src\RUNNING.lock") { throw "old dispatch still locked" }
Write-Output "dispatch_presets ready"
Get-ChildItem $dst | ForEach-Object { Write-Output $_.Name }
Select-String -Path "$dst\run_codex_presets.ps1" -Pattern "dbdf988|f97a01c|dispatch_presets" | ForEach-Object { $_.Line.Trim() }
