# ASCII-only shared read of err.log (UTF-8 BOM for PS 5.1)
$ErrorActionPreference = 'Continue'
$ERR = 'C:\Users\Administrator\echo_s5d_a2_r2\runner\logs\codex_echo_S5d_A2_r3.err.log'
$PROMPT = 'C:\Users\Administrator\echo_s5d_a2_r2\runner\prompt_S5d_A2_r3.md'
function ReadShared([string]$p) {
  if (-not (Test-Path $p)) { return ,([byte[]]@()) }
  $fs = New-Object IO.FileStream($p, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite)
  try {
    $bytes = New-Object byte[] $fs.Length
    $n = $fs.Read($bytes, 0, $bytes.Length)
    if ($n -lt $bytes.Length) { [Array]::Resize([ref]$bytes, $n) }
    return ,$bytes
  } finally { $fs.Close() }
}
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
$bytes = ReadShared $ERR
Write-Output ('ERR_BYTES=' + $bytes.Length)
$utf8strict = New-Object Text.UTF8Encoding $false, $true
$dec_ok = 'OK'
$fffd = $false
$txt = ''
try { $txt = $utf8strict.GetString($bytes) } catch { $dec_ok = 'FAIL_STRICT'; $fffd = $true; $txt = [Text.Encoding]::UTF8.GetString($bytes) }
if ($txt.ToCharArray() -contains [char]0xFFFD) { $fffd = $true; if ($dec_ok -eq 'OK') { $dec_ok = 'HAS_U+FFFD' } }
Write-Output ('ERR_UTF8_STRICT=' + $dec_ok + ' has_fffd=' + $fffd)
$mm = [regex]::Match($txt, '(?m)^model:\s*(\S+)')
$me = [regex]::Match($txt, '(?m)^reasoning effort:\s*(\S+)')
$sid = [regex]::Match($txt, '(?m)^session id:\s*(\S+)')
Write-Output ('ERR_MODEL=' + $mm.Groups[1].Value)
Write-Output ('ERR_EFFORT=' + $me.Groups[1].Value)
Write-Output ('ERR_SESSION=' + $sid.Groups[1].Value)
$prompt = [IO.File]::ReadAllText($PROMPT, (New-Object Text.UTF8Encoding $false))
$anchors = @(
  'bfe1ee76e7c7b439487dda77687ca064bac0c28ad3b13e5939d30747d7577a1e',
  'cd4fe06beb083a9787c60d6c77cb3268e0b41c89df57753b84c5b4479e9d0123',
  'dc5f309eb3203fe3dcef2c952393e9f7ffafcce09f7b93128ba30e2449195496',
  '01a1cbab-b740-7350-9336-88f591be1077',
  '01a1cb6c-a6f2-7352-aed8-b1f4f64787e3',
  'gate_s5d_a2_r3.py',
  'start=0',
  '25'
)
$missing = @()
foreach ($a in $anchors) { if ($txt.IndexOf($a) -lt 0) { $missing += $a } }
if ($missing.Count -gt 0) { Write-Output ('PROMPT_ANCHORS_MISSING=' + ($missing -join ',')) } else { Write-Output 'PROMPT_ANCHORS_MISSING=none' }
if ($txt.Contains($prompt)) { Write-Output 'PROMPT_FULL_TEXT_IN_ERR=YES' } else { Write-Output 'PROMPT_FULL_TEXT_IN_ERR=NO' }
Write-Output '=== ERR HEAD 80 ==='
($txt -split "`r?`n") | Select-Object -First 80
Write-Output '=== EXIT EXISTS ==='
$flag = 'C:\Users\Administrator\echo_s5d_a2_r2\runner\EXIT_runner_echo_S5d_A2_r3.flag'
$ex = 'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\EXIT_S5d_A2.json'
Write-Output ($flag + ' exists=' + (Test-Path $flag))
Write-Output ($ex + ' exists=' + (Test-Path $ex) + ' sha=' + (ShaOf $ex))
Write-Output ('R2_ZIP=' + (ShaOf 'C:\Users\Administrator\echo_s5d_a2_r2\box_sync_echo_S5d_A2_r2.zip'))
Write-Output ('A1_ZIP=' + (ShaOf 'C:\Users\Administrator\echo_s5d_a1\box_sync_echo_S5d_A1.zip'))
Write-Output ('A1_EXIT=' + (ShaOf 'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\EXIT_S5d_A1.json'))
Write-Output ('A1_STATUS=' + (ShaOf 'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\STATUS_ECHO_MERGE_S5d_A1.md'))
Write-Output ('R1_ZIP=' + (ShaOf 'C:\Users\Administrator\echo_s5d_a2\box_sync_echo_S5d_A2.zip'))
Write-Output ('R2_FLAG=' + (ShaOf 'C:\Users\Administrator\echo_s5d_a2_r2\runner\EXIT_runner_echo_S5d_A2_r2.flag'))
Write-Output ('R2_EXIT_BAK=' + (ShaOf 'C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\EXIT_S5d_A2.json.bak_a2_r2_fail_20261112_r3start'))
Write-Output 'READ_ERR_DONE'
