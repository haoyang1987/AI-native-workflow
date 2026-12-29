# side-topics

个人社媒选题工作台（副业）。Cloudflare Worker + D1，域名拟定 `topics.haoyang-lab.org`，Access 只放行个人邮箱。

## 本地

```bash
export WRANGLER_CACHE_DIR=/tmp/wrangler-cache
export CLOUDFLARE_ACCOUNT_ID=338929e0ba2670d38e2584731e156a63
# use repo wrangler 4.156
../eng-echo/echo-type-cf/node_modules/.bin/wrangler d1 execute side-topics-db --local --file=./schema.sql
../eng-echo/echo-type-cf/node_modules/.bin/wrangler dev --local
```

## 接口

- `POST /intake` / `POST /api/intake`
- `GET /feed` `GET /topics/{id}`
- `GET /trends` `GET /issues/{date}`
- `PUT /feedback/{id}` `PUT /saved/{id}`
- cron：每 6 小时心跳

不接公司信源；Obsidian 笔记不进库。
