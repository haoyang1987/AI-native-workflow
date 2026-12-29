# 本轮访问实测记录（非认证凭据）

2026-11-25，北京时间，本轮19时段。完整原生调用/审批返回保存在会话工具记录；此文件为准确转录摘要，不是伪造CLI原始JSON。

- 当前工具目录未发现可用飞书连接器。
- 原生ListMachines返回Mac在线：1c4e281f-300d-4b31-ae1e-6f044a08cd59，HaoyangMacBook Pro。
- 原生Mac Shell确认公共CLI：/Users/zhaohaoyang/.local/bin/lark-cli，1.0.96。
- 已读公开help：im +chat-messages-list、im +chat-search、docs。
- 已实际执行三个公开只读查询，query分别为SLG线上及新品监控、竞品发行数据信息同步群、新品：
  `lark-cli im +chat-search --as user --query <上述query> --page-all --page-limit 3`
- 三个查询都返回rc=3，ok:false，identity:user，error.type:authentication，subtype:token_missing，need_user_authorization；未取得实时群消息。未断言token过期或何种存储出错，返回值只证明当前调用缺用户授权。
- 没有尝试bot冒充用户、提取凭据、使用浏览器调试端口/私有API或重放会话。没有发送、写表或登录。
- 继续工作用的是11/25及更早已成功采集的本地导出；不是借11/11失败快照假定现在不可读。
