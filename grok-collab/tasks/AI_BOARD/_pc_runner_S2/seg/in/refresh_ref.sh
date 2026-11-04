#!/usr/bin/env bash
# 生成看板 → 内容有变才 deploy → 记日志
set -u
cd /workspace/side-tools/ai-board
LOG=logs/refresh.log; mkdir -p logs
WR=/workspace/side-tools/eng-echo/echo-type-cf/node_modules/.bin/wrangler
ts(){ date '+%F %T UTC+8'; }
exec 9>/tmp/ai-board.lock; flock -n 9 || { echo "$(ts) skip: 上一轮还在跑" >>$LOG; exit 0; }
python3 gen_board.py build/index.html >/dev/null 2>>$LOG || { echo "$(ts) ERROR 生成失败" >>$LOG; exit 1; }
# 比较时去掉页脚生成时间那一行
norm(){ sed -E -e 's/生成时间 [0-9: -]+（UTC\+8）//' -e 's/（[0-9]+ (分钟|小时|天)前）//g' "$1" | sha256sum | cut -d' ' -f1; }
normj(){ python3 -c 'import json,sys,hashlib;d=json.load(open(sys.argv[1],encoding="utf-8"));d.pop("generated_at",None)
[t["lock"].pop("heartbeat_age_min",None) for t in d["tasks"] if t.get("lock")]
print(hashlib.sha256(json.dumps(d,sort_keys=True,ensure_ascii=False).encode()).hexdigest())' "$1"; }
new=$( (norm build/index.html; normj build/data.json) | sha256sum | cut -d' ' -f1); old=$(cat .last_deployed_hash 2>/dev/null || echo none)
if [ "$new" = "$old" ]; then echo "$(ts) 无变化，不部署 (hash ${new:0:12})" >>$LOG; exit 0; fi
cp build/index.html build/data.json public/
if out=$("$WR" deploy 2>&1); then
  ver=$(echo "$out" | grep -oE 'Version ID: [0-9a-f-]+' | head -1)
  echo "$new" > .last_deployed_hash
  echo "$(ts) 已部署 ${ver:-版本id未解析} (hash ${new:0:12})" >>$LOG
else echo "$(ts) ERROR deploy 失败: $(echo "$out"|tail -3|tr '\n' ' ')" >>$LOG; exit 1; fi
