# BRIEF · ECHO_MERGE S4d「四册漫画并入」
> 写于 2026-11-05 11:36 Asia/Shanghai｜Web前端开发岗｜TASK 10:32 + Jarvis 审改｜家里 PC Haoyang｜`echo_merge`+锁 `RUNNING_S4d.lock`｜gpt-6-astra max / default（禁 priority）｜hop=1｜**本轮不启**

## 口径
- 10:32：S4c EXIT 后开 S4d；场景页+词→册/页；不部署。
- Jarvis 审改：①**切图移出 Codex**（runner/box 前置）；②硬超时 **170min**；场景名来自文字层/页内标题，取不到标「待命名」不准编；一轮不完拆 **S4d-1 / S4d-2**。

## 底座（启动前必填）
- `box_sync_echo_S4c.zip` SHA → `runner/BASE_S4c_ZIP_SHA.txt`：`6f498515cd4f24e6ac76eac97e0d839a92eb285237c611e137026180702e3448`（未填拒起）。
- S4/S4b/S4c 冻结件启动前+收尾后核 SHA。不碰 S4c/S5a 锁与 `echo_s5a_design`。

## 切图前置（非 Codex）
- PC Git Bash：**有** `pdftotext`；**无** `pdftoppm` / ImageMagick `magick` / `cwebp`（`convert` 是 Windows 磁盘工具，不可用）。
- 故在 **box** 用 `pdftoppm`+Pillow 切 390 页 webp（宽≤1080、≤300KB），自核页数/尺寸；产物 staging：`_pc_runner_s4d/staging_comics_webp/`（`MANIFEST.json` sha256 `13f66e15cf7c74f6702ad2af525edc14751dc092dccada4821d17d52753aaa6b`｜`SHA256SUMS_webp.txt` `9dd9806914c031ecb4e627a6ed7998ec46ce7384f2cb0420023eb934521aa351`｜`text_layer_titles.json` / `<book_key>/page_NNN.webp`；共 390 页已自核）。
- 拷到 PC：`materials_purchased/comics_webp/`（或 `echo_merge/dist/s4d/comics/`）。runner prestart 核清单 SHA；失败拒起。
- **原图 PDF 与 webp 均属自购资料，不进交付 zip**；zip 只含派生 json（场景名、映射、页码、导航）。

## 漫画页数（box 已核）
【1】必考 111｜【2】基础 136｜【3】简单基础 65｜【4】超纲 60｜【5】补充 18＝**390**。清单 SHA 见 `runner/COMICS_SHA256SUMS.txt`。

## Codex 本阶段只做（不做切图）
**A 场景名**：读 `text_layer_titles.json`+webp 对照；`scene_title` + **`title_source`∈{text_layer,title,待命名}**；待命名汇总清单；禁止无来源硬编。
**B 词→册/页映射**（覆盖率+反例）挂 S4c topics/Unit 导航。
**C** `dist/ECHO_MERGE_S4d_v0.1.html`：导航可达；作答前藏答案；iPad 竖/横可用（不断全站视觉）。
**D** license=`purchased-personal-use`；不部署、不开 S5b。

## 拆分（超时/额度）
- 硬超时 **170min**（与 S2/S3 同量级；切图已外置）。
- **S4d-1（本 BRIEF 默认）**：完成 A 全 390 场景名来源字段 + B 映射骨架 + 导航挂接 + html 骨架 + 截图门；若 170min 内映射/html 未完，EXIT `S4d FAIL` + STATUS 写清已完成册/页、待命名清单、下步。
- **S4d-2**：新 BRIEF/会话；输入=S4d-1 STATUS + 已有 `out/s4d_*`；只补未完成映射/导航/截图，不重切图、不改冻结件。

## 硬门
1. 页数与清单一致；每页有场景记录且 `title_source` 合法（无来源→FAIL）。
2. 词映射覆盖率+反例；导航可达；S4/S4b/S4c 冻结 SHA 前后一致；外链0；作答前藏答案；iPad 竖/横截图。
3. zip 无 pdf/原图/webp；图片仅站点 comics 路径。
4. EXIT `S4d PASS`|`S4d FAIL`+evidence；冒写 runner EXIT→FAIL。

## 执行防护
`main()`+`_runner_exec/echo_S4d/`；trap `wrapper_aborted`；满载 600s×36；sha256sum `*` 前缀兼容；prestart：底座 SHA + comics_webp 清单。

## 禁止
部署/push/改冻结件/碰 S5a/开 S5b/priority/切图重做（除非 staging 核失败经 Jarvis 批）。

## 当前/下一步/软注
- 当前：BRIEF+runner 修订；staging 切图在 box；待审 sha；等 S4c PASS 填底座
- 下一步：拷 webp→填底座→启 S4d-1
- 软注：文字层五册均有（补充为词条全宽字母）；标题优先 Unit/A-n
