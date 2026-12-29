# STATUS_ECHO_MERGE_S5b2a

结论：PASS

## 改动清单
- `src/app/styles.css`：从 S5b-1 `mockups/styles.css` 原样并入 26 个 `--space-*` token；将布局、卡片、表单、阅读侧栏、导航和断点覆盖中的间距字面值改为 token，当前共有 127 处 `var(--space-*)`。
- `src/app/styles.css`：补齐 `<600`、`600–1023`、`≥1024` 三档。`600px` 起内容宽度上限为 960px；`1024px` 起主体避开 220px 左侧栏，底部导航转为固定左侧栏。
- `src/app/views/render.mjs`：仅将导航容器由 `footer.bottom-nav` 改为 `nav.bottom-nav.site-nav`，保留路由与渲染逻辑。
- `scripts/build_s5b2a.mjs`：由 `build_s3.mjs` 派生，单文件目标改为 `dist/ECHO_MERGE_S5b2a_v0.1.html`，移除 `dist/site` 写入；构建只写目标单文件。
- `dist/ECHO_MERGE_S5b2a_v0.1.html`：已成功生成，构建输出报告 `buildSha=84e0fef1f65b4dbaa722c7de744338b5d5c72d86275f934a00adc633ed7bf832`。

## Token 映射
S5b-1 原值已逐项一致：`--space-2: 2px`、`--space-3: 3px`、`--space-4: 4px`、`--space-5: 5px`、`--space-6: 6px`、`--space-7: 7px`、`--space-8: 8px`、`--space-9: 9px`、`--space-10: 10px`、`--space-11: 11px`、`--space-12: 12px`、`--space-13: 13px`、`--space-14: 14px`、`--space-16: 16px`、`--space-18: 18px`、`--space-20: 20px`、`--space-24: 24px`、`--space-28: 28px`、`--space-30: 30px`、`--space-38: 38px`、`--space-40: 40px`、`--space-48: 48px`、`--space-92: 92px`、`--space-96: 96px`、`--space-110: 110px`、`--space-112: 112px`。

已映射的间距位置包括：`.app-shell`、`.page`、`.hero-card`、`.metric-row`、`.action-grid`、`.action-card`、`.reading-entry-card`、`.section-card`、`.section-heading`、`.progress-line`、`.primary-button`、`.book-switch`、`.scene-tabs`、`.segment`、`.vocab-bubble`、`.question-card`、`.options`、`.sentence-entry`、`.reading-shell`、`.reading-intro`、`.passage-copy`、`.reading-sidebar`、`.reading-panel`、`.reading-question-list`、`.review-row`、`.settings-actions`、`.bottom-nav`、`.nav-item`、`.popover` 及其断点覆盖。

## 断点说明
- `<600px`：保留单列/底部导航，小屏安全区与紧凑内容。
- `600–1023px`：`.app-shell` 与 `.bottom-nav` 最大宽度放宽到 960px，设置区三列；阅读布局在 720px 以下仍自动收为单列。
- `≥1024px`：`body` 为左侧栏预留 220px；`.bottom-nav` 固定为 220px 高度全屏的左侧栏，导航项改为图标加文字横向排列；主体最大宽度 1180px。

## Node 结果
- `node scripts/build_s5b2a.mjs`：通过，生成目标单文件。
- `node --check scripts/build_s5b2a.mjs`：通过。
- `node --check src/app/views/render.mjs`：通过。
- `node --test --test-reporter=tap "tests/**/*.test.mjs"`：25 项，24 pass、1 fail；唯一失败为 `tests/bank.test.mjs` 启动时缺 `inputs/mba/question-bank.sample.json`，与 `runner/logs/node_baseline_S5b2a.tap` 同为 24/25，基线通过项未回退。

## Skill 使用表
| Skill | 用途 | 状态 |
|---|---|---|
| `ui-ux-pro-max` | 响应式断点、导航可用性、触控尺寸与焦点样式约束 | 已读取并应用 |
| `redesign-existing-projects` | 保持现有 vanilla CSS/HTML 结构，做局部、可审阅的升级 | 已读取并应用 |
| `canvas-design` | 按要求读取；本轮不新增 PNG/PDF 素材 | 已读取，未生成素材 |

## S5b-2b
- 本轮不做测量表、截图或 1440 宽度视觉验收；这些工作留给 S5b-2b。

## 待验证
- runner 后续 gate 对冻结文件 SHA、单文件无外链、zipcheck 和 Codex flag 的最终复核。
- 需要在具备指定 Python 解释器的 runner 环境执行 `gate_s5b_2a.py selftest`；本会话尝试调用指定完整路径时系统返回找不到/拒绝访问。

## Gap
- `bank.test.mjs` 的 `inputs/mba/question-bank.sample.json` 缺失属于 BRIEF 已知打包排除问题，本轮不改 `inputs/` 或测试文件。
- Python gate selftest 未能在本机执行（`C:\Users\Admin\AppData\Local\Programs\Python\Python312\python.exe` 不可执行），不影响已完成的 Node/构建检查。
