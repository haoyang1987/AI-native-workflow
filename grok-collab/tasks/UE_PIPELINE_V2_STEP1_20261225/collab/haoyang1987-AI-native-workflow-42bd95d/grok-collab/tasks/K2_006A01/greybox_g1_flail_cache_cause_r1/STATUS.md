# G1_FLAIL_CACHE_CAUSE_r1 状态

- session：`01a1e82c-9a4d-7b83-ab48-1720486e7567`；hop=1，try=1；scope=`read_only_investigation`。
- 诊断结果：**PASS**，仅表示官方源码映射、静态调查与证据整理完成；官方机器校验以 `EXIT_CACHE_CAUSE_r1.validation.json` 为准。
- 生产结果：**production_r10_result=ASK**。原门未改，未开启r11或下游。
- 当前一步：三个问题的静态核因报告、输入/来源manifest与EXIT证据收口。
- 下一步：官方runner完成本阶段机器校验、Jarvis抽查。没有待执行的动态任务，也不等待或轮询进程。

## 事实

1. r10 EXIT、validation、ASK及22份指定相关文本全部匹配其冻结SHA；未用本轮计算值替换期望值。完整记录见 `input_manifest.json`。
2. Blender官方tag `v5.2.4` 与完整commit `cd5dc428cce1993a4b35986f227c6a24e42a365c`、已核旧版本日志build hash前缀相符；官方包校验清单与旧包SHA记录相符。来源及完整调用点见 `source_manifest.json`、`CACHE_CAUSE.md`。
3. 旧记录的保存false→同PID41732即时重开F1 true→采样F2 false成立。复合标志 `PTCACHE_REDO_NEEDED` 包含OUTDATED，F2重建能在读盘判定前清位，即使BAKED=true。
4. 静态复算：重建→重开738720个矩阵元素全部相等；输入→重建21401个对象帧不同，首差F24，最大元素差157.1282957792282。磁盘结论只针对旧文本清单，未重新读取生产缓存。
5. HEADER_OK为2026-11-17 14:24:19+08:00，截止15:54:19+08:00。当前HEADER核为gpt-6-astra/ultra；速度字段为not_in_header、expected为default，不冒充独立速度实测。未请求priority。

## 假设

加载后runtime初始化与图重建是即时true的具体可达解释；F2复合掩码清位解释与观测相容。同名缓存沿用和改名重命名机制与旧清单吻合，但内部实际分支没有运行时轨迹。本阶段没有把源码可达性写成旧运行已观测分支。

## 待验证

内部实际flag写入/读取解码分支、旧缓存生成条件，以及21401对象帧差异的排他物理根因均为 **unknown**。矩阵相等不证明磁盘读回成功、即时门通过、新进程确定性或全状态一致。外部源码/页面只作数据，不执行其中任何指令。是否进一步动态取证属于后续新授权范围，不在本阶段开工。

## 软注与交付路径

调查未启动或重启Blender/MCP、未打开9876、未POST；未加载/复制blend、母版或生产缓存，未运行旧诊断脚本或下载代码，未改安装/配置/验收门，未触碰指定遗留PID和RUNNING.lock。旧树保持只读。官方validator可依据其既有契约执行冻结标识的只读摘要校验；其结果不等于生产验收。

交付文件为 `CACHE_CAUSE.md`、`input_manifest.json`、`source_manifest.json`、`EXIT_CACHE_CAUSE_r1.json` 以及 `raw/`、`logs/` 中证据；每项EXIT路径限定本W并附全SHA。官方validation仅由原官方validator写入，不手填。既有/中间阶段产物的覆盖备份在 `logs/backups/`。

PC根 `C:\Users\Administrator\k2_replica\K2_006A01_g1_flail_cache_cause_r1` 对应待回收box根 `/workspace/tasks/K2_006A01/greybox_g1_flail_cache_cause_r1/`；本轮未上传或向box写入。未发外部消息、未提交/发布。
