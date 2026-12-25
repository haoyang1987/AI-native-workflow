$ErrorActionPreference='Continue'
$v3='D:\orca\playable-studio\ue_koa_19136_truck_final_v3_20261225'
$v4='D:\orca\playable-studio\ue_koa_19136_truck_final_v4_20261225'
if (Test-Path -LiteralPath $v4) { 'V4 DIR ALREADY EXISTS'; Get-ChildItem $v4 | Select-Object Name | Out-String; exit 2 }
New-Item -ItemType Directory -Path $v4 | Out-Null
New-Item -ItemType Directory -Path "$v4\work" | Out-Null
New-Item -ItemType Directory -Path "$v4\refs\final_v3_review" | Out-Null
New-Item -ItemType Directory -Path "$v4\refs\final_v3_run" | Out-Null
robocopy "$v3\work\Stage" "$v4\work\Stage" /E /XD Saved Intermediate DerivedDataCache /COPY:DAT /DCOPY:T /R:1 /W:1 /NP /NFL /NDL /LOG:"$v4\_robocopy_stage.log" | Out-Null
"stage rc=$LASTEXITCODE"
foreach ($d in @('flowlib','qc','scripts','scripts9','scripts10','scripts11','scripts_final_v1','scripts_final_v2','scripts_final_v3','lookui_final_v2','check_final_v2','test_final_v2','tune_final_v2')) {
  robocopy "$v3\work\$d" "$v4\work\$d" /E /COPY:DAT /DCOPY:T /R:1 /W:1 /NP /NFL /NDL /LOG+:"$v4\_robocopy_work.log" | Out-Null
  "$d rc=$LASTEXITCODE"
}
robocopy "$v3\refs" "$v4\refs" /E /COPY:DAT /DCOPY:T /R:1 /W:1 /NP /NFL /NDL /LOG:"$v4\_robocopy_refs.log" | Out-Null
"refs rc=$LASTEXITCODE"
robocopy "$v3\review" "$v4\refs\final_v3_review" /E /COPY:DAT /DCOPY:T /R:1 /W:1 /NP /NFL /NDL /LOG:"$v4\_robocopy_review.log" | Out-Null
"review rc=$LASTEXITCODE"
foreach ($f in @('BRIEF.md','REPORT_final_v3.md','TASK_ID.txt','_last.txt','_exec_start.txt','_exec_exit.txt')) { Copy-Item -LiteralPath "$v3\$f" -Destination "$v4\refs\final_v3_run\$f" }
[IO.File]::WriteAllText("$v4\TASK_ID.txt", "UE_KOA_19136_TRUCK_FINAL_V4_20261225`n", (New-Object Text.UTF8Encoding $false))
Get-ChildItem $v4 | Select-Object Name,Length | Format-Table -Auto | Out-String
Get-ChildItem "$v4\work" | Select-Object Name | Format-Table -Auto | Out-String
Get-ChildItem "$v4\refs" | Select-Object Name | Format-Table -Auto | Out-String
foreach ($l in @('_robocopy_stage.log','_robocopy_work.log','_robocopy_refs.log','_robocopy_review.log')) { "== $l"; Select-String -Path "$v4\$l" -Pattern 'FAILED|Dirs :|Files :|Bytes :' | ForEach-Object { $_.Line } }
'{0:N1} GB free' -f ((Get-PSDrive D).Free/1GB)
