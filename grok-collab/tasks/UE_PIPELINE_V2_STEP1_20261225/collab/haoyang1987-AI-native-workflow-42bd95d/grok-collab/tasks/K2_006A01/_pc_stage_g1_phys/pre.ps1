# Runner PreScript: copy accepted G1 work copy into G1_PHYS dir (never write old G1/G2/G3), verify SHA, start loopback MCP host.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys'
$G1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
$G3='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expG1='c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3'
New-Item -ItemType Directory -Force "$W\work","$W\qa","$W\logs","$W\out","$W\out\compare" | Out-Null
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
$src="$G1\work\K2_006A01_greybox_g1.blend"
if (-not (Test-Path $src)) { Write-Output "G1_COPY_MISSING $src"; exit 2 }
$srcSha=Get-Sha256 $src
if ($srcSha -ne $expG1) { Write-Output "G1_COPY_SHA_MISMATCH $srcSha"; exit 2 }
$ca="$W\work\K2_006A01_greybox_g1_phys.blend"
$cm="$W\work\K2_SCN01_modules_v3e_r9.blend"
# Never write under old G1/G2/G3.
Copy-Item -LiteralPath $src -Destination $ca -Force
$g1mod="$G1\work\K2_SCN01_modules_v3e_r9.blend"
if (Test-Path $g1mod) { Copy-Item -LiteralPath $g1mod -Destination $cm -Force }
elseif (-not (Test-Path $cm)) { Copy-Item "$M\K2_SCN01_modules_v3e_r9.blend" $cm }
$got=Get-Sha256 $ca
if ($got -ne $expG1) { Write-Output "PHYS_COPY_SHA_MISMATCH after copy $got"; exit 2 }
$c18Dest="$W\work\assets\C18"
$c18Cands=@("$G1\work\assets\C18","$G1\work\assets\assets\C18","$G3\work\assets\C18","$G2\work\assets\C18","$G2\work\assets\assets\C18")
$c18Src=$null
foreach ($c in $c18Cands) { if (Test-Path $c) { $c18Src=$c; break } }
if (Test-Path "$W\work\assets") { Remove-Item -LiteralPath "$W\work\assets" -Recurse -Force }
New-Item -ItemType Directory -Force "$W\work\assets" | Out-Null
if ($c18Src) {
  Copy-Item -LiteralPath $c18Src -Destination $c18Dest -Recurse -Force
  Write-Output ("C18_COPIED from=" + $c18Src)
} else { Write-Output "WARN_C18_NOT_COPIED" }
if (-not (Test-Path "$W\work\assets\C18")) { Write-Output "WARN_C18_DEST_MISSING" }
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); mother_assembled=$ma; mother_modules=$mm; g1_src=$src; g1_src_sha=$srcSha; copy_assembled_path=$ca; copy_assembled_sha_at_start=$got; copy_modules_path=$cm; copy_modules_sha_at_start=(Get-Sha256 $cm); g1_untouched=$true; g2_untouched=$true; g3_untouched=$true }
[IO.File]::WriteAllText("$W\qa\runner_input_sha.json", ($o|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK G1_COPY_OK copy=$got"
$venv='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv'
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) { Write-Output 'VENV_MISSING'; exit 3 }
& powershell -NoProfile -ExecutionPolicy Bypass -File "$W\_mcp\start_host.ps1"
exit $LASTEXITCODE
