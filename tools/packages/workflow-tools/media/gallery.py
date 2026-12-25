"""Generate the local review gallery from immutable media receipts and current gate decisions."""
import argparse
import html
import json
from pathlib import Path
from urllib.parse import quote



def gallery(root, reviews=None):
    out=Path(root).resolve()
    matrix=json.loads((out/"matrix.json").read_text())
    rows=json.loads(Path(reviews).read_text())["items"] if reviews else {}
    esc=lambda x:html.escape(str(x),quote=True)
    def href(file):
        return esc(quote(str(Path(file).resolve().relative_to(out))))
    def render(i):
        qa=json.loads(Path(i["qa"]).read_text())
        review=rows.get(i["id"],{"status":"PENDING_HUMAN_REVIEW"})
        status=review.get("status","PENDING_HUMAN_REVIEW")
        detail=" · ".join(f"{k} {v}" for k,v in (review.get("scores") or {}).items())
        notes=review.get("edits",review.get("instructions",[]))
        if not isinstance(notes,list): notes=[notes]
        decision=esc(status)+(" · "+esc(detail) if detail else "")
        if review.get("reason"): decision += " · "+esc(review["reason"])
        flags=" ".join('<span class="'+('ok' if v['pass'] else 'bad')+'">'+esc(k)+(' ✓' if v['pass'] else ' ×')+'</span>' for k,v in qa["checks"].items())
        return f"""<article><h3><label><input type="checkbox" data-id="{esc(i['id'])}"> {esc(i['rig'])} · {esc(i['lang'])}</label></h3>
<a href="{href(i['path'])}"><img loading="lazy" src="{href(qa['contact_sheet'])}" alt="首帧、3秒、中段、CTA"></a>
<p>{flags}</p><p>{decision}</p><p>{esc(' · '.join(str(n) for n in notes))}</p>
<a href="{href(i['qa'])}">逐项质检与 OCR</a></article>"""
    cards=[]
    for master in dict.fromkeys(i["master"] for i in matrix["items"]):
        cards.append("<section><h2>"+esc(master)+"</h2><div class='grid'>"+"".join(render(i) for i in matrix["items"] if i["master"]==master)+"</div></section>")
    page="""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>K2_007A01 · Staging</title><style>body{background:#101a23;color:#eaf0ed;font:16px system-ui;margin:auto;max-width:1450px;padding:2vw}h1{font-size:clamp(28px,4vw,56px)}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,490px),1fr));gap:12px}article{border:1px solid #314958;border-radius:12px;padding:12px;background:#182a35}article h3{margin:2px 0 8px}article p{margin:8px 0}span{display:inline-block;margin:2px;padding:3px 6px;border-radius:4px}.ok{background:#255547}.bad{background:#753937}img{width:100%;height:auto}a{color:#9adbc9}code{overflow-wrap:anywhere}section{margin-top:40px}</style>
<h1>K2_007A01 · Staging 审片</h1>"""
    page+=f"<p>{matrix['creative_masters']} 套母版 · {matrix['distribution_specs']} 个画幅及语言版本 · {matrix['first_pass']} 条首次质检通过。点击接触表播放原片。</p>"
    page+="<p>勾选框用于本页人工核对。批次审批需在本机人工终端使用一次性 Token：<code>factoryctl approve &lt;batch_id&gt; --token - --staging-only</code>。</p>"+"".join(cards)+"</html>"
    target=out/"staging_contact_sheet.html"
    target.write_text(page)
    return target


if __name__=="__main__":
    cli=argparse.ArgumentParser(__doc__)
    cli.add_argument("--out",required=True)
    cli.add_argument("--reviews")
    opt=cli.parse_args()
    print(gallery(opt.out,opt.reviews))
