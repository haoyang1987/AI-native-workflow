# LIBAPP 独立部署记录 · 10.83.30.27（Asia/Shanghai）

- 时间：2026-11-23 17:41 左右（北京时间）。远端日志时间为 09:41 UTC。
- 授权：t1250u 部署到 10.83.30.27；t1258u 确认 Mac 本地 HTTP 预览中 Into the Breach 页内可播；t1260u 批准把已授权事项推进到底。本轮用脚本完成，未新开 Codex 会话。
- 连接：用户 haoyang.zhao@10.83.30.27，已有密钥，StrictHostKeyChecking=yes，BatchMode。未使用别名 koa-adclaw（仍指向 10.83.28.41）。未改 SSH/ACL/防火墙，未用 sudo/docker，未开公网隧道或 Cloudflare。

## 主机与隔离

- 现场 hostname=`ip-10-83-30-27`，网卡仅 `10.83.30.27/25`（另有 docker0），不是 10.83.28.41。
- 新目录：`/home/haoyang.zhao/k2-ref-library-app`（本轮新建，权限 700，属主 haoyang.zhao）。未改 `/srv/koa-workflow-console`、`/home/haoyang.zhao/koa-workflow-console`。
- 端口：候选 8788 部署前 bind 核为空闲；现仅 `10.83.30.27:8788` 监听。8090 仍在 `10.83.30.27:8090`，部署前后正文 SHA 一致 `d5a5fc3f4e0818e5b73360c03035bbbdccbb20526f715f44379028941b386501`，9818 字节。
- 进程：用户级 systemd 单元 `k2-ref-library.service`（enabled + running）。Restart=on-failure。当前 MainPID 在重启测试后为 3032509（旧 3032365 已替换）。命令：`/usr/bin/python3 /home/haoyang.zhao/k2-ref-library-app/app/serve.py --bind 10.83.30.27 --port 8788`。
- 未执行 `loginctl enable-linger`（Linger=no，此操作通常要提权）。用户管理器当时已在运行。重启或该用户会话全部退出后，服务可能停；恢复用 `~/.config/systemd/user` 下该单元或目录内 `deploy/start.sh`，不要动 8090。

## 内容与接口

- SQLite sha256=`a1863dd3318b7f1c87d75cfd0b34fe9dcd317365ac5b9bf428bd4d91251bf44a`（与 S1 库一致，重启前后不变）。
- `http://10.83.30.27:8788/preview/` HTTP 200；`/api/catalog`：v8.3.2，方向 64、视频 207、日报 40、研究 4，索引 186，共 315。重启后再读一致。
- `/data/library.sqlite` 返回 404，库文件未当静态资源暴露。
- 直接用内网 IP 打开时，第三方 YouTube/B 站按设计不嵌入（避免把内网主机名交给第三方），显示原因并保留原链接。页内观看部署实例请在已连接内网的 Mac 使用 SSH 本地转发（不是公网隧道）：
  `ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:18788:10.83.30.27:8788 haoyang.zhao@10.83.30.27`
  然后打开 `http://127.0.0.1:18788/preview/`。本轮未常驻该转发。

## 播放核验（不再记为 0/3）

- 本地 HTTP：本轮在 Mac `http://127.0.0.1:8788/preview/` 脚本复验通过（后已关掉本轮临时进程，避免占端口）。
- Into the Breach（`v-itb-k2-growth` / `v-itb-k2-firepower`，原链接 https://www.youtube.com/watch?v=jkb4F7OuB0A）：t1258u 16:43 确认页内可播并附真实画面。本执行端无交互浏览器，未伪造重播截图。
- 其他 YouTube / B 站样本未在本轮取得实播画面；Mac 上 youtube-nocookie 与 player.bilibili 可解析且 HTTP 探活为 200，不得用 S1 沙箱 DNS 失败断言用户端不能播。原链接后备保留。
- 非全片源已过。

## 回滚

- 停止：`systemctl --user stop k2-ref-library.service`，需要时再 `disable`。
- 卸除前备份 `data/library.sqlite`，只删本应用目录与 `~/.config/systemd/user/k2-ref-library.service` 及 wants 符号链接。8090 与旧目录保持不动。
