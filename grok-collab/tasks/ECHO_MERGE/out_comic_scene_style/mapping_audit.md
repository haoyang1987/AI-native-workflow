# 漫画场景映射只读审计

结论：数据审计 PASS；现有授权数据只支持词到整页关联，不支持精确图上落点。此结论不代表页面实现或整体交付已通过。

## 可用关联与坐标缺口

`comics_s4d.json.wordMap.items` 有 6468 条映射，另有 515 个未映射词；`index.items` 有 390 页，90 个词保留多页映射。主映射字段为 `id / word / book_key / page / comic_id`，多页在 `all_mappings[]` 中。整页索引提供 `image / work_image / width / height`。遍历全部数据未发现 `x / y / bbox / coordinates / hotspot / polygon / rect / anchor` 等坐标键。`width / height` 只是整图尺寸。禁止从这些字段推断物体位置或画引线。

## 可靠字段与同形词规避

映射 id 到冻结词库 id：6468 / 6468 全匹配，id 与单词拼写冲突 0，词库重复 id 0，规范化拼写重复 0。应优先按 id 联接；当前虽无同形词冲突，id 联接仍比大小写归一拼写更稳妥。现有单词卡路由优先接收 id，因此链接可保持 `#comic-word?word=<id>`。场景页点击展开不能自动进入单词卡。

英文取 `word`，音标取 `phonetic || ipa`，中文取 `meaningZh`。全部 6983 词有 207 条音标缺失；已映射 6468 词中缺失 4 条：`adj.`（bikao 18）、`deep-seated`（chaogang 12）、`off-the-cuff` 与 `one-shot`（chaogang 36）。英文、pos、pos_cn、meaningZh 的空值计数均为 0，但非空不代表内容没有上游异常。

全部 6983 条 `pos === meaningZh`，`pos` 实际包含词性与中文混合文本，不能整体当纯词性重复一遍。保守规则：仅提取 pos 起始已有的标准词性标记，支持 `n. / v. / vt. / vi. / adj. / adv. / pron. / prep. / conj. / int. / interj. / num. / art. / det. / aux. / modal v.`，可接已有 `&` 复合标记；不搜索中间文本，不推断前缀之外内容。按报告中的严格正则，6813 条可识别、170 条不识别；已映射中 6304 条可识别、164 条不识别。未识别词性徽标留空。`meaningZh` 逐字保留，不能删前缀或修补 OCR；例如 obsession 的值为“康。”，这是冻结数据现状，不是本轮能补造的释义。

## 真实验收页

| 用途 | 路由 | 已有数据 |
| --- | --- | --- |
| 桌面、手机、展开收起 | `#comics?book=bikao&page=1` | 17 主映射词 |
| 主题过滤 | `#comics?topic=natural_science&book=bikao&page=1` | radiate、radiant |
| 高密度与手机长页 | `#comics?book=jianji&page=33` | 38 主映射词 |
| 高长宽比图片、放大、页尾 | `#comics?book=buchong&page=2` | 索引尺寸 1080 × 1935 |
| 主题内跨分册 | `#comics?topic=natural_science&book=bikao&page=111` | 下一页应为 jichu 1，并保留 topic |
| 音标缺项 | `#comics?book=chaogang&page=36` | off-the-cuff、one-shot 的音标空缺 |

高密度主映射页前三：jianji 33、chaogang 10、chaogang 51，均 38 词；jianji 53 与 58 各 37 词。完整统计、键清单、前缀分布与源文件 SHA 在 `out/mapping_audit.json`。

## 实现边界

现有非主题场景页按主映射展示词；主题场景页按 `all_mappings` 合并过滤。保留这一区别和主题内跨分册导航。图与标词区用相同分册/页标签建立可靠关联；展开或选中只代表该词关联这整页，不代表图中精确物体。不得修改数据、重配 515 gap 或把无坐标映射说成精准标注。
