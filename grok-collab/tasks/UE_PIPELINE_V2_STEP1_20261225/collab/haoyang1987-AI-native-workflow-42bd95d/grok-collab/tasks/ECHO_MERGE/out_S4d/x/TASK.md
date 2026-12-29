# ECHO_MERGE — Echo 英语站 × MBA 备考站合并（个人项目，与 FunPlus 隔离）
- 当前版本：S1（未开工）；BRIEF：BRIEF_ECHO_MERGE_S1.md（sha 26d4ff0c…）；任务书：CODEX_TASK_ECHO_MERGE_S1.md（sha a3780486…）
- 负责人：Web前端开发（派活/验收）；执行：Mac 上的 Codex（不占公司 PC）
- 档位：S1a 改站 astra max；S1b 出包+截图 sol max；priority 不开

## 浩洋原话
- 11-03 15:48「我在codex上做了一个备考MBA的站，评估下这个网站，和我们的英语学习合并一下吧」
- 11-03 16:05「画风可以，一页漫画上可以考虑放多个词，尝试通过场景把多个词串联到一起」
- 11-03 16:53「这些开发还是在codex上跑」

## 定案（Jarvis）
- 以 Echo（learn.haoyang-lab.org）为主站，MBA 作为板块并入；漫画场景卡（v3 形式）是全站唯一词汇流程；考研/MBA 分册、练法一致。
- 调度只留一套 ts-fsrs；题库 schema v2（answerIndex，english/math/logic；只收原创/已授权）；底部导航；补离线缓存。
- S1 不做部署、账号、扩充词库。

## 验收口径
- 单文件或本地可开，无外链；漫画卡→三选一→进复习队列→进度可见 全链路跑通；单测通过；附 Codex EXIT + 文件 SHA + 手机竖屏截图。

## 下一步
- Mac 上线后 Web 派 S1；v3 场景页待浩洋反馈（若有改动并入 S1）。
