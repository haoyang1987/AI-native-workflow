import re, html, markdown
from pathlib import Path
SRC = Path("/workspace/tasks/weekly_pull_2026W52/src")
OUT = Path("/workspace/tasks/weekly_pull_2026W52/weekly_report_2026-W52.html")

def md2html(p):
    t = p.read_text(encoding="utf-8")
    # drop the top-level title; the section heading replaces it
    t = re.sub(r"^# .*\n", "", t, count=1)
    # relative repo links -> plain text (they do not resolve outside the repo)
    t = re.sub(r"\[([^\]]+)\]\((?!https?://)[^)]+\)", r"\1", t)
    h = markdown.markdown(t, extensions=["tables", "sane_lists"])
    h = h.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    # mark the temporary control row
    h = h.replace("<td>临时对照</td>", '<td><span class="tag">临时对照</span></td>')
    h = h.replace("<td>缺安装记录</td>", '<td><span class="tag warn">缺安装记录</span></td>')
    return h

k1, k2, k3 = (md2html(SRC / p / "2026-W52.md") for p in ("K1", "K2", "K3"))

css = """
:root{--bg:#f5f6f8;--card:#fff;--ink:#1f2328;--muted:#5b6470;--line:#e3e6ea;--accent:#1f5fbf;--ask:#b45309;--askbg:#fff7ed;--note:#0f5132;--notebg:#eef8f1}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans CJK SC",sans-serif;font-size:15px;line-height:1.65;-webkit-text-size-adjust:100%}
.wrap{max-width:1080px;margin:0 auto;padding:20px 16px 48px}
header.top{background:linear-gradient(135deg,#1f3a68,#1f5fbf);color:#fff;border-radius:14px;padding:22px 22px 18px;margin-bottom:16px}
header.top h1{margin:0 0 6px;font-size:24px;line-height:1.3}
header.top .sub{opacity:.9;font-size:14px}
.badge{display:inline-block;background:#fbbf24;color:#3b2a00;font-weight:600;border-radius:999px;padding:2px 10px;font-size:13px;margin-left:6px;vertical-align:middle}
section{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px 20px;margin-bottom:16px}
h2{font-size:19px;margin:0 0 12px;padding-bottom:8px;border-bottom:2px solid var(--line)}
h3{font-size:16px;margin:20px 0 8px;color:#243b63}
p{margin:8px 0}
ul,ol{margin:6px 0 10px;padding-left:22px}
li{margin:3px 0}
code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.92em;background:#f0f2f5;border-radius:4px;padding:1px 5px}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.pcard{border:1px solid var(--line);border-radius:10px;padding:12px 14px;background:#fafbfc}
.pcard .name{font-weight:700;font-size:17px}
.pcard .st{font-size:13px;color:var(--muted);margin-top:2px}
.pcard ul{padding-left:18px;margin:8px 0 0;font-size:14px}
.ok{color:#166534;font-weight:600}.pend{color:var(--ask);font-weight:600}
.ask{border:1px solid #f3c58b;background:var(--askbg)}
.ask h2{border-color:#f3c58b;color:var(--ask)}
.ask ol{padding-left:22px}
.ask li{margin:8px 0}
.notes{border:1px solid #b7dfc4;background:var(--notebg)}
.notes h2{border-color:#b7dfc4;color:var(--note)}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:8px 0 12px;border:1px solid var(--line);border-radius:8px}
table{border-collapse:collapse;width:100%;font-size:13.5px;background:#fff}
th,td{border-bottom:1px solid var(--line);padding:6px 9px;text-align:left;vertical-align:top;white-space:nowrap}
th{background:#f0f3f8;font-weight:600;color:#243b63;position:sticky;top:0}
td[style*="right"],th[style*="right"]{text-align:right;font-variant-numeric:tabular-nums}
tbody tr:nth-child(even){background:#fafbfc}
td:not([style*="right"]){white-space:normal}
th:first-child,td:first-child{white-space:nowrap;min-width:0}
.tag{display:inline-block;background:#dbeafe;color:#1e40af;border-radius:4px;padding:0 6px;font-size:12px}
.tag.warn{background:#fee2e2;color:#991b1b}
.toc{font-size:14px;margin-top:10px}
.toc a{color:#fff;text-decoration:underline;margin-right:14px;white-space:nowrap}
.src{color:var(--muted);font-size:13px}
.hint{display:none;color:var(--muted);font-size:12.5px;margin:4px 0 0}
footer{color:var(--muted);font-size:12.5px;text-align:center;margin-top:8px}
@media (max-width:720px){
 body{font-size:14.5px}
 .wrap{padding:12px 8px 32px}
 header.top{padding:16px 14px;border-radius:10px}
 header.top h1{font-size:20px}
 section{padding:14px 12px;border-radius:10px}
 .cards{grid-template-columns:1fr}
 table{font-size:12.5px}
 th,td{padding:5px 7px}
 .hint{display:block}
}
"""

page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI 素材周报 2026-W52（12 月 21 日–27 日）</title>
<style>{css}</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <h1>AI 素材周报 · 2026-W52 <span class="badge">等待确认</span></h1>
  <div class="sub">统计窗口：2026-12-21 至 2026-12-27（北京时间）｜项目：K1、K2、K3｜抓数：2026-12-28 上午（北京时间）</div>
  <div class="toc"><a href="#overview">总览</a><a href="#ask">需确认的两件事</a><a href="#k2">K2 周报</a><a href="#k1">K1 状态</a><a href="#k3">K3 状态</a></div>
</header>

<section id="overview">
  <h2>总览</h2>
  <p>上周三份周报已写好并推到各自项目分支。K2 抓到了投放明细；K1 因为还没定包体，没有查数；K3 本地没有登记的方向标签，远端也没查。</p>
  <div class="cards">
    <div class="pcard"><div class="name">K1</div><div class="st pend">包体范围待补，未查询</div>
      <ul><li>未调用 AdClaw，未选取或合并任何包体</li><li>台账只有表头，待回填 0 条</li><li>分支 <code>project/K1</code> · <code>a8a3ba6</code></li></ul></div>
    <div class="pcard"><div class="name">K2</div><div class="st ok">已抓到投放明细</div>
      <ul><li>原始明细 4,199 行，4 批均未截断</li><li>本周启动广告涉及 39 个素材 ID；23–26 日合计花费 63,492.78，校准安装 10,103</li><li>门槛未定，只排名，不判输赢</li><li>分支 <code>project/K2</code> · <code>81b1e20</code></li></ul></div>
    <div class="pcard"><div class="name">K3</div><div class="st pend">本地标签筛选 0 行，远端未查</div>
      <ul><li>台账和创意单中没有已登记的 K3 方向标签</li><li>台账只有表头，待回填 0 条</li><li>分支 <code>project/K3</code> · <code>631ea57</code></li></ul></div>
  </div>
  <p class="src">三个项目的台账都只有表头，待回填 0 条只表示台账内没有待办，不能据此判断实际投放量。</p>
</section>

<section id="ask" class="ask">
  <h2>需要你确认的两件事</h2>
  <ol>
    <li><b>K1 包体范围：</b>本周 K1 要查哪些包体？可选 Global、当前军团包、历史军团包、PC，或其他你指定的包体。K1 项目规则写明包体不设默认值、不默认合并，确定后才能补抓。</li>
    <li><b>K3 方向标签与取数来源：</b>如果本周有已上线或仍在观察的 K3 素材，请给出正式方向标签，以及能按标签取数的来源。</li>
  </ol>
</section>

<section class="notes">
  <h2>看 K2 周报时注意</h2>
  <ul>
    <li><b>12 月 27 日缺成本：</b>27 日只有安装回传等 KPI，花费、展示和点击没有返回，所以前端排名只用 23–26 日的数据。本周启动的广告在 27 日回传 350 次安装，另有旧广告 1 次，都不进入 23–26 日的 IPM、CPI。</li>
    <li><b>3 秒播放率留空：</b>Facebook 扩展视图（<code>v_k2_agg_facebook_ext</code>）未授权，没有改用其他项目或基础表。</li>
    <li><b>67 个素材未匹配方向标签：</b>39 个本周 ID 和 35 个旧 ID 中有 7 个重合，去重后 67 个，在 K2 标签视图和有效绑定中都没有匹配到方向，暂时无法归到创意单或制作线路，也不判输赢。</li>
  </ul>
</section>

<section id="k2">
  <h2>K2 周报 2026-W52</h2>
  <p class="hint">表格较宽时，可左右滑动查看完整列。</p>
  <p class="src">以下为 <code>project/K2</code> 分支 <code>weekly/2026-W52.md</code> 原文，未改动数字。</p>
  {k2}
</section>

<section id="k1">
  <h2>K1 周报 2026-W52 · 状态与下一步</h2>
  <p class="src">以下为 <code>project/K1</code> 分支 <code>weekly/2026-W52.md</code> 原文。</p>
  {k1}
  <h3>下一步</h3>
  <p>等你指定 K1 包体范围后，按指定包体补抓 2026-W52 数据并更新周报；不默认合并包体。</p>
</section>

<section id="k3">
  <h2>K3 周报 2026-W52 · 状态与下一步</h2>
  <p class="src">以下为 <code>project/K3</code> 分支 <code>weekly/2026-W52.md</code> 原文。</p>
  {k3}
  <h3>下一步</h3>
  <p>如果你确认本周有已上线或仍在观察的 K3 素材，并给出正式方向标签和可按标签取数的来源，再按标签补抓；在此之前不借用其他项目查询。</p>
</section>

<footer>来源：haoyang1987/AI-native-workflow 项目分支 K1 <code>a8a3ba6</code>、K2 <code>81b1e20</code>、K3 <code>631ea57</code>，以及公司 PC 交付说明 STATUS.md。空白表示数据缺失、未成熟或无法计算，不代表 0。</footer>
</div>
</body>
</html>
"""
OUT.write_text(page, encoding="utf-8")
print(OUT, OUT.stat().st_size)
