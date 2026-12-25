**素材收据交接采用 B 组的领域指令。** 盲评中，B 比最小指令组高 3 分，完整指令组没有进一步提高中位数。按预登记的 2 分门槛，保留 B，已将它接入实际交接入口。

| 条件 | 启动时注入的仓库文本 | 三次得分，满分 10 | 中位数 |
|---|---:|---|---:|
| A · 完整指令与技能目录 | 8,313 字节 | 10、9、10 | 10 |
| B · 领域指令 | 361 字节 | 10、10、9 | **10** |
| C · 最小根指令 | 157 字节 | 7、7、8 | 7 |

**领域文本解决了两个具体错误。** C 的三份产物都把变体 ID 写进作品编号栏、留下空的变体栏，也都没有标明运行中任务的待返回 ID。A、B 的六份产物全部通过这两项探针。现在，有原始回执的台账会自动核对编号归属，以及 `pending` 和 `N/A` 的区别。这两类错误都已进入回归测试。[完整成绩与判官依据](<C:/Users/Administrator/AINW_AUDIT_JAR53/AI-native-workflow/audit/context/report.md>)

**打开记录也支持删减。** A 组可读的 172 份 Markdown 中，170 份一次都没有被主动打开。两个技能正文都未打开，但它们的 frontmatter 已进入 A 的每次输入。三次 A 都读取了运行契约、身份决策记录和 CSV 表头。B 的成绩支持保留领域文本整组，单篇文档的收益仍未单独测量。[逐文件注入与打开次数](<C:/Users/Administrator/AINW_AUDIT_JAR53/AI-native-workflow/audit/context/results/opens.csv>)

仓库盘点覆盖 **354 个已跟踪文件**，未发现 Cursor 规则。36 份原有 Markdown 合计净减 **85,319 字节**。通用根指令从 **7,442 缩至 1,120 字节**，两个仓内技能改为显式调用。分支写入归属、议题回执、项目绑定和运行台账已接入代码或 CI。历史证据、仍有消费者的冻结策略，以及需要外部事实才能核对的要求，分别记录了保留原因。[文件与字节清单](<C:/Users/Administrator/AINW_AUDIT_JAR53/AI-native-workflow/audit/context/inventory.csv>) · [主张分类](<C:/Users/Administrator/AINW_AUDIT_JAR53/AI-native-workflow/audit/context/claims.tsv>) · [处置台账](<C:/Users/Administrator/AINW_AUDIT_JAR53/AI-native-workflow/audit/context/disposition.tsv>)

正式结果来自 9 个独立求解线程和 9 个独立判官线程。首次运行因提交树还差一份 PDF 和一份 HTML，在查看分数前整批撤回并重跑。三组共用同一份哈希锁定的账号级指令，因此结论限于该背景下的仓库文本和这项交接任务。

最终提交为 `ed37558`，本地 `main` 工作树干净。30 项本地测试通过，干净克隆已复算正式成绩，并逐字节验证[交接入口](<C:/Users/Administrator/AINW_AUDIT_JAR53/AI-native-workflow/scripts/receipt-workspace.py>)生成的五个文件与 B 组一致。提交尚未推送，托管 CI 尚未运行。