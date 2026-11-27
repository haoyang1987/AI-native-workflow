# Runner PreScript: copy L2 work copy into 007 G1 dir (never write L2), verify SHA, start loopback MCP host.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$G3='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3'
$G2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
$G1src='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expL2='8bbe03d2dfd6ef33f0db4ccbb3893e9917e5d57b54116817cbc05a819e4df6f2'
New-Item -ItemType Directory -Force "$W\work","$W\qa","$W\logs","$W\out","$W\out\compare" | Out-Null
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
$src="$L2\work\K2_007A01_layout_l2_copy.blend"
if (-not (Test-Path $src)) { Write-Output "L2_COPY_MISSING $src"; exit 2 }
$srcSha=Get-Sha256 $src
if ($srcSha -ne $expL2) { Write-Output "L2_COPY_SHA_MISMATCH $srcSha"; exit 2 }
# Record source SHA before any copy/edit.
$before=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); l2_src=$src; l2_src_sha=$srcSha }
[IO.File]::WriteAllText("$W\qa\l2_copy_sha_before.json", ($before|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
$ca="$W\work\K2_007A01_greybox_g1.blend"
$cm="$W\work\K2_SCN01_modules_v3e_r9.blend"
# Never write under L2.
Copy-Item -LiteralPath $src -Destination $ca -Force
$l2mod="$L2\work\K2_SCN01_modules_v3e_r9.blend"
if (Test-Path $l2mod) { Copy-Item -LiteralPath $l2mod -Destination $cm -Force }
elseif (Test-Path "$G3\work\K2_SCN01_modules_v3e_r9.blend") { Copy-Item "$G3\work\K2_SCN01_modules_v3e_r9.blend" $cm -Force }
elseif (-not (Test-Path $cm)) { Copy-Item "$M\K2_SCN01_modules_v3e_r9.blend" $cm }
$got=Get-Sha256 $ca
if ($got -ne $expL2) { Write-Output "G1_COPY_SHA_MISMATCH after copy $got"; exit 2 }
# Optional C18 library for this session to inspect (never write back to L2 or 006 trees). Flatten if nested.
$c18Dest="$W\work\assets\C18"
$c18Cands=@("$L2\work\assets\C18","$G3\work\assets\C18","$G3\work\assets\assets\C18","$G2\work\assets\C18","$G2\work\assets\assets\C18","$G1src\work\assets\C18")
$c18Src=$null
foreach ($c in $c18Cands) { if (Test-Path $c) { $c18Src=$c; break } }
if (Test-Path "$W\work\assets") { Remove-Item -LiteralPath "$W\work\assets" -Recurse -Force }
New-Item -ItemType Directory -Force "$W\work\assets" | Out-Null
if ($c18Src) {
  Copy-Item -LiteralPath $c18Src -Destination $c18Dest -Recurse -Force
  Write-Output ("C18_COPIED from=" + $c18Src)
} else { Write-Output "WARN_C18_NOT_COPIED" }
$afterCopy=Get-Sha256 $ca
if ($afterCopy -ne $expL2) { Write-Output "BLEND_SHA_CHANGED_AFTER_C18 $afterCopy"; exit 2 }
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); mother_assembled=$ma; mother_modules=$mm; l2_src=$src; l2_src_sha=$srcSha; copy_assembled_path=$ca; copy_assembled_sha_at_start=$got; copy_modules_path=$cm; copy_modules_sha_at_start=$(if(Test-Path $cm){(Get-Sha256 $cm)}else{'MISSING'}); l2_untouched=$true }
[IO.File]::WriteAllText("$W\qa\runner_input_sha.json", ($o|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
# Refresh l2_copy_sha_before to also record the verified copy sha (source unchanged).
$before.copy_path=$ca; $before.copy_sha_at_start=$got
[IO.File]::WriteAllText("$W\qa\l2_copy_sha_before.json", ($before|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK L2_COPY_OK copy=$got"
$venv='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv'
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) { Write-Output 'VENV_MISSING'; exit 3 }
& powershell -NoProfile -ExecutionPolicy Bypass -File "$W\_mcp\start_host.ps1"
exit $LASTEXITCODE
