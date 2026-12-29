# S5d A2 r2 prestart (ASCII). Verify tree from A1 zip + r1 overlays + webp, freeze SHAs, gate selftest, model cache.
# Do NOT extract zips over the tree. Do NOT touch echo_s5d_a1 / echo_s5d_a2 / echo_s5c / materials_purchased.
$SEG = 'C:\Users\Administrator\echo_s5d_a2_r2'; $RD = "$SEG\runner"; $LD = "$RD\logs"
$PY = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$EXE = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$A1 = 'C:\Users\Administrator\echo_s5d_a1'
$R1 = 'C:\Users\Administrator\echo_s5d_a2'
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
function F([string]$w) { Write-Output "PRESTART_FAIL $w"; exit 1 }
New-Item -ItemType Directory -Force $LD, "$SEG\out_S5d\shots", "$SEG\out_S5d\src" | Out-Null
if (-not (Test-Path $SEG)) { F 'missing_seg' }
if (Test-Path "$SEG\RUNNING_S5d.lock") { $lk = Get-Content "$SEG\RUNNING_S5d.lock" -Raw; if ($lk -match '(?m)^pid=(\d+)') { if (Get-Process -Id $matches[1] -ErrorAction SilentlyContinue) { F "lock_live_pid_$($matches[1])" } }; Write-Output 'PC_LOCK_STALE' } else { Write-Output 'NO_PC_LOCK_S5d' }
$live = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -match 'run_s5d_a2(_r2)?\.ps1' }
if ($live) { F 's5d_a2_proc_alive' }; Write-Output 'NO_S5d_A2_PROCS'
$codexLive = Get-CimInstance Win32_Process -Filter "Name='codex.exe'" | Where-Object { $_.CommandLine -match 'echo_s5d_a2|prompt_S5d_A2|run_s5d_a2' }
if ($codexLive) { F 's5d_codex_alive' }; Write-Output 'NO_S5d_CODEX_PROCS'
if ($SEG -notlike '*\echo_s5d_a2_r2') { F 'refuses_wrong_echo_path' }
if ((ShaOf "$SEG\in\BRIEF_S5d_TOPICS_DEPLOY.md") -ne 'cd4fe06beb083a9787c60d6c77cb3268e0b41c89df57753b84c5b4479e9d0123') { F 'brief_sha' }; Write-Output 'BRIEF_OK cd4fe06b'
if ((ShaOf "$SEG\in\BRIEF_S5d_A2_r2.md") -ne 'dc5f309eb3203fe3dcef2c952393e9f7ffafcce09f7b93128ba30e2449195496') { F 'brief_r2_sha' }; Write-Output 'BRIEF_R2_OK dc5f309e'
if ((ShaOf "$SEG\in\EXIT_S5d_A1.json") -ne 'c0222b87ac9bfff2931c07953faad02b1c923bc65256c980cf179304e225fe62') { F 'exit_a1_sha' }; Write-Output 'EXIT_A1_OK c0222b87'
if ((ShaOf "$SEG\out_S5d\EXIT_S5d_A1.json") -ne 'c0222b87ac9bfff2931c07953faad02b1c923bc65256c980cf179304e225fe62') { F 'exit_a1_out_sha' }
if ((ShaOf "$SEG\in\STATUS_ECHO_MERGE_S5d_A1.md") -ne '7a04219eff2dbb2ac9df7e226b6f801d4891f70f4c7971eaaa2e4f571b05d33c') { F 'status_a1_sha' }; Write-Output 'STATUS_A1_OK 7a04219e'
if ((ShaOf "$SEG\out_S5d\STATUS_ECHO_MERGE_S5d_A1.md") -ne '7a04219eff2dbb2ac9df7e226b6f801d4891f70f4c7971eaaa2e4f571b05d33c') { F 'status_a1_out_sha' }
if ((ShaOf "$SEG\work\out_S5b_3\out\s4c_words.json") -ne '4782c32523ba0df2fc65ab0e79828b9456bca149abb07921b7de45076aac3107') { F 's4c_words_sha' }; Write-Output 'WORDS_OK 4782c325'
if ((ShaOf "$SEG\work\out_S5b_3\out\s4c_topics_taxonomy.json") -ne '42912e87c6068dafbe0f036efd87daa2dcf9e4a37d59e733f65559cd2e010b2a') { F 'taxonomy_sha' }; Write-Output 'TAXONOMY_OK 42912e87'
if ((ShaOf "$SEG\work\out_S5b_3\src\app\app.mjs") -ne '6aa7c37069580676d472d4570f7b3c5fefdad16de1b96f6bf7c29cb76a3ac636') { F 'app_mjs_sha' }; Write-Output 'APP_OK 6aa7c370'
if ((ShaOf "$SEG\work\out_S5b_3\src\app\styles.css") -ne '85602c2bea67dbaffa75490d4f57853ecfea4d53d6f3a2ae2d05a636af5124c5') { F 'styles_sha' }; Write-Output 'STYLES_OK 85602c2b'
if ((ShaOf "$SEG\work\out_S5b_3\src\app\views\render.mjs") -ne '6554b58c0f3153c9299e2de1e089cee231e6bbf54f1de338069d86b6da47f753') { F 'render_sha' }; Write-Output 'RENDER_OK 6554b58c'
if ((ShaOf "$SEG\work\out_S5b_3\scripts\build_s5c.mjs") -ne 'bd060cab01af874322f268458886847af5754b31e3bf85673dda4aa52289e303') { F 'build_s5c_not_a1' }; Write-Output 'BUILD_STILL_A1 bd060cab'
if ((ShaOf "$A1\out_S5d\EXIT_S5d_A1.json") -ne 'c0222b87ac9bfff2931c07953faad02b1c923bc65256c980cf179304e225fe62') { F 'a1_orig_exit_changed' }
if ((ShaOf "$A1\out_S5d\STATUS_ECHO_MERGE_S5d_A1.md") -ne '7a04219eff2dbb2ac9df7e226b6f801d4891f70f4c7971eaaa2e4f571b05d33c') { F 'a1_orig_status_changed' }
if ((ShaOf "$A1\box_sync_echo_S5d_A1.zip") -ne '186efab85d714e49d7365257c6853fb61140115293d1d80fc63a5a127c5e3d76') { F 'a1_zip_changed' }; Write-Output 'A1_ZIP_UNCHANGED 186efab8'
if ((ShaOf "$A1\out_S5d\shots\s5d_spell.png") -ne '81973c84b6b6bc6fa9091a9899d519a3b1ca71039fe7b2d53933276354e32728') { F 'a1_spell_changed' }
if ((ShaOf "$A1\out_S5d\shots\s5d_dictation.png") -ne 'adb03684c3df3344a2553844d4900fa6beccbff690fe69479beb639fcacf7acb') { F 'a1_dict_changed' }
if ((ShaOf "$SEG\out_S5d\shots\s5d_spell.png") -ne '81973c84b6b6bc6fa9091a9899d519a3b1ca71039fe7b2d53933276354e32728') { F 'seg_spell_changed' }
if ((ShaOf "$SEG\out_S5d\shots\s5d_dictation.png") -ne 'adb03684c3df3344a2553844d4900fa6beccbff690fe69479beb639fcacf7acb') { F 'seg_dict_changed' }
if ((ShaOf "$R1\box_sync_echo_S5d_A2.zip") -ne '1b62accf254f643660b8fb328805f0a3b516fedaffe44f69fb640bc2bc9a945a') { F 'r1_zip_changed' }; Write-Output 'R1_ZIP_UNCHANGED 1b62accf'
$webp = @(Get-ChildItem "$SEG\work\comics_webp" -Recurse -Filter *.webp -File -ErrorAction SilentlyContinue)
$wbytes = 0; if ($webp) { $wbytes = ($webp | Measure-Object Length -Sum).Sum }
if ($webp.Count -ne 390) { F "webp_count_$($webp.Count)" }
if ($wbytes -ne 40487170) { F "webp_bytes_$wbytes" }
if ((ShaOf "$SEG\work\comics_webp\bikao\page_001.webp") -ne 'bf0ebddadf8dbb116cb639ee91b8f98e3ab53358d122d6ab14497d72f4a88a60') { F 'webp_page001_sha' }; Write-Output 'WEBP_OK 390 40487170 bf0ebdda'
$bad = @(); foreach ($ln in (Get-Content "$RD\EXPECTED_SHA_S5d_A2_r2.txt")) { if ($ln -match '^([0-9a-f]{64}) [ *](.+)$') { if ((ShaOf (Join-Path $SEG ($matches[2] -replace '/', '\'))) -ne $matches[1]) { $bad += $matches[2] } } }
if ($bad) { F ('expected_sha ' + ($bad -join ' ')) }; Write-Output ('EXPECTED_OK ' + @(Get-Content "$RD\EXPECTED_SHA_S5d_A2_r2.txt").Count)
$st = & $PY "$RD\gate_s5d_a2_r2.py" selftest 2>&1; if ($LASTEXITCODE -ne 0) { $st; F 'gate_selftest' }; Write-Output ($st | Select-Object -Last 3)
if (-not (Test-Path $EXE)) { F 'codex_missing' }
$mc = [IO.File]::ReadAllText('C:\Users\Administrator\.codex\models_cache.json'); if ($mc -notmatch '"slug"\s*:\s*"gpt-6.1-sol"') { F 'model_not_in_cache' }; Write-Output 'MODEL_IN_CACHE gpt-6.1-sol'
$ver = (& $EXE --version 2>&1) -join ' '; Write-Output "CLI_VERSION $ver"
Write-Output 'PRESTART_OK'
