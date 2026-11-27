# Runner PreScript: copy accepted G2_PHYS work copy into G3_PHYS dir (never write old G1/G1_PHYS/G2/G2_PHYS/G3), verify SHA, start loopback MCP host.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys'
$G2P='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys'
$G1P='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
$G1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
$G3='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expSrc='b0f288932903bc92e86982678b711ffafc108e2e4eb6f98e6b447f6c6fc66ece'
New-Item -ItemType Directory -Force "$W\work","$W\qa","$W\logs","$W\out","$W\out\compare" | Out-Null
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
$src="$G2P\work\K2_006A01_greybox_g2_phys.blend"
if (-not (Test-Path $src)) { Write-Output "G2_PHYS_COPY_MISSING $src"; exit 2 }
$srcSha=Get-Sha256 $src
if ($srcSha -ne $expSrc) { Write-Output "G2_PHYS_COPY_SHA_MISMATCH $srcSha"; exit 2 }
if (Test-Path "$G2P\RUNNING.lock") { Write-Output 'G2_PHYS_LOCK_EXISTS_NOT_TOUCHING'; exit 2 }
$ca="$W\work\K2_006A01_greybox_g3_phys.blend"
$cm="$W\work\K2_SCN01_modules_v3e_r9.blend"
# Never write under old G1 / G1_PHYS / G2 / G2_PHYS / G3.
Copy-Item -LiteralPath $src -Destination $ca -Force
$g2pmod="$G2P\work\K2_SCN01_modules_v3e_r9.blend"
if (Test-Path $g2pmod) { Copy-Item -LiteralPath $g2pmod -Destination $cm -Force }
elseif (-not (Test-Path $cm)) { Copy-Item "$M\K2_SCN01_modules_v3e_r9.blend" $cm }
$got=Get-Sha256 $ca
if ($got -ne $expSrc) { Write-Output "G3_PHYS_COPY_SHA_MISMATCH after copy $got"; exit 2 }
$srcAfter=Get-Sha256 $src
if ($srcAfter -ne $expSrc) { Write-Output "G2_PHYS_SRC_MUTATED_DURING_COPY $srcAfter"; exit 2 }
$c18Dest="$W\work\assets\C18"
$c18Cands=@("$G2P\work\assets\C18","$G2P\work\assets\assets\C18")
$c18Src=$null
foreach ($c in $c18Cands) { if (Test-Path $c) { $c18Src=$c; break } }
if (Test-Path "$W\work\assets") { Remove-Item -LiteralPath "$W\work\assets" -Recurse -Force }
New-Item -ItemType Directory -Force "$W\work\assets" | Out-Null
if ($c18Src) {
  Copy-Item -LiteralPath $c18Src -Destination $c18Dest -Recurse -Force
  Write-Output ("C18_COPIED from=" + $c18Src)
} else { Write-Output "C18_MISSING_FROM_G2_PHYS"; exit 2 }
if (-not (Test-Path "$W\work\assets\C18")) { Write-Output "C18_DEST_MISSING"; exit 2 }
$got2=Get-Sha256 $ca
if ($got2 -ne $expSrc) { Write-Output "BLEND_SHA_CHANGED_AFTER_C18 $got2"; exit 2 }
$srcAfter2=Get-Sha256 $src
if ($srcAfter2 -ne $expSrc) { Write-Output "G2_PHYS_SRC_MUTATED_AFTER_C18 $srcAfter2"; exit 2 }
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); mother_assembled=$ma; mother_modules=$mm; g2_phys_src=$src; g2_phys_src_sha=$srcSha; copy_assembled_path=$ca; copy_assembled_sha_at_start=$got2; copy_modules_path=$cm; copy_modules_sha_at_start=$(if(Test-Path $cm){Get-Sha256 $cm}else{$null}); c18_src=$c18Src; g1_untouched=$true; g1_phys_untouched=$true; g2_untouched=$true; g2_phys_untouched=$true; g3_untouched=$true }
[IO.File]::WriteAllText("$W\qa\runner_input_sha.json", ($o|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK G2_PHYS_COPY_OK copy=$got2"
$venv='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv'
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) { Write-Output 'VENV_MISSING'; exit 3 }
& powershell -NoProfile -ExecutionPolicy Bypass -File "$W\_mcp\start_host.ps1"
exit $LASTEXITCODE
