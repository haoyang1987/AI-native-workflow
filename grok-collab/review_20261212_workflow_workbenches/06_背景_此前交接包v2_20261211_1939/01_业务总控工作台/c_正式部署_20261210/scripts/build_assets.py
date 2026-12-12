#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "index.html.src"
OUT_HTML = ROOT / "index.html"
DB_PATH = ROOT / "data" / "workbench.sqlite"


def extract_snapshot(html: str) -> dict:
    m = re.search(
        r'<script type="application/json" id="snapshot">(.*?)</script>',
        html,
        re.S,
    )
    if not m:
        raise SystemExit("snapshot not found")
    return json.loads(m.group(1))


def seed_db(db: dict) -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(
        """
        CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
        CREATE TABLE items (
          id TEXT PRIMARY KEY,
          date TEXT NOT NULL,
          title TEXT NOT NULL,
          source TEXT,
          product TEXT,
          company TEXT,
          lane TEXT,
          tags_json TEXT NOT NULL DEFAULT '[]',
          source_key TEXT,
          links_json TEXT NOT NULL DEFAULT '[]',
          summary TEXT,
          detail TEXT,
          why TEXT,
          group_name TEXT,
          origin TEXT,
          time TEXT,
          media TEXT,
          score INTEGER,
          gap TEXT,
          verified INTEGER NOT NULL DEFAULT 1,
          is_test INTEGER NOT NULL DEFAULT 0,
          created_at TEXT NOT NULL
        );
        CREATE TABLE media (id TEXT PRIMARY KEY, data_url TEXT NOT NULL);
        CREATE TABLE events (id TEXT PRIMARY KEY, payload_json TEXT NOT NULL);
        CREATE TABLE runs (id TEXT PRIMARY KEY, payload_json TEXT NOT NULL);
        CREATE TABLE dates (date TEXT PRIMARY KEY);
        CREATE TABLE observations (
          id TEXT PRIMARY KEY,
          item_id TEXT NOT NULL,
          channel TEXT NOT NULL,
          observed_at TEXT NOT NULL,
          note TEXT,
          FOREIGN KEY(item_id) REFERENCES items(id) ON DELETE CASCADE
        );
        CREATE TABLE feedback (
          item_id TEXT PRIMARY KEY,
          judgment TEXT NOT NULL,
          updated_at TEXT NOT NULL
        );
        CREATE TABLE audit_log (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          at TEXT NOT NULL,
          message TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_obs_item_time ON observations(item_id, observed_at);
        CREATE INDEX IF NOT EXISTS idx_items_date ON items(date);
        """
    )
    created = "2026-12-10 22:00:00 Asia/Shanghai"
    conn.execute(
        "INSERT INTO meta(key,value) VALUES(?,?)",
        ("snapshot_date", db.get("date") or "2026-12-10"),
    )
    conn.execute(
        "INSERT INTO meta(key,value) VALUES(?,?)",
        ("heat_metric", "independent_channels"),
    )
    conn.execute(
        "INSERT INTO meta(key,value) VALUES(?,?)",
        ("demo_trends_removed", "true"),
    )
    conn.execute(
        "INSERT INTO meta(key,value) VALUES(?,?)",
        ("collector_placeholder", "ready"),
    )
    for item in db.get("items", []):
        conn.execute(
            """
            INSERT INTO items(
              id,date,title,source,product,company,lane,tags_json,source_key,
              links_json,summary,detail,why,group_name,origin,time,media,score,gap,
              verified,is_test,created_at
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """,
            (
                item["id"],
                item.get("date") or "2026-12-10",
                item.get("title") or "",
                item.get("source") or "",
                item.get("product") or "",
                item.get("company") or "",
                item.get("lane") or "",
                json.dumps(item.get("tags") or [], ensure_ascii=False),
                item.get("sourceKey") or "",
                json.dumps(item.get("links") or [], ensure_ascii=False),
                item.get("summary") or "",
                item.get("detail") or item.get("summary") or "",
                item.get("why") or "",
                item.get("group"),
                item.get("origin") or "",
                item.get("time") or "",
                item.get("media") or "",
                item.get("score"),
                item.get("gap") or "",
                1,
                0,
                created,
            ),
        )
    for mid, data_url in (db.get("media") or {}).items():
        conn.execute("INSERT INTO media(id, data_url) VALUES (?,?)", (mid, data_url))
    for ev in db.get("events") or []:
        conn.execute(
            "INSERT INTO events(id, payload_json) VALUES (?,?)",
            (ev["id"], json.dumps(ev, ensure_ascii=False)),
        )
    for run in db.get("runs") or []:
        conn.execute(
            "INSERT INTO runs(id, payload_json) VALUES (?,?)",
            (run["id"], json.dumps(run, ensure_ascii=False)),
        )
    for d in db.get("dates") or []:
        conn.execute("INSERT OR IGNORE INTO dates(date) VALUES (?)", (d,))
    conn.execute(
        "INSERT INTO audit_log(at, message) VALUES (?,?)",
        (created, "正式库种子：导入旧 SLG 创意库归档条目；已剔除演示热度指数。"),
    )
    conn.commit()
    n = conn.execute("SELECT COUNT(*) FROM items").fetchone()[0]
    conn.close()
    print(f"seeded {DB_PATH} items={n} trends_seeded=0")


RANKING_BLOCK = r"""function ranking(windowKey) {
  if (!db.trends || !db.trends.length || !(db.observation_count > 0)) {
    return [];
  }
  return db.trends.map(row => {
    const values = row[windowKey] || [];
    const heatKey = windowKey === "d7" ? "channel_count_d7" : "channel_count_d2";
    const deltaKey = windowKey === "d7" ? "delta_channels_d7" : "delta_channels_d2";
    const heat = row[heatKey] != null ? row[heatKey] : (values.length ? values.at(-1) : 0);
    const deltaVal = row[deltaKey] != null ? row[deltaKey] : (values.length ? values.at(-1) - values[0] : 0);
    return {row, item: base.get(row.id), values, heat, delta: deltaVal};
  }).filter(r => r.item).sort((a,b)=>b.heat-a.heat||a.item.id.localeCompare(b.item.id));
}
function delta(rank) {return '<span class="delta'+(rank.delta<0?' fall':'')+'" title="后半窗口新增独立发布频道数">'+(rank.delta>0?'↑ +':rank.delta<0?'↓ ':'±')+rank.delta+' 频道</span>';}
function topPanel() {
  const list = ranking("d2").slice(0,5);
  if (!list.length) {
    return '<section class="panel hot-panel" aria-labelledby="hot-title"><div class="section-head hot-head"><h2 class="panel-title" id="hot-title">'+icon("focus")+'当前热点<span class="hot-caption">近 48 小时 · 正式观测</span></h2><a class="inline-link" href="#trends">完整榜单'+icon("arrow")+'</a></div>'+
      empty("还没有正式观测","热点主排序按窗口内独立发布频道数；涨跌看后半窗口新增独立频道数。库中尚无正式观测，不显示演示指数。")+
      note("旧归档素材仍可在精选与全部动态中阅读；演示用 0–100 指数已移除。")+'</section>';
  }
  const first=list[0], item=first.item;
  return '<section class="panel hot-panel" aria-labelledby="hot-title"><div class="section-head hot-head"><h2 class="panel-title" id="hot-title">'+icon("focus")+'当前热点<span class="hot-caption">近 48 小时 · 独立频道数</span></h2><a class="inline-link" href="#trends">完整榜单'+icon("arrow")+'</a></div><div class="hot-body">'+
    action("rank-detail",poster(item)+'<span class="cover-top"><span class="cover-rank">NO. 01</span><span class="frame">独立频道 <b>'+first.heat+'</b></span></span><span class="cover-copy"><span class="cover-kicker">'+esc(item.product)+'</span><strong>'+esc(item.title)+'</strong><small>'+icon("film")+'正式观测</small></span>',item.id,"cover-story")+
    '<div class="top-list">'+list.slice(1).map((r,i)=>action("rank-detail",'<span class="rank-no">'+String(i+2).padStart(2,"0")+'</span><span class="top-text"><strong>'+esc(r.row.short)+'</strong><small>'+esc(r.item.product)+' · '+esc((r.item.tags||[])[0]||"")+'</small></span>'+spark(r.values)+'<span class="heat">'+r.heat+'</span>',r.item.id,"top-row")).join("")+'</div></div></section>';
}
function spark"""

OLD_SUBMIT = r"""main.addEventListener("submit",event=>{
  if(event.target.id!=="manual-form")return;
  event.preventDefault();
  const form=event.target, input=new FormData(form), title=String(input.get("title")||"").trim(), url=safeURL(String(input.get("url")||"").trim());
  const status=document.getElementById("manual-status");
  if(!title||!url){status.textContent="请填写标题与有效的 HTTP 或 HTTPS 公开链接。";return;}
  const normalize=raw=>{const u=new URL(raw);u.hash="";return u.href;};
  if(allItems().some(i=>linksOf(i).some(l=>normalize(l.url)===normalize(url)))){status.textContent="该原链已在本机索引中。";return;}
  state.manual.unshift({id:"manual-"+crypto.randomUUID(),title,date:localDate(),time:"",source:"人工补录",sourceKey:"manual",lane:"行业资讯",tags:["待核验"],product:new URL(url).hostname,company:"",links:[{label:"打开补录原链",url}],summary:"人工补录的公开线索，内容与出处待核验。",why:"核对原文后再决定是否选用。",origin:"本机手动补录",score:null});
  audit("补录公开链接 · "+title);save();form.reset();
  status.textContent=storageOK?"已保存。可前往「全部动态」按标题查找。":"已添加到本次会话。";
});
render();
</script>"""

NEW_SUBMIT = r"""main.addEventListener("submit",async event=>{
  if(event.target.id!=="manual-form")return;
  event.preventDefault();
  const form=event.target, input=new FormData(form), title=String(input.get("title")||"").trim(), url=safeURL(String(input.get("url")||"").trim());
  const status=document.getElementById("manual-status");
  if(!title||!url){status.textContent="请填写标题与有效的 HTTP 或 HTTPS 公开链接。";return;}
  status.textContent="正在写入服务器…";
  try{
    const res=await fetch("/api/ingest",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({title,url})});
    const body=await res.json();
    if(res.status===409){status.textContent="该原链已在库中（"+body.id+"）。";return;}
    if(!res.ok){status.textContent="补录失败："+(body.error||res.status);return;}
    const snap=await fetch("/api/snapshot",{cache:"no-store"}).then(r=>r.json());
    db.items=snap.items; db.trends=snap.trends||[]; db.observation_count=snap.observation_count||0;
    db.dates=snap.dates||db.dates; db.runs=snap.runs||db.runs;
    base.clear(); db.items.forEach(item=>base.set(item.id,item));
    audit("补录公开链接 · "+title+" · 已写入 SQLite"); save(); form.reset();
    status.textContent="已写入服务器。可前往「全部动态」刷新查看。";
    view="stream"; location.hash="stream"; render();
  }catch(err){status.textContent="补录失败："+err;}
});
(async function(){
  try{
    const res=await fetch("/api/snapshot",{cache:"no-store"});
    if(res.ok){
      const snap=await res.json();
      db.items=snap.items||db.items; db.media=snap.media||db.media;
      db.events=snap.events||db.events; db.runs=snap.runs||db.runs;
      db.dates=snap.dates||db.dates; db.trends=snap.trends||[];
      db.observation_count=snap.observation_count||0; db.date=snap.date||db.date;
      if(snap.feedback) state.feedback={...state.feedback,...snap.feedback};
      base.clear(); db.items.forEach(item=>base.set(item.id,item));
    }
  }catch(err){console.warn("snapshot refresh failed",err);}
  render();
})();
</script>"""


def patch_html(html: str, db: dict) -> str:
    html = html.replace("connect-src 'none';", "connect-src 'self';")
    html = html.replace(
        "<title>总控工作台 · 今日精选</title>",
        "<title>总控工作台 · 正式服务</title>",
    )
    html = html.replace(
        'const key = "fielddesk.company.prototype.v1";',
        'const key = "fielddesk.company.formal.v1";',
    )

    formal_snap = dict(db)
    formal_snap["trends"] = []
    formal_snap["observation_count"] = 0
    formal_snap["heat_metric"] = "independent_channels"
    formal_snap["heat_note"] = (
        "主排序=窗口内独立发布频道数；涨跌=后半窗口新增独立频道数。无 0–100 综合指数。"
    )
    formal_snap["learning"] = {
        "mode": "obsidian_only",
        "note": "每日学习原文只留在 Obsidian，不写入公司服务器数据库。",
        "items": [],
    }
    snap_json = json.dumps(formal_snap, ensure_ascii=False, separators=(",", ":"))
    html = re.sub(
        r'<script type="application/json" id="snapshot">.*?</script>',
        '<script type="application/json" id="snapshot">' + snap_json + "</script>",
        html,
        count=1,
        flags=re.S,
    )

    html = re.sub(
        r"function ranking\(windowKey\) \{.*?\nfunction spark",
        RANKING_BLOCK,
        html,
        count=1,
        flags=re.S,
    )

    # trendPage: guard empty list before first.item access
    old_tp = "function trendPage() {\n  const list=ranking(period), first=list[0], item=first.item;"
    new_tp = (
        "function trendPage() {\n"
        "  const list=ranking(period);\n"
        "  const head=heading(\"热点榜\",'<p>按市场竞品的新品、素材和试玩事件，查看一段时间内的变化。</p>')+"
        "'<div class=\"view-controls\">'+segmented(\"trend-mode\",[[\"items\",\"素材 / 事件热度\"],[\"companies\",\"按竞对公司\"]],trendMode,\"榜单维度\")+"
        "segmented(\"period\",[[\"d2\",\"近 48 小时\"],[\"d7\",\"近 7 天\"]],period,\"时间窗口\")+'</div>';\n"
        "  const legend=note(\"主排序：窗口内<strong>独立发布频道数</strong>；涨跌：后半窗口<strong>新增独立频道数</strong>。"
        "无 0–100 综合指数。无正式观测时不展示榜单。\",true);\n"
        "  if(!list.length){return head+empty(\"还没有正式观测\",\"库中尚无窗口内的独立发布频道观测，因此不显示演示热度。归档素材请看精选 / 全部动态。\")+legend;}\n"
        "  const first=list[0], item=first.item;"
    )
    if old_tp not in html:
        raise SystemExit("trendPage start not found")
    html = html.replace(old_tp, new_tp, 1)
    # remove duplicate head/legend that originally followed
    dup = (
        '  const head=heading("热点榜",\'<p>按市场竞品的新品、素材和试玩事件，查看一段时间内的变化。</p>\')+'
        "'<div class=\"view-controls\">'+segmented(\"trend-mode\",[[\"items\",\"素材 / 事件热度\"],[\"companies\",\"按竞对公司\"]],trendMode,\"榜单维度\")+"
        "segmented(\"period\",[[\"d2\",\"近 48 小时\"],[\"d7\",\"近 7 天\"]],period,\"时间窗口\")+'</div>';\n"
        "  const legend=note(\"公开素材取自既有归档。<strong>指数与折线为窗口演示值</strong>，涨跌按窗口首末两点计算。内部周报有原件时在周报页只读引用。\",true);\n"
    )
    if dup not in html:
        # maybe note already partially changed - try original only
        raise SystemExit("trendPage duplicate head not found")
    html = html.replace(dup, "", 1)

    replacements = [
        ("公开素材归档 · 热度示例", "正式观测 · 独立发布频道数"),
        ("走势 · 指数 · 窗口变化", "走势 · 独立频道数 · 窗口变化"),
        ("按各公司最高示例指数排序", "按各公司最高独立频道数排序"),
        ("最高示例指数", "最高独立频道数"),
        ("近 48 小时 · 热度示例", "近 48 小时 · 正式观测"),
        ("示例热度", "独立频道"),
        (
            'title="演示指数相对窗口首个观测点的变化"',
            'title="后半窗口新增独立发布频道数"',
        ),
        (
            "此条采用公开素材归档。榜单指数为原型分时演示值，素材归档日期见上方来源。",
            "此条为公开素材归档。热点仅在有正式观测时按独立频道数排序；演示指数已移除。",
        ),
        (
            "补录后以「未核验」进入本机全部动态，核验前保留原始出处。",
            "补录后写入公司服务器 SQLite，以「未核验」进入全部动态；刷新即可看到，无需重新部署页面。",
        ),
        (">保存到本机</button>", ">保存到服务器</button>"),
        (
            "历史运行记录</h2><p>旧包内的历史记录，本次原型未发起采集。</p>",
            "历史运行记录</h2><p>旧包归档记录。定时采集位已预留（collector_placeholder=ready），正式部署未启动大规模新爬。</p>",
        ),
        (
            "原文与历史归档保存在个人 Obsidian 仓库。此处仅提供本机入口。",
            "原文与历史归档只保存在个人 Obsidian 仓库，不写入公司服务器数据库。此处仅提供本机入口。",
        ),
        (
            "反馈、收藏与已读状态保存在当前浏览器，可在同一路径重新打开后回看。",
            "收藏与已读仍可在浏览器本地回看；浩洋反馈会同步写入服务器库。选项仅：理解一致 / 不一致 / 换方向 / 已用过。",
        ),
    ]
    for a, b in replacements:
        if a not in html:
            raise SystemExit(f"missing replace target: {a[:40]}")
        html = html.replace(a, b)

    # feedback sync
    fb_old = 'state.feedback[item.id]=judgments[Number(button.dataset.choice)];\n    audit("反馈 · "+item.title+" · "+state.feedback[item.id]);save();'
    # find exact feedback assignment
    idx = html.find("state.feedback[item.id]=")
    if idx < 0:
        raise SystemExit("feedback assign not found")
    # print context via search
    m = re.search(
        r"state\.feedback\[item\.id\]=judgments\[Number\(button\.dataset\.choice\)\];\s*audit\(\"反馈 · \"\+item\.title\+\" · \"\+state\.feedback\[item\.id\]\);save\(\);",
        html,
    )
    if not m:
        # try compacted
        m = re.search(
            r"state\.feedback\[item\.id\]=judgments\[Number\(button\.dataset\.choice\)\];.*?save\(\);",
            html,
            re.S,
        )
        if not m:
            raise SystemExit("feedback pattern not found")
        old = m.group(0)
        html = html.replace(
            old,
            old.rstrip(";")
            + '; fetch("/api/feedback",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({item_id:item.id,judgment:state.feedback[item.id]})}).catch(()=>{});',
            1,
        )
    else:
        html = html.replace(
            m.group(0),
            m.group(0)
            + '\n    fetch("/api/feedback",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({item_id:item.id,judgment:state.feedback[item.id]})}).catch(()=>{});',
            1,
        )

    if OLD_SUBMIT not in html:
        raise SystemExit("submit handler not found exactly")
    html = html.replace(OLD_SUBMIT, NEW_SUBMIT, 1)
    return html


def main() -> None:
    html = SRC.read_text(encoding="utf-8")
    db = extract_snapshot(html)
    print("source items", len(db.get("items", [])), "demo trends", len(db.get("trends", [])))
    seed_db(db)
    out = patch_html(html, db)
    OUT_HTML.write_text(out, encoding="utf-8")
    print("wrote", OUT_HTML, "bytes", OUT_HTML.stat().st_size)
    assert "connect-src 'self'" in out
    assert "还没有正式观测" in out
    assert "/api/ingest" in out
    assert "fielddesk.company.formal.v1" in out
    snap = extract_snapshot(out)
    assert snap.get("trends") == []
    assert snap.get("observation_count") == 0
    # ensure old demo heat series not present in snapshot trends
    assert "94" not in json.dumps(snap.get("trends"))
    print("patch ok")


if __name__ == "__main__":
    main()
