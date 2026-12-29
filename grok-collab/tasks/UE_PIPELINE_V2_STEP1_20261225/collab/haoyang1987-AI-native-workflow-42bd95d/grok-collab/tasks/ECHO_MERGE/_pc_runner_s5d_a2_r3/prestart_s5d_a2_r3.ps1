# S5d A2 r3 prestart (ASCII). Reuse echo_s5d_a2_r2 tree. Backup r2 FAIL flags. Do not unpack/rebuild.
# Do NOT touch echo_s5d_a1 / echo_s5d_a2 / echo_s5c / materials_purchased. Do not kill G2/Blender/MCP.
$SEG = 'C:\Users\Administrator\echo_s5d_a2_r2'; $RD = "$SEG\runner"; $LD = "$RD\logs"
$PY = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$EXE = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$A1 = 'C:\Users\Administrator\echo_s5d_a1'
$R1 = 'C:\Users\Administrator\echo_s5d_a2'
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
function F([string]$w) { Write-Output "PRESTART_FAIL $w"; exit 1 }
function BakR2([string]$src, [string]$dest) {
  if (-not (Test-Path -LiteralPath $src)) { F ("missing_bak_src_" + $src) }
  if (Test-Path -LiteralPath $dest) {
    if ((ShaOf $dest) -eq (ShaOf $src)) { Write-Output ("BAK_ALREADY " + $dest); return }
    F ("bak_exists_sha_mismatch_" + $dest)
  }
  Copy-Item -LiteralPath $src -Destination $dest
  if ((ShaOf $dest) -ne (ShaOf $src)) { F ("bak_sha_mismatch_" + $dest) }
  Write-Output ("BAK_OK " + $dest + " " + (ShaOf $dest))
}
New-Item -ItemType Directory -Force $LD, "$SEG\out_S5d\shots", "$SEG\out_S5d\src" | Out-Null
if (-not (Test-Path $SEG)) { F 'missing_seg' }
if (Test-Path "$SEG\RUNNING_S5d.lock") { $lk = Get-Content "$SEG\RUNNING_S5d.lock" -Raw; if ($lk -match '(?m)^pid=(\d+)') { if (Get-Process -Id $matches[1] -ErrorAction SilentlyContinue) { F "lock_live_pid_$($matches[1])" } }; Write-Output 'PC_LOCK_STALE' } else { Write-Output 'NO_PC_LOCK_S5d' }
$live = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -match 'run_s5d_a2(_r2|_r3)?\.ps1' }
if ($live) { F 's5d_a2_proc_alive' }; Write-Output 'NO_S5d_A2_PROCS'
$codexLive = Get-CimInstance Win32_Process -Filter "Name='codex.exe'" | Where-Object { $_.CommandLine -match 'echo_s5d_a2|prompt_S5d_A2|run_s5d_a2' }
if ($codexLive) { F 's5d_codex_alive' }; Write-Output 'NO_S5d_CODEX_PROCS'
if ($SEG -notlike '*\echo_s5d_a2_r2') { F 'refuses_wrong_echo_path' }
# Backup r2 FAIL artifacts (copy, do not move; never touch r2 zip).
$stamp = '20261112_r3start'
BakR2 "$SEG\out_S5d\EXIT_S5d_A2.json" "$SEG\out_S5d\EXIT_S5d_A2.json.bak_a2_r2_fail_$stamp"
BakR2 "$SEG\out_S5d\STATUS_ECHO_MERGE_S5d_A2.md" "$SEG\out_S5d\STATUS_ECHO_MERGE_S5d_A2.md.bak_a2_r2_fail_$stamp"
BakR2 "$SEG\runner\EXIT_runner_echo_S5d_A2_r2.flag" "$SEG\runner\EXIT_runner_echo_S5d_A2_r2.flag.bak_a2_r2_fail_$stamp"
BakR2 "$SEG\runner\logs\gate_full_echo_S5d_A2_r2.log" "$SEG\runner\logs\gate_full_echo_S5d_A2_r2.log.bak_a2_r2_fail_$stamp"
if ((ShaOf "$SEG\out_S5d\EXIT_S5d_A2.json") -ne '6ab12f113183d61416e9115d2419d0fb2c76513a75f89957d47654c2a9452b8b') { F 'exit_a2_r2_sha_before_edit' }
if ((ShaOf "$SEG\out_S5d\STATUS_ECHO_MERGE_S5d_A2.md") -ne 'dbb72c8502b5ae038ce7e315dc772e4a47368ee988e3515d8e844c71c46d8b15') { F 'status_a2_r2_sha_before_edit' }
if ((ShaOf "$SEG\runner\EXIT_runner_echo_S5d_A2_r2.flag") -ne '63b30627a1dc45afac80a10ee381a8a4b051169cb2b4b166a53f33a4b57d7a8f') { F 'runner_flag_r2_sha' }
if ((ShaOf "$SEG\runner\logs\gate_full_echo_S5d_A2_r2.log") -ne '920d5592e0b1f8c039d4f2f02d90cb28021d57f0f07b77b6e5d80a904b77a921') { F 'gate_log_r2_sha' }
if ((ShaOf "$SEG\box_sync_echo_S5d_A2_r2.zip") -ne '6ec5fa3cac5996c88679d38c2e58ee69e17f69905edd99388802378de3099d09') { F 'r2_zip_changed' }; Write-Output 'R2_ZIP_UNCHANGED 6ec5fa3c'
# Briefs
if ((ShaOf "$SEG\in\BRIEF_S5d_TOPICS_DEPLOY.md") -ne 'cd4fe06beb083a9787c60d6c77cb3268e0b41c89df57753b84c5b4479e9d0123') { F 'brief_sha' }; Write-Output 'BRIEF_OK cd4fe06b'
if ((ShaOf "$SEG\in\BRIEF_S5d_A2_r2.md") -ne 'dc5f309eb3203fe3dcef2c952393e9f7ffafcce09f7b93128ba30e2449195496') { F 'brief_r2_sha' }; Write-Output 'BRIEF_R2_OK dc5f309e'
if ((ShaOf "$SEG\in\BRIEF_S5d_A2_r3.md") -ne 'bfe1ee76e7c7b439487dda77687ca064bac0c28ad3b13e5939d30747d7577a1e') { F 'brief_r3_sha' }; Write-Output 'BRIEF_R3_OK bfe1ee76'
if ((ShaOf "$SEG\in\EXIT_S5d_A1.json") -ne 'c0222b87ac9bfff2931c07953faad02b1c923bc65256c980cf179304e225fe62') { F 'exit_a1_sha' }; Write-Output 'EXIT_A1_OK c0222b87'
if ((ShaOf "$SEG\out_S5d\EXIT_S5d_A1.json") -ne 'c0222b87ac9bfff2931c07953faad02b1c923bc65256c980cf179304e225fe62') { F 'exit_a1_out_sha' }
if ((ShaOf "$SEG\in\STATUS_ECHO_MERGE_S5d_A1.md") -ne '7a04219eff2dbb2ac9df7e226b6f801d4891f70f4c7971eaaa2e4f571b05d33c') { F 'status_a1_sha' }; Write-Output 'STATUS_A1_OK 7a04219e'
if ((ShaOf "$SEG\out_S5d\STATUS_ECHO_MERGE_S5d_A1.md") -ne '7a04219eff2dbb2ac9df7e226b6f801d4891f70f4c7971eaaa2e4f571b05d33c') { F 'status_a1_out_sha' }
if ((ShaOf "$SEG\work\out_S5b_3\out\s4c_words.json") -ne '4782c32523ba0df2fc65ab0e79828b9456bca149abb07921b7de45076aac3107') { F 's4c_words_sha' }; Write-Output 'WORDS_OK 4782c325'
if ((ShaOf "$SEG\work\out_S5b_3\out\s4c_topics_taxonomy.json") -ne '42912e87c6068dafbe0f036efd87daa2dcf9e4a37d59e733f65559cd2e010b2a') { F 'taxonomy_sha' }; Write-Output 'TAXONOMY_OK 42912e87'
if ((ShaOf "$SEG\work\out_S5b_3\src\app\app.mjs") -ne '6aa7c37069580676d472d4570f7b3c5fefdad16de1b96f6bf7c29cb76a3ac636') { F 'app_mjs_sha' }; Write-Output 'APP_OK 6aa7c370'
if ((ShaOf "$SEG\work\out_S5b_3\src\app\styles.css") -ne '85602c2bea67dbaffa75490d4f57853ecfea4d53d6f3a2ae2d05a636af5124c5') { F 'styles_sha' }; Write-Output 'STYLES_OK 85602c2b'
if ((ShaOf "$SEG\work\out_S5b_3\src\app\views\render.mjs") -ne '6554b58c0f3153c9299e2de1e089cee231e6bbf54f1de338069d86b6da47f753') { F 'render_sha' }; Write-Output 'RENDER_OK 6554b58c'
if ((ShaOf "$SEG\work\out_S5b_3\scripts\build_s5c.mjs") -ne '27d02009da1ccb34933e85da8beb57e9e8905919bbf0d976b46eee40496a123b') { F 'build_s5c_not_r2' }; Write-Output 'BUILD_R2 27d02009'
if ((ShaOf "$A1\out_S5d\EXIT_S5d_A1.json") -ne 'c0222b87ac9bfff2931c07953faad02b1c923bc65256c980cf179304e225fe62') { F 'a1_orig_exit_changed' }
if ((ShaOf "$A1\out_S5d\STATUS_ECHO_MERGE_S5d_A1.md") -ne '7a04219eff2dbb2ac9df7e226b6f801d4891f70f4c7971eaaa2e4f571b05d33c') { F 'a1_orig_status_changed' }
if ((ShaOf "$A1\box_sync_echo_S5d_A1.zip") -ne '186efab85d714e49d7365257c6853fb61140115293d1d80fc63a5a127c5e3d76') { F 'a1_zip_changed' }; Write-Output 'A1_ZIP_UNCHANGED 186efab8'
if ((ShaOf "$A1\out_S5d\shots\s5d_spell.png") -ne '81973c84b6b6bc6fa9091a9899d519a3b1ca71039fe7b2d53933276354e32728') { F 'a1_spell_changed' }
if ((ShaOf "$A1\out_S5d\shots\s5d_dictation.png") -ne 'adb03684c3df3344a2553844d4900fa6beccbff690fe69479beb639fcacf7acb') { F 'a1_dict_changed' }
if ((ShaOf "$SEG\out_S5d\shots\s5d_spell.png") -ne '81973c84b6b6bc6fa9091a9899d519a3b1ca71039fe7b2d53933276354e32728') { F 'seg_spell_changed' }
if ((ShaOf "$SEG\out_S5d\shots\s5d_dictation.png") -ne 'adb03684c3df3344a2553844d4900fa6beccbff690fe69479beb639fcacf7acb') { F 'seg_dict_changed' }
if ((ShaOf "$SEG\out_S5d\src\s5d_spell.html") -ne 'bc898c261eca8e019c7517f5f2ad275863f623baf8b1bd6fab765094263f4593') { F 'seg_spell_html_changed' }
if ((ShaOf "$SEG\out_S5d\src\s5d_dictation.html") -ne 'df76b2f8d62367780ee443772691c335f0fb846af42c55eb7adf785d51f11968') { F 'seg_dict_html_changed' }
if ((ShaOf "$R1\box_sync_echo_S5d_A2.zip") -ne '1b62accf254f643660b8fb328805f0a3b516fedaffe44f69fb640bc2bc9a945a') { F 'r1_zip_changed' }; Write-Output 'R1_ZIP_UNCHANGED 1b62accf'
if ((ShaOf "$SEG\out_S5d\shots\s5d_topics_desktop.png") -ne '7189c1a24dcc56bbcca8495372ad791c748fa2a3c892158aa5a05428d664d77d') { F 'a2_desktop_changed' }
if ((ShaOf "$SEG\out_S5d\shots\s5d_topics_phone.png") -ne 'c7b63c2527052b01bc7fc5a3054e736213a25fb927ce7fe0e6809c59e5b328a8') { F 'a2_phone_changed' }
if ((ShaOf "$SEG\out_S5d\shots\s5d_topic_list.png") -ne '3982a68991beaaf4ce0d57623c5ca907ce2755b238a53490fae8688402aa0b29') { F 'a2_topic_list_changed' }
if ((ShaOf "$SEG\out_S5d\shots\s5d_wordcard_comic.png") -ne 'ac8844901125c272862b55ab1284da28fdf14c9e15cc3fcc79b73f6c8b69221b') { F 'a2_wordcard_changed' }; Write-Output 'A2_SHOTS_OK'
$webp = @(Get-ChildItem "$SEG\work\comics_webp" -Recurse -Filter *.webp -File -ErrorAction SilentlyContinue)
$wbytes = 0; if ($webp) { $wbytes = ($webp | Measure-Object Length -Sum).Sum }
if ($webp.Count -ne 390) { F "webp_count_$($webp.Count)" }
if ($wbytes -ne 40487170) { F "webp_bytes_$wbytes" }
if ((ShaOf "$SEG\work\comics_webp\bikao\page_001.webp") -ne 'bf0ebddadf8dbb116cb639ee91b8f98e3ab53358d122d6ab14497d72f4a88a60') { F 'webp_page001_sha' }; Write-Output 'WEBP_OK 390 40487170 bf0ebdda'
$bad = @(); foreach ($ln in (Get-Content "$RD\EXPECTED_SHA_S5d_A2_r3.txt")) { if ($ln -match '^([0-9a-f]{64}) [ *](.+)$') { if ((ShaOf (Join-Path $SEG ($matches[2] -replace '/', '\'))) -ne $matches[1]) { $bad += $matches[2] } } }
if ($bad) { F ('expected_sha ' + ($bad -join ' ')) }; Write-Output ('EXPECTED_OK ' + @(Get-Content "$RD\EXPECTED_SHA_S5d_A2_r3.txt").Count)
if (-not (Test-Path "$RD\gate_s5d_a2_r3.py")) { F 'missing_gate_r3' }
$st = & $PY "$RD\gate_s5d_a2_r3.py" selftest 2>&1; if ($LASTEXITCODE -ne 0) { $st; F 'gate_selftest' }; Write-Output ($st | Select-Object -Last 5)
if (-not (Test-Path $EXE)) { F 'codex_missing' }
$mc = [IO.File]::ReadAllText('C:\Users\Administrator\.codex\models_cache.json'); if ($mc -notmatch '"slug"\s*:\s*"gpt-6.1-sol"') { F 'model_not_in_cache' }; Write-Output 'MODEL_IN_CACHE gpt-6.1-sol'
$ver = (& $EXE --version 2>&1) -join ' '; Write-Output "CLI_VERSION $ver"
Write-Output 'PRESTART_OK'
