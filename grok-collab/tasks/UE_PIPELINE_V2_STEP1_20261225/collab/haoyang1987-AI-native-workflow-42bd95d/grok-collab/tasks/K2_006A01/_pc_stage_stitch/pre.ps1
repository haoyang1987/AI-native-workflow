# STITCH PreScript: copy verified G1/G2/G3 mp4s into W\ref, check mother. No Blender, no MCP.
$ErrorActionPreference='Continue'
$W='C:\Users\Administrator\k2_replica\K2_006A01_stitch'
$G1='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1'
$G2='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2'
$G3='C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3'
$M='C:\Users\Administrator\k2_scn01\v3e_r9_build'
$expA='9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'
$expM='17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399'
$expG1='045c162b59936ea0d7e3dc4c4cc1b2c68d22147675232b0bca62fd68ac0df7c7'
$expG2='1b8ad5b70aad47d21e104c292d07461db89392d15869214ab0391c46a27323cb'
$expG3='fbf5f9fdfa4264e39f94048e7efb1d2246937e208c8f028e46053ed61b947afd'
$expRef='42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671'
New-Item -ItemType Directory -Force "$W\ref","$W\qa","$W\logs","$W\out" | Out-Null
function Get-Sha256($f){ (Get-FileHash $f -Algorithm SHA256).Hash.ToLower() }
$ma=Get-Sha256 "$M\K2_SCN01_assembled_v3e_r9.blend"; $mm=Get-Sha256 "$M\K2_SCN01_modules_v3e_r9.blend"
if ($ma -ne $expA -or $mm -ne $expM) { Write-Output "MOTHER_SHA_MISMATCH a=$ma m=$mm"; exit 2 }

function Copy-Verified([string[]]$cands, [string]$dest, [string]$exp, [string]$label) {
  foreach ($c in $cands) {
    if (Test-Path -LiteralPath $c) {
      $s=Get-Sha256 $c
      if ($s -eq $exp) {
        Copy-Item -LiteralPath $c -Destination $dest -Force
        $g=Get-Sha256 $dest
        if ($g -ne $exp) { Write-Output "COPY_SHA_MISMATCH $label $g"; exit 2 }
        Write-Output ("SRC_OK $label from=$c sha=$g")
        return $c
      } else { Write-Output ("SRC_SHA_SKIP $label $c $s") }
    }
  }
  Write-Output ("SRC_MISSING $label tried=" + ($cands -join ' | ')); exit 2
}

$p1=Copy-Verified @("$G1\out\K2_006A01_g1_L7.mp4","$G1\K2_006A01_g1_L7.mp4") "$W\ref\K2_006A01_g1_L7.mp4" $expG1 'G1'
$p2=Copy-Verified @("$G2\out\K2_006A01_g2_L10.mp4") "$W\ref\K2_006A01_g2_L10.mp4" $expG2 'G2'
$p3=Copy-Verified @("$G3\out\K2_006A01_g3_L11.mp4") "$W\ref\K2_006A01_g3_L11.mp4" $expG3 'G3'
Copy-Verified @("$G3\ref\1614_3588154883786494088.mp4","$G2\ref\1614_3588154883786494088.mp4") "$W\ref\1614_3588154883786494088.mp4" $expRef 'REF006' | Out-Null

# Confirm G1/G2/G3 trees were not written (source sha still locked).
$o=[ordered]@{
  checked=(Get-Date).ToString('yyyy-MM-ddTHH:mm:sszzz')
  mother_assembled=$ma; mother_modules=$mm
  g1_src=$p1; g1_sha=$expG1
  g2_src=$p2; g2_sha=$expG2
  g3_src=$p3; g3_sha=$expG3
  copies=@{
    g1=(Get-Sha256 "$W\ref\K2_006A01_g1_L7.mp4")
    g2=(Get-Sha256 "$W\ref\K2_006A01_g2_L10.mp4")
    g3=(Get-Sha256 "$W\ref\K2_006A01_g3_L11.mp4")
  }
}
[IO.File]::WriteAllText("$W\qa\runner_input_sha.json", ($o|ConvertTo-Json -Depth 5), (New-Object Text.UTF8Encoding $false))
Write-Output "MOTHER_OK SRC_COPIES_OK"
exit 0
