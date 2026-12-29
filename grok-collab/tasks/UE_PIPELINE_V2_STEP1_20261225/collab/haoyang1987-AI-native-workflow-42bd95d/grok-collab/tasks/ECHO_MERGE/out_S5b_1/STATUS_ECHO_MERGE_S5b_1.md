# Echo Merge S5b-1 状态

结论：**PASS**（S5b-1 归并、自核与完整 gate 已通过）。

## token 映射

新 token 只写在 `:root`，共 26 个；值均为原 CSS 间距字面值，未新增数值。下表的行号、属性和选择器来自归并前的 `base/out_S5a_r2/mockups/styles.css`。

| 变量 | 值 | 原出现选择器 / 行号 / 属性 |
|---|---|---|
| `--space-2` | `2px` | .brand-copy L28 gap；.slots L99 padding；.slots L99 padding；.completion .metric-grid L126 margin-top；.choice-list L135 margin-top；.bottom-nav L179 gap；.nav-item L180 padding；.nav-item L259 padding |
| `--space-3` | `3px` | .hero-stat L51 gap；.metric L70 gap；.action-copy L83 gap；.slot span L101 padding；.tool L107 padding；.focus-item small L162 margin-top |
| `--space-4` | `4px` | .section-head > div L60 gap；.tool L107 gap；.grammar-line L110 padding-top；.grammar-tip L119 gap；.word-row-main L147 gap；.nav-item L180 gap；.nav-item L180 padding |
| `--space-5` | `5px` | .pill L54 gap；.slot L100 gap；.grammar-token L111 gap；.meaning L140 gap；.bar L170 gap；.legend b L176 margin-right |
| `--space-6` | `6px` | .scene-label L89 padding；.scene-badge L90 padding；.toolbar L106 gap；.reading-title L153 gap；.bottom-nav L258 gap |
| `--space-7` | `7px` | .prompt L96 gap；.tool L107 padding；.grammar-token .role L112 padding；.listen L134 gap；.bottom-nav L179 padding；.nav-item L259 padding |
| `--space-8` | `8px` | .top-meta L31 gap；.hero h1 L48 margin-top；.hero p L49 margin-top；.button-row L68 gap；.metric-grid L69 gap；.typing-meta L92 gap；.typing-note L105 gap；.toolbar L106 padding-top；.word-meta L133 gap；.choice-list L135 gap；.search L144 gap；.focus-list L158 gap；.review-item L164 gap；.legend L175 gap；.bottom-nav L179 padding；.bottom-nav L179 padding；.bottom-nav L258 padding；.topbar L290 gap |
| `--space-9` | `9px` | .action-list L77 gap；.scene-label L89 padding；.scene-badge L90 padding；.bank-grid L143 gap；.review-list L163 gap；.bar-chart L169 gap；.bar-chart L169 padding |
| `--space-10` | `10px` | .brand L26 gap；.pill L54 padding；.scene-label L89 bottom；.scene-badge L90 top；.slots L99 gap；.slots L99 padding；.typing-note L105 padding；.grammar-line L110 gap；.word-row L146 gap；.focus-item L159 gap；.review-item-head L165 gap；.bottom-nav L189 padding-top |
| `--space-11` | `11px` | .choice L136 gap；.passage L156 gap |
| `--space-12` | `12px` | .hero-row L50 gap；.section-head L59 gap；.section-head L59 margin-bottom；.button.small L67 padding；.metric L70 padding；.action L78 gap；.action-main L79 gap；.scene-label L89 left；.scene-badge L90 right；.typing-head L91 gap；.typing-head L91 margin-bottom；.slots L99 gap；.typing-note L105 padding；.grammar-tip L119 padding；.word-card L129 gap；.listen L134 padding；.reading-copy L152 gap；.focus-item L159 padding；.bar-chart L169 padding；.hero::after L221 right；.hero::after L221 top；.bottom-nav L258 padding |
| `--space-13` | `13px` | .metric L70 padding；.question-pane, .answer-pane L95 gap；.grammar-tip L119 padding；.choice L136 padding；.meaning L140 padding；.search L144 padding；.word-row L146 padding；.focus-item L159 padding |
| `--space-14` | `14px` | .mock-screen L23 padding；.topbar L25 gap；.page-stack L41 gap；.action L78 padding；.typing-layout L94 gap；.prompt L96 padding；.word-layout L128 gap；.meaning L140 padding；.word-row L146 padding；.reading-layout L151 gap；.review-item L164 padding；.legend L175 gap；.page-home .page-stack, .page-practice .page-stack, .page-progress .page-stack, .page-review .page-stack, .page-wordbank .page-stack L230 gap |
| `--space-16` | `16px` | .button L62 padding；.completion L122 gap；.typing-layout, .word-layout, .reading-layout L244 gap |
| `--space-18` | `18px` | .mock-screen L23 padding；.topbar L25 margin-bottom；.card.pad L44 padding；.hero-row L50 margin-top；.completion L122 padding；.reading-copy L152 padding；.bottom-nav L258 left |
| `--space-20` | `20px` | .hero L45 padding；.word-card L129 padding |
| `--space-24` | `24px` | .completion L122 padding；.reading-copy L202 padding；.typing-layout, .word-layout, .reading-layout L209 gap；.mock-screen L235 padding；.bottom-nav L258 top；.bottom-nav L258 bottom；.typing-layout, .word-layout, .reading-layout L277 gap |
| `--space-28` | `28px` | .hero L193 padding；.word-card L201 padding；.mock-screen L235 padding |
| `--space-30` | `30px` | .mock-screen L187 padding |
| `--space-38` | `38px` | .mock-screen L206 padding；.mock-screen L256 padding |
| `--space-40` | `40px` | .mock-screen L187 padding |
| `--space-48` | `48px` | .mock-screen L206 padding；.mock-screen L256 padding；.mock-screen L256 padding |
| `--space-92` | `92px` | .mock-screen L23 padding |
| `--space-96` | `96px` | .mock-screen L220 padding-bottom；body L255 padding-left |
| `--space-110` | `110px` | .mock-screen L187 padding |
| `--space-112` | `112px` | .mock-screen L206 padding；.mock-screen L235 padding |

## 间距字面值集合对照

按 `padding`、`margin`、`gap`、`row-gap`、`column-gap`、`top`、`right`、`bottom`、`left`、`inset` 声明提取长度（含 `calc()` 内长度）：

- 归并前：`-78px`, `-70px`, `2px`, `3px`, `4px`, `5px`, `6px`, `7px`, `8px`, `9px`, `10px`, `11px`, `12px`, `13px`, `14px`, `16px`, `18px`, `20px`, `24px`, `28px`, `30px`, `38px`, `40px`, `48px`, `50%`, `92px`, `96px`, `110px`, `112px`。
- `var()` 代回后：`-78px`, `-70px`, `2px`, `3px`, `4px`, `5px`, `6px`, `7px`, `8px`, `9px`, `10px`, `11px`, `12px`, `13px`, `14px`, `16px`, `18px`, `20px`, `24px`, `28px`, `30px`, `38px`, `40px`, `48px`, `50%`, `92px`, `96px`, `110px`, `112px`。
- 集合差异：`∅`；前后相同。

## 代回等价自核

- 只读脚本：`out_S5b_1/selftest_spacing_S5b_1.py`。
- 去注释、去空白后 `var()` 逐层代回与 base CSS：**PASS**。
- 间距字面值集合前后：**PASS**。
- 新 token 仅在 `:root`、原有 root token 未改：**PASS**。
- 新 token 引用数：`155`（要求 ≥20）。
- runner `gate_s5b_1.py selftest`：**PASS**；`full .`：**PASS**。

## Skill 使用

| Skill | 使用记录 |
|---|---|
| `ui-ux-pro-max` | 会话首批按硬门完整读取；用于确认间距 token 归并保持既有布局与可读性。 |
| `redesign-existing-projects` | 会话首批按硬门完整读取；用于遵守现有项目的最小改动与不破坏功能原则。 |
| `canvas-design` | 会话首批按硬门完整读取；用于遵守视觉产物不重绘、保持原 CSS 等价的边界。 |

## gap

- 底栏高度：`gap`；原 CSS 没有可抽取的高度长度（`height:auto`），不补数值。
- `env(safe-area-inset-bottom)` 本身没有长度字面值，保留原写法；`calc()` 中已有的 `8px`、`96px`、`112px` 已归并为对应 `--space-*`。
- `right:-70px`、`top:-78px` 为阴影偏移，`left:50%` 为定位，按 BRIEF 软注保持字面值，不归并。
- `0`、`auto` 等非长度值保持原样。

## 待验证

- runner 收尾将再次以自身重算 base/frozen 文件 SHA、evidence SHA 与 mtime，并核对会话 Skill 读取和路径隔离 gate；当前只读 `full .` 已通过。
- 待 runner EXIT 与本 STATUS/ Codex flag 三者对齐后作为最终交付状态。

## 产物

- `mockups/styles.css`：间距 token 归并后的 CSS。
- `DESIGN_NOTES_S5b_1.md`：S5b-1 间距表。
- `selftest_spacing_S5b_1.py`：只读代回自核脚本。
- `STATUS_ECHO_MERGE_S5b_1.md`：本状态与证据。
