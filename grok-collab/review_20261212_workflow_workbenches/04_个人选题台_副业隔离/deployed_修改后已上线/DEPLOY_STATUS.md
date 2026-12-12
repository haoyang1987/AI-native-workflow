# side-topics deploy status · 2026-12-10 Asia/Shanghai

## Done
- Code at `/workspace/side-tools/side-topics/`
- Schema, Worker APIs, UI (empty-state), cron heartbeat stub
- Local acceptance: intake → feed → feedback/saved → cleanup OK
- Existing workers untouched: echo-learn, ai-board, australia-handbook-tem1

## Blocked (API token permissions)
- D1 list/create: HTTP 401 Authentication error
- Access app create: HTTP 403 auth.forbidden
- Therefore: no remote D1, no Access lock, **custom domain not bound** (would be public)

## Needed on token (or Cloudflare connector re-auth)
1. Account · D1 · Edit
2. Account · Access: Apps and Policies · Edit (Zero Trust)
Token id (verify): 7e91f3bc46faa8bdb3b4963f66149ce0 · account 338929e0ba2670d38e2584731e156a63

Allow email for Access (same as board): zhaohaoyang1987@gmail.com · session 720h

## After permissions
`scripts/deploy.sh` → D1 `side-topics-db` + Worker `side-topics` + `topics.haoyang-lab.org` + Access

## Chosen URL
`https://topics.haoyang-lab.org` (浩洋未另指定时我们选的)

## 2026-12-11 16:35 Asia/Shanghai · 已上线
- 浩洋给「编辑 Cloudflare Workers」令牌补了权限；D1 列表 200。
- D1 side-topics-db 已建：4cce5249-bb5f-4294-998a-ca8fc5f1a1f2，schema 已应用到远端。
- Worker side-topics 已部署，版本 eac5f135-fe9f-4ba9-9bb5-0763036bcd18；workers.dev 与预览关闭。
- Access 应用 side-topics（0976c36f-1e9a-400d-b6c6-8980131da3ee）保护 topics.haoyang-lab.org，只放行 zhaohaoyang1987@gmail.com，会话 720h。
- 自定义域 topics.haoyang-lab.org 已绑定 side-topics。
- 匿名访问 3 次均 302 到 Cloudflare Access 登录页。登录后的页面未代为验证，等浩洋本人登录验收。
- learn / board 未动。
