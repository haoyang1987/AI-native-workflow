# AI_BOARD S3 合并 · 最终报告（r5，2026-11-05 14:23 北京时间）

只在 /workspace/tasks/AI_BOARD/s3_merge 做；未改线上 s2/ 与 refresh.sh；未部署；未碰 PC 运行中的 runner/锁/进程；未发消息。

## 1. 交付文件 SHA256
| 文件 | SHA256 |
|---|---|
| src/gen_board.py（替换 s2/gen_board.py） | `4d6b84f3635210b861547fcfda11203a119fe8d65baef6d0c2e6e9a345d28e81` |
| src/index.html（替换 s2/index.html） | `8545f199e9d309cebfd9b31c3d0144e73a39d56f5a64670606cf34e02b926031` |
| src/render_cards.py（= 线上原件，不替换） | `b0ef1c0ec0973d4ee014ebcead0e2cb229fbc3531c59d34d6dc4a8b141bb022e` |
| gate_s3.py（/workspace/side-tools/ai-board/s3_merge_evidence/seg/runner/） | `a2cacc315de65ad2c5a9c649ed5fde98a380937573ed332e757c5921f8f70d75` |
| products/data.json（实时 13 卡） | `27abbc000629806ca1a955b8cd47ece9099077f0e14bb522e0ace524f33f4b1a` |
| ECHO_MERGE/_pc_runner_s4d/run_seg_home_s4d.sh.tmpl_cap | `6de2d11b2b7365eea9ed062e8ddf8a700a3ce165533c4b08261dfcf821361c8f` |
| ECHO_MERGE/_pc_runner_s5b/run_seg_home_s5b.sh.tmpl_cap | `7a256cbdd0b2a6c397ce668fdd52a9bf23da92c68628416c57645484bda8e6ee` |

线上基线（替换前须仍是这几个值，否则停）：
- s2/gen_board.py `4b6d5d00bf43f87b050c4a330f0df448fd8c6b275abd4f7a7100ffcce2099359`
- s2/index.html `02bc29b2e37d818c8b3e7117819c482ffd18be43e35411cd5ff6cb6045b98412`
- s2/render_cards.py `b0ef1c0ec0973d4ee014ebcead0e2cb229fbc3531c59d34d6dc4a8b141bb022e`
- refresh.sh `d0140074f0069375b22f3efb563a71fd33beff107c951e4608748a6ec865e79a`

全部 SHA 清单：`/workspace/tasks/AI_BOARD/s3_merge/out/SHA256SUMS_merge.txt`

## 2. 验证结果
- gate selftest：57 项，SELFTEST_RESULT=PASS（out/gate_selftest_merge5.log）
- gate full（实时 /workspace/tasks，start_epoch=1793859661）：GATE_RESULT=PASS，GATE_WHY=none；LIVE_RENDER cards=13 html_checked=13/13 -> OK；EVIDENCE_SHA_EXEMPT out_S3/index.html 8545f199e9d3（out/gate_full_merge5.log）
- 生成器自带 10 类反例：10/10 PASS

## 3. 本轮口径（r5）
- EXIT_*.json 与 .flag 同列，按 mtime 取最新；判定取顶层 verdict / status / result 之一（按此顺序），都没有 → UNKNOWN，不参与冲突比较
- DONE ≡ PASS，DONE PASS = PASS；FAIL、DONE FAIL = 失败
- 新增用例：json verdict / status(DONE FAIL) / result 各一；DONE≡PASS 不报冲突；DONE FAIL 判失败

## 4. 重点卡片（实时）
- ECHO_MERGE：运行中，黄「满载重试中 1 轮（锁无 capacity_first_at，只按轮数判）」；主锁 RUNNING_S4d/RUNNING_S5b 均 running
- K2_003P01：等你拍板，无告警。最新 EXIT = out_v0212/home/EXIT_evidence_k2b0212.json，无 verdict/status/result → UNKNOWN；STATUS = out_v029/home2/STATUS_K2B_v0.2.9.box.md（PASS）
- K2_002P01：异常，红 status_exit_conflict。唯一 EXIT = runner_k2002_v37/EXIT_k2002_v37_build.FAIL_20261102_034930.flag（FAIL，满载 36 轮 BLOCKED，11-02 08:24）；之后的 STATUS_v3_7.md（11-02 08:42）写「…已完成」→ DONE≡PASS 与 FAIL 冲突。属真冲突：说完成但没有 PASS EXIT

## 5. 截图
- out/shots5/home_1440.png `9246f803d423133f4dc4241335452f8a40b24a7e9b28709859591099ce634244`
- out/shots5/home_390.png `a812ae13c880c1661755ddc6c2da5066a9a28f39cd67e5a96c106a7bca3d4321`

## 6. 上线步骤（只写不执行；需 Jarvis/浩洋批）
注意：refresh.sh 内容有变即 wrangler deploy，第 4 步就是真上线。
```bash
# 1) 核基线，不符就停
cd /workspace/side-tools/ai-board
sha256sum s2/gen_board.py s2/index.html s2/render_cards.py refresh.sh
#   期望 4b6d5d00… / 02bc29b2… / b0ef1c0e… / d0140074…

# 2) 备份 s2/ 到带时间戳目录
TS=$(date +%Y%m%d_%H%M%S); cp -a s2 "s2.bak_pre_s3_$TS" && echo "$TS" > .s3_backup_ts && ls "s2.bak_pre_s3_$TS"

# 3) 替换 gen_board.py 与 index.html（render_cards.py 不动）
cp /workspace/tasks/AI_BOARD/s3_merge/src/gen_board.py s2/gen_board.py
cp /workspace/tasks/AI_BOARD/s3_merge/src/index.html  s2/index.html
sha256sum s2/gen_board.py s2/index.html
#   期望 4d6b84f3635210b861547fcfda11203a119fe8d65baef6d0c2e6e9a345d28e81 / 8545f199e9d309cebfd9b31c3d0144e73a39d56f5a64670606cf34e02b926031

# 4) 跑一次 refresh 验证（会部署）
bash refresh.sh; tail -3 logs/refresh.log
python3 -c "import json;d=json.load(open('build/data.json'));print(d['schema_version'],len(d['tasks']),'taskboard' in d)"   # 期望 3 13 False
ls build/tasks/*/TASK.html | wc -l   # 期望 13
```

### 回滚（可直接复制执行）
```bash
cd /workspace/side-tools/ai-board && TS=$(cat .s3_backup_ts) && cp -a "s2.bak_pre_s3_$TS/gen_board.py" s2/gen_board.py && cp -a "s2.bak_pre_s3_$TS/index.html" s2/index.html && sha256sum s2/gen_board.py s2/index.html && rm -f .last_deployed_hash && bash refresh.sh && tail -3 logs/refresh.log
```
（回滚后期望 4b6d5d00… / 02bc29b2…；删 .last_deployed_hash 是为了强制重新部署旧版）

## 7. gap
1. 满载告警只看主锁；同卡其余 running 锁满载不报
2. EXIT json 无判定字段时记 UNKNOWN，等于不参与判定；K2_003P01 的 v0.2.12 结论实际只能从 STATUS 推
3. K2_002P01 冲突为真，需要补 PASS EXIT 或改 STATUS，非看板问题
4. capacity_first_at 只在 .tmpl_cap 模板副本里，运行中的 S4d/S5b-1 不会写；下一段换模板才生效
5. 上线第 4 步会真部署；未在本轮执行或演练
6. 卡片页截图（shots4/card_ECHO_MERGE_1440.png）只截首屏，本轮按要求只截首页
