# S5d A2 prestart (ASCII). Verify A2 tree copied from A1, freeze SHAs, webp count, gate selftest, model cache.
# Do NOT extract zips over the tree. Do NOT touch echo_s5d_a1 / echo_s5c / materials_purchased.
$SEG = 'C:\Users\Administrator\echo_s5d_a2'; $RD = "$SEG\runner"; $LD = "$RD\logs"
$PY = 'C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe'
$EXE = 'C:\Users\Administrator\.codex\.sandbox-bin\codex.exe'
$A1 = 'C:\Users\Administrator\echo_s5d_a1'
function ShaOf([string]$p) { if (Test-Path -LiteralPath $p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() } else { 'MISSING' } }
function F([string]$w) { Write-Output "PRESTART_FAIL $w"; exit 1 }
New-Item -ItemType Directory -Force $LD, "$SEG\out_S5d\shots", "$SEG\out_S5d\src" | Out-Null
if (-not (Test-Path $SEG)) { F 'missing_seg' }
if (Test-Path "$SEG\RUNNING_S5d.lock") { $lk = Get-Content "$SEG\RUNNING_S5d.lock" -Raw; if ($lk -match '(?m)^pid=(\d+)') { if (Get-Process -Id $matches[1] -ErrorAction SilentlyContinue) { F "lock_live_pid_$($matches[1])" } }; Write-Output 'PC_LOCK_STALE' } else { Write-Output 'NO_PC_LOCK_S5d' }
$live = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.CommandLine -match 'run_s5d_a2\.ps1' }
if ($live) { F 's5d_a2_proc_alive' }; Write-Output 'NO_S5d_A2_PROCS'
$codexLive = Get-CimInstance Win32_Process -Filter "Name='codex.exe'" | Where-Object { $_.CommandLine -match 'echo_s5d_a2|prompt_S5d_A2' }
if ($codexLive) { F 's5d_codex_alive' }; Write-Output 'NO_S5d_CODEX_PROCS'
if ($SEG -notlike '*\echo_s5d_a2') { F 'refuses_wrong_echo_path' }
# freeze SHAs
if ((ShaOf "$SEG\in\BRIEF_S5d_TOPICS_DEPLOY.md") -ne 'cd4fe06beb083a9787c60d6c77cb3268e0b41c89df57753b84c5b4479e9d0123') { F 'brief_sha' }; Write-Output 'BRIEF_OK cd4fe06b'
if ((ShaOf "$SEG\in\EXIT_S5d_A1.json") -ne 'c0222b87ac9bfff2931c07953faad02b1c923bc65256c980cf179304e225fe62') { F 'exit_a1_sha' }; Write-Output 'EXIT_A1_OK c0222b87'
if ((ShaOf "$SEG\out_S5d\EXIT_S5d_A1.json") -ne 'c0222b87ac9bfff2931c07953faad02b1c923bc65256c980cf179304e225fe62') { F 'exit_a1_out_sha' }
if ((ShaOf "$SEG\in\STATUS_ECHO_MERGE_S5d_A1.md") -ne '7a04219eff2dbb2ac9df7e226b6f801d4891f70f4c7971eaaa2e4f571b05d33c') { F 'status_a1_sha' }; Write-Output 'STATUS_A1_OK 7a04219e'
if ((ShaOf "$SEG\work\out_S5b_3\out\s4c_words.json") -ne '4782c32523ba0df2fc65ab0e79828b9456bca149abb07921b7de45076aac3107') { F 's4c_words_sha' }; Write-Output 'WORDS_OK 4782c325'
if ((ShaOf "$SEG\work\out_S5b_3\out\s4c_topics_taxonomy.json") -ne '42912e87c6068dafbe0f036efd87daa2dcf9e4a37d59e733f65559cd2e010b2a') { F 'taxonomy_sha' }; Write-Output 'TAXONOMY_OK 42912e87'
# A1 originals must stay untouched
if ((ShaOf "$A1\out_S5d\EXIT_S5d_A1.json") -ne 'c0222b87ac9bfff2931c07953faad02b1c923bc65256c980cf179304e225fe62') { F 'a1_orig_exit_changed' }
if ((ShaOf "$A1\box_sync_echo_S5d_A1.zip") -ne '186efab85d714e49d7365257c6853fb61140115293d1d80fc63a5a127c5e3d76') { F 'a1_zip_changed' }; Write-Output 'A1_ZIP_UNCHANGED 186efab8'
$webp = @(Get-ChildItem "$SEG\work\comics_webp" -Recurse -Filter *.webp -File -ErrorAction SilentlyContinue)
if ($webp.Count -ne 390) { F "webp_count_$($webp.Count)" }
if ((ShaOf "$SEG\work\comics_webp\bikao\page_001.webp") -ne 'bf0ebddadf8dbb116cb639ee91b8f98e3ab53358d122d6ab14497d72f4a88a60') { F 'webp_page001_sha' }; Write-Output 'WEBP_OK 390 bf0ebdda'
$bad = @(); foreach ($ln in (Get-Content "$RD\EXPECTED_SHA_S5d_A2.txt")) { if ($ln -match '^([0-9a-f]{64}) [ *](.+)$') { if ((ShaOf (Join-Path $SEG ($matches[2] -replace '/', '\'))) -ne $matches[1]) { $bad += $matches[2] } } }
if ($bad) { F ('expected_sha ' + ($bad -join ' ')) }; Write-Output ('EXPECTED_OK ' + @(Get-Content "$RD\EXPECTED_SHA_S5d_A2.txt").Count)
$st = & $PY "$RD\gate_s5d_a2.py" selftest 2>&1; if ($LASTEXITCODE -ne 0) { $st; F 'gate_selftest' }; Write-Output ($st | Select-Object -Last 3)
if (-not (Test-Path $EXE)) { F 'codex_missing' }
$mc = [IO.File]::ReadAllText('C:\Users\Administrator\.codex\models_cache.json'); if ($mc -notmatch '"slug"\s*:\s*"gpt-6.1-sol"') { F 'model_not_in_cache' }; Write-Output 'MODEL_IN_CACHE gpt-6.1-sol'
Write-Output 'PRESTART_OK'
