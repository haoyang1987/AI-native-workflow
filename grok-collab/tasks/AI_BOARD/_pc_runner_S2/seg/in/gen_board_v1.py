#!/usr/bin/env python3
"""扫 /workspace/tasks 生成 AI 工作流任务看板（只读任务文件）。"""
import os, re, sys, html, glob, json
from datetime import datetime, timezone, timedelta
TZ = timezone(timedelta(hours=8))
ROOT = os.environ.get("TASKS_ROOT", "/workspace/tasks")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "public/index.html")
STALE_MIN, CARD_STALE_DAYS = 90, 5
NOW = datetime.now(TZ)
NA = "未写"
COLS = ["Codex 运行中", "等浩洋", "已交付", "暂停", "其他进行中"]

def rd(p):
    try:
        with open(p, encoding="utf-8-sig", errors="replace") as f: return f.read()
    except Exception: return ""

def clean(s, n=220):
    s = re.sub(r"\*\*|`", "", s).strip().lstrip("-").strip()
    return s if len(s) <= n else s[:n] + "…"

def field(txt, names, head=40):
    lines = txt.splitlines()[:head]
    for nm in names:
        for ln in lines:
            m = re.match(r"^\s*[-*]?\s*\**%s\**\s*[：:]\s*(.+)" % nm, ln)
            if m: return clean(m.group(1))
    return None

def section_first(txt, title_re):
    lines = txt.splitlines()
    for i, ln in enumerate(lines):
        if re.match(r"^#{1,4}\s*" + title_re, ln):
            for l2 in lines[i+1:]:
                if l2.startswith("#"): break
                if l2.strip(): return clean(l2)
    return None

def section_items(txt, title_re):
    lines, out = txt.splitlines(), []
    for i, ln in enumerate(lines):
        if re.match(r"^#{1,4}\s*" + title_re, ln):
            for l2 in lines[i+1:]:
                if l2.startswith("#"): break
                if l2.strip(): out.append(clean(l2, 300))
    return out

def parse_lock(p):
    t = rd(p)
    if not t: return None
    kv = {}
    for m in re.finditer(r"(?:^|\s)([A-Za-z_]+)=(\S+)", t): kv.setdefault(m.group(1), m.group(2))
    return kv

def pdt(s):
    if not s: return None
    s = re.sub(r"(\.\d{6})\d+", r"\1", s)
    try:
        d = datetime.fromisoformat(s)
        return d if d.tzinfo else d.replace(tzinfo=TZ)
    except Exception: return None

def fmt(d): return d.astimezone(TZ).strftime("%m-%d %H:%M") if d else NA
def ago(d):
    m = int((NOW - d).total_seconds() // 60)
    return f"{m} 分钟前" if m < 120 else (f"{m//60} 小时前" if m < 2880 else f"{m//1440} 天前")

tasks, warns, alerts = [], [], []
def alert(t, tid, text): warns.append(text); alerts.append(dict(type=t, task_id=tid, text=text))
def project_of(d, txt):
    m = re.search(r"项目[：:]\s*([^\s　|｜]+)", txt[:3000])
    if m:
        v = m.group(1)
        return "孵化" if "孵化" in v else v
    for pre, name in (("K2_","K2"),("INC_","孵化"),("NEO","NEO"),("ECHO","Echo"),("AI_","AI应用")):
        if d.startswith(pre): return name
    return None
def stage_of(col, s):
    if col == "暂停": return "暂停"
    if col == "已交付": return "已交付"
    if col == "Codex 运行中": return "Codex制作"
    for kw, st in (("实拖","浩洋实拖"),("创意","创意审"),("硬门|门禁|gate","门禁"),("Codex|改包|灰模|在做|建模|RUNNING","Codex制作"),("布局","布局图"),("方案","方案"),("选题","选题"),("信息|采集","信息")):
        if re.search(kw, s, re.I): return st
    return None
data_tasks = []

for d in sorted(os.listdir(ROOT)):
    p = os.path.join(ROOT, d)
    if d.startswith((".", "_")) or not os.path.isdir(p) or not os.path.isfile(os.path.join(p, "TASK.md")): continue
    txt = rd(os.path.join(p, "TASK.md"))
    status = field(txt, ["状态"]) or section_first(txt, r"状态")
    ver = field(txt, ["当前版本"]) or (section_first(txt, r"当前版本") if re.search(r"^#+\s*当前版本", txt, re.M) else None)
    if ver and re.match(r"^版本\s*[：:]", ver): ver = clean(re.sub(r"^版本\s*[：:]", "", ver))
    owner = field(txt, ["负责人"])
    nxt = section_first(txt, r"下一步") or field(txt, ["下一步"], head=10**6)
    lockp = os.path.join(p, "RUNNING.lock")
    lock = parse_lock(lockp) if os.path.isfile(lockp) else None
    files = [os.path.join(p, "TASK.md")] + ([lockp] if lock else []) + glob.glob(os.path.join(p, "STATUS_*.md")) + glob.glob(os.path.join(p, "EXIT*"))
    card_mtime = datetime.fromtimestamp(os.path.getmtime(os.path.join(p, "TASK.md")), TZ)
    last = max(datetime.fromtimestamp(os.path.getmtime(f), TZ) for f in files)
    exits = sorted(os.path.basename(f) for f in glob.glob(os.path.join(p, "EXIT*")))
    lstate, lockdesc, lock_running, hb = None, "无锁", False, None
    if lock:
        lstate = lock.get("state") or lock.get("status") or NA
        hb = pdt(lock.get("heartbeat") or lock.get("pc_lock_heartbeat") or lock.get("updated"))
        lock_running = lstate.upper() == "RUNNING"
        lockdesc = f"{lstate}" + (f"，心跳 {fmt(hb)}（{ago(hb)}）" if hb else "，心跳 未写")
        sess = lock.get("session")
        if lock_running and hb and (NOW - hb).total_seconds() > STALE_MIN*60:
            alert("residual_lock", d, f"{d}：RUNNING.lock 心跳已 {ago(hb)}，超 {STALE_MIN} 分钟，疑似残留锁")
        if lock_running and sess and sess not in txt:
            alert("lock_session_mismatch", d, f"{d}：锁会话 {sess[:13]}… 在 TASK.md 中未出现，锁与卡不符")
        if lock_running and not hb:
            alert("lock_no_heartbeat", d, f"{d}：RUNNING 锁没有心跳字段")
    if (NOW - card_mtime).days >= CARD_STALE_DAYS:
        alert("card_stale", d, f"{d}：TASK.md 已 {(NOW-card_mtime).days} 天未更新")
    s = (status or "") + " " + (ver or "") + " " + (lstate or "")
    if re.search(r"暂停|叫停", status or ""): col = "暂停"
    elif lock_running and hb and (NOW - hb).total_seconds() <= STALE_MIN*60: col = "Codex 运行中"
    elif re.search(r"待浩洋|等浩洋|AWAITING_HAOYANG", s): col = "等浩洋"
    elif re.search(r"FINISHED_PASS|DELIVERED|已交付|PASS", s): col = "已交付"
    else: col = "其他进行中"
    pend = section_items(txt, r"待浩洋(决定|拍板)")
    sts = [f for f in glob.glob(os.path.join(p, "STATUS*.md"))]
    ls = max(sts, key=os.path.getmtime) if sts else None
    hb_age = int((NOW - hb).total_seconds() // 60) if (lock and hb) else None
    pid = None
    if lock:
        for k in ("pid","wrapper_pid","pc_wrapper_pid","codex_pid"):
            if lock.get(k): pid = lock[k]; break
    data_tasks.append(dict(id=d, project=project_of(d, txt), status_column=col, stage=stage_of(col, s),
        version=ver, owner=owner, next_step=nxt, updated_at=last.isoformat(timespec="seconds"),
        stale_days=(NOW - card_mtime).days,
        lock=(dict(state=lstate, session=lock.get("session"), pid=pid, heartbeat_at=hb.isoformat(timespec="seconds") if hb else None,
            heartbeat_age_min=hb_age, residual=bool(lock_running and hb_age is not None and hb_age > STALE_MIN)) if lock else None),
        latest_status=(dict(file=os.path.basename(ls), mtime=datetime.fromtimestamp(os.path.getmtime(ls), TZ).isoformat(timespec="seconds"),
            excerpt=rd(ls).strip()[:400]) if ls else None),
        task_md_path=os.path.join(p, "TASK.md"), needs_haoyang=bool(col == "等浩洋" or section_items(txt, r"待浩洋(决定|拍板)")),
        status_text=status, pending_decisions=section_items(txt, r"待浩洋(决定|拍板)"), exit_flags=exits))
    tasks.append(dict(id=d, status=status or NA, ver=ver or NA, owner=owner or NA, next=nxt or NA,
        lock=lockdesc, last=fmt(last), card=fmt(card_mtime), exits=exits, col=col, pend=pend))

def e(x): return html.escape(x)
pend_html = "".join(f"<li><b>{e(t['id'])}</b>：{e(i)}</li>" for t in tasks for i in t["pend"]) + \
    "".join(f"<li><b>{e(t['id'])}</b>：{e(t['status'])}</li>" for t in tasks if t["col"]=="等浩洋" and not t["pend"])
cols_html = ""
for c in COLS:
    ts = [t for t in tasks if t["col"] == c]
    if c == "其他进行中" and not ts: continue
    cards = "".join(f"""<div class=card><div class=id>{e(t['id'])}</div>
<div><span class=k>状态</span>{e(t['status'])}</div><div><span class=k>当前版本</span>{e(t['ver'])}</div>
<div><span class=k>负责人</span>{e(t['owner'])}</div><div><span class=k>下一步</span>{e(t['next'])}</div>
<div><span class=k>锁</span>{e(t['lock'])}</div>{'<div><span class=k>EXIT</span>'+e(', '.join(t['exits']))+'</div>' if t['exits'] else ''}
<div class=t>最后更新 {t['last']}（卡 {t['card']}）</div></div>""" for t in ts)
    cols_html += f"<section><h2>{c} <small>{len(ts)}</small></h2>{cards}</section>"
counts = {c: sum(t["col"]==c for t in tasks) for c in COLS}
page = f"""<!doctype html><html lang=zh-CN><head><meta charset=utf-8><meta name=robots content="noindex,nofollow">
<meta name=viewport content="width=device-width,initial-scale=1"><meta http-equiv=refresh content=300><title>AI 工作流任务看板</title>
<style>body{{font:14px/1.5 system-ui,sans-serif;margin:16px;background:#f5f6f8;color:#222}}h1{{font-size:20px}}
.box{{background:#fff;border-radius:8px;padding:10px 16px;margin-bottom:12px}}.warn{{border-left:4px solid #e5533d}}.pend{{border-left:4px solid #f0a020}}
.cols{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}}section{{background:#e9ecf1;border-radius:8px;padding:8px}}
h2{{font-size:16px;margin:4px}}.card{{background:#fff;border-radius:6px;padding:8px;margin:8px 0;word-break:break-all}}.id{{font-weight:700}}
.k{{display:inline-block;min-width:4.5em;color:#888}}.t,footer{{color:#888;font-size:12px}}</style></head><body>
<h1>AI 工作流任务看板 <small>（{len(tasks)} 个任务）</small></h1>
<div class="box pend"><b>待浩洋拍板</b><ul>{pend_html or '<li>无</li>'}</ul></div>
<div class="box warn"><b>不一致提示</b><ul>{''.join(f'<li>{e(w)}</li>' for w in warns) or '<li>无</li>'}</ul></div>
<div class=cols>{cols_html}</div>
<footer>生成时间 {NOW.strftime('%Y-%m-%d %H:%M')}（UTC+8）· 数据源 {ROOT} · 解析不出写「未写」</footer>
<script type=application/json id=board-meta>{json.dumps(dict(total=len(tasks), counts=counts, ids=[t['id'] for t in tasks]), ensure_ascii=False)}</script>
</body></html>"""
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f: f.write(page)
print(json.dumps(dict(out=OUT, total=len(tasks), counts=counts, cols={t['id']:t['col'] for t in tasks}, warns=warns), ensure_ascii=False, indent=1))

DATA = dict(schema_version=1, generated_at=NOW.isoformat(timespec="seconds"), source_root=ROOT,
    stage_order=["信息","选题","方案","布局图","Codex制作","门禁","创意审","浩洋实拖","已交付","暂停"],
    status_columns=COLS, counts=counts, tasks=data_tasks, alerts=alerts)
with open(os.path.join(os.path.dirname(OUT), "data.json"), "w", encoding="utf-8") as f: json.dump(DATA, f, ensure_ascii=False, indent=1)
