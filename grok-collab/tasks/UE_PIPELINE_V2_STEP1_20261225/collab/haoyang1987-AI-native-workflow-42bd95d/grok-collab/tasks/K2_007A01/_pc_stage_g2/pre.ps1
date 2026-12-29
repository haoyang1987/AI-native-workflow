# Runner PreScript: copy accepted G1 work blend into 007 G2 dir (never write G1 or L2), verify SHA, start loopback MCP host.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'
$G1='C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'
$L2='C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expL2='8bbe03d2dfd6ef33f0db4ccbb3893e9917e5d57b54116817cbc05a819e4df6f2'
$expG1='9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92'
$expFilm='182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b'
$expG1r2='757ff0cc3f11cb6b88f6896dbdbf03254f1750f606ad199c7e4a2c49ea86a403'
New-Item -ItemType Directory -Force "$W\work","$W\qa","$W\logs","$W\out","$W\out\compare" | Out-Null
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }
$l2src="$L2\work\K2_007A01_layout_l2_copy.blend"
$l2sha=Get-Sha256 $l2src
if ($l2sha -ne $expL2) { Write-Output "L2_SRC_SHA_MISMATCH $l2sha"; exit 2 }
$src="$G1\work\K2_007A01_greybox_g1.blend"
if (-not (Test-Path $src)) { Write-Output "G1_BLEND_MISSING $src"; exit 2 }
$srcSha=Get-Sha256 $src
if ($srcSha -ne $expG1) { Write-Output "G1_BLEND_SHA_MISMATCH $srcSha"; exit 2 }
$filmSha=Get-Sha256 "$G1\out\K2_007A01_g1_S01-S04.mp4"
if ($filmSha -ne $expFilm) { Write-Output "G1_FILM_SHA_MISMATCH $filmSha"; exit 2 }
$r2sha=Get-Sha256 "$G1\EXIT_G1_r2.json"
if ($r2sha -ne $expG1r2) { Write-Output "G1_R2_EXIT_SHA_MISMATCH $r2sha"; exit 2 }
$before=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); g1_src=$src; g1_src_sha=$srcSha; g1_film_sha=$filmSha; g1_exit_r2_sha=$r2sha; l2_src=$l2src; l2_src_sha=$l2sha }
[IO.File]::WriteAllText("$W\qa\g1_copy_sha_before.json", ($before|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
$ca="$W\work\K2_007A01_greybox_g2.blend"
$cm="$W\work\K2_SCN01_modules_v3e_r9.blend"
Copy-Item -LiteralPath $src -Destination $ca -Force
$g1mod="$G1\work\K2_SCN01_modules_v3e_r9.blend"
if (Test-Path $g1mod) { Copy-Item -LiteralPath $g1mod -Destination $cm -Force }
elseif (Test-Path "$L2\work\K2_SCN01_modules_v3e_r9.blend") { Copy-Item "$L2\work\K2_SCN01_modules_v3e_r9.blend" $cm -Force }
elseif (-not (Test-Path $cm)) { Copy-Item "$M\K2_SCN01_modules_v3e_r9.blend" $cm }
$got=Get-Sha256 $ca
if ($got -ne $expG1) { Write-Output "G2_COPY_SHA_MISMATCH after copy $got"; exit 2 }
$c18Dest="$W\work\assets\C18"
$c18Cands=@("$G1\work\assets\C18","$G1\work\assets\assets\C18","$L2\work\assets\C18")
$c18Src=$null
foreach ($c in $c18Cands) { if (Test-Path $c) { $c18Src=$c; break } }
if (Test-Path "$W\work\assets") { Remove-Item -LiteralPath "$W\work\assets" -Recurse -Force }
New-Item -ItemType Directory -Force "$W\work\assets" | Out-Null
if ($c18Src) {
  Copy-Item -LiteralPath $c18Src -Destination $c18Dest -Recurse -Force
  Write-Output ("C18_COPIED from=" + $c18Src)
} else { Write-Output "WARN_C18_NOT_COPIED" }
$afterCopy=Get-Sha256 $ca
if ($afterCopy -ne $expG1) { Write-Output "BLEND_SHA_CHANGED_AFTER_C18 $afterCopy"; exit 2 }
# G1 tree must still be untouched after we only read/copied from it.
$g1now=Get-Sha256 $src; $filmnow=Get-Sha256 "$G1\out\K2_007A01_g1_S01-S04.mp4"; $r2now=Get-Sha256 "$G1\EXIT_G1_r2.json"
if ($g1now -ne $expG1 -or $filmnow -ne $expFilm -or $r2now -ne $expG1r2) { Write-Output "G1_TREE_MUTATED blend=$g1now film=$filmnow r2=$r2now"; exit 2 }
$l2now=Get-Sha256 $l2src
if ($l2now -ne $expL2) { Write-Output "L2_TREE_MUTATED $l2now"; exit 2 }
$o=[ordered]@{ checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz'); mother_assembled=$ma; mother_modules=$mm; g1_src=$src; g1_src_sha=$srcSha; copy_assembled_path=$ca; copy_assembled_sha_at_start=$got; copy_modules_path=$cm; copy_modules_sha_at_start=$(if(Test-Path $cm){(Get-Sha256 $cm)}else{'MISSING'}); g1_untouched=$true; l2_untouched=$true }
[IO.File]::WriteAllText("$W\qa\runner_input_sha.json", ($o|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
$before.copy_path=$ca; $before.copy_sha_at_start=$got
[IO.File]::WriteAllText("$W\qa\g1_copy_sha_before.json", ($before|ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK G1_COPY_OK L2_OK copy=$got"
$venv='C:\Users\Administrator\k2_scn01\mcp_pilot_r1\_mcp\venv'
if (-not (Test-Path "$venv\Scripts\mcp-for-blender.exe")) { Write-Output 'VENV_MISSING'; exit 3 }
& powershell -NoProfile -ExecutionPolicy Bypass -File "$W\_mcp\start_host.ps1"
exit $LASTEXITCODE
