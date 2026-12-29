#!/usr/bin/env bash
# AI BOARD S2（只读看板）：s2/gen_board.py 读 /workspace/tasks → build/data.json + s2/index.html 模板
# → 内容有变（或距上次部署 ≥60 分钟，刷新时长显示）才 deploy → 记日志
# 2026-11-05 切到 S2；旧 v0 文字版脚本备份在 backup_v0_20261105/
set -u
cd /workspace/side-tools/ai-board
LOG=logs/refresh.log; mkdir -p logs build
WR=/workspace/side-tools/eng-echo/echo-type-cf/node_modules/.bin/wrangler
ts(){ date '+%F %T UTC+8'; }
exec 9>/tmp/ai-board.lock; flock -n 9 || { echo "$(ts) skip: 上一轮还在跑" >>$LOG; exit 0; }
python3 s2/gen_board.py --root /workspace/tasks --out-dir build >/dev/null 2>>$LOG || { echo "$(ts) ERROR S2 生成失败" >>$LOG; exit 1; }
rm -rf build/tasks; python3 s2/render_cards.py build >/dev/null 2>>$LOG || { echo "$(ts) ERROR 任务卡渲染失败" >>$LOG; exit 1; }
cp s2/index.html build/index.html
# 比较时去掉生成时间和随时间增长的分钟数
normj(){ python3 -c 'import json,sys,hashlib
d=json.load(open(sys.argv[1],encoding="utf-8"))
def s(o):
    if isinstance(o,dict): return {k:s(v) for k,v in o.items() if k not in ("generated_at","age_min","heartbeat_age_min")}
    if isinstance(o,list): return [s(v) for v in o]
    return o
print(hashlib.sha256(json.dumps(s(d),sort_keys=True,ensure_ascii=False).encode()).hexdigest())' "$1"; }
new=$( (sha256sum build/index.html | cut -d' ' -f1; normj build/data.json; find build/tasks -type f -print0 | sort -z | xargs -0 sha256sum) | sha256sum | cut -d' ' -f1); old=$(cat .last_deployed_hash 2>/dev/null || echo none)
stale=0; [ -f .last_deployed_hash ] && [ -n "$(find .last_deployed_hash -mmin +60)" ] && stale=1
if [ "$new" = "$old" ] && [ $stale = 0 ]; then echo "$(ts) 无变化，不部署 (hash ${new:0:12})" >>$LOG; exit 0; fi
rm -rf public/tasks; cp -r build/index.html build/data.json build/tasks public/
if out=$("$WR" deploy 2>&1); then
  ver=$(echo "$out" | grep -oE 'Version ID: [0-9a-f-]+' | head -1)
  echo "$new" > .last_deployed_hash
  echo "$(ts) 已部署 S2 ${ver:-版本id未解析} (hash ${new:0:12}$([ $stale = 1 ] && [ "$new" = "$old" ] && echo '，定时刷新时长'))" >>$LOG
else echo "$(ts) ERROR deploy 失败: $(echo "$out"|tail -3|tr '\n' ' ')" >>$LOG; exit 1; fi
