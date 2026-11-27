#!/usr/bin/env python3
"""从 v7 HTML 追加 W5（74–83）与吞噬类 D01–D23，写出 v8。不覆盖 v7，不编数据。"""
import json, re, html, sys
from pathlib import Path
from copy import deepcopy

sys.path.insert(0, '/workspace/tasks/K2_REF_LIBRARY/v8')
from parse_sources import parse_product, build_w5, parse_devour

E = html.escape
SRC = Path('/workspace/tasks/K2_REF_LIBRARY/v7/K2_新包装与新孵化_参考原型库_v7_2026-11-10.html')
OUT = Path('/workspace/tasks/K2_REF_LIBRARY/v8/K2_新包装与新孵化_参考原型库_v8_2026-11-13.html')
LOCAL_DIR = '/workspace/incubate/devour_20261111/vids/'

W5_EV_NOTE = (
    '原作事实为 UX 按 Google Play / Steam 商店描述归纳（A），量级为 Sensor Tower 第三方月度估算或 Steam recommendations（B）；'
    '视频为 2026-11-13 外网检索 + oembed 核链，建议剪辑段未逐帧核；产品初筛未看完整视频、本地无成片。'
    '卡内来源混合，按最低一级标 B。改造逻辑一律属 C（假设）。'
)
W5_CHAIR = (
    '【假设】产品主席建议（2026-11-13 初筛）：同意 UX 主推 74 / 79 / 75——主席潜行 74，主席射击差异 79，主题位 75（Q 取中，Puzzle-adventure 风险）。'
    '席位有余再进 78（子弹时间对照）和 77（3D 对照，不抢席）。76 / 80 不占主席。Steam 三款均不占席。'
)
DEVOUR_CAUSAL = (
    '对 SLG 有用的三种因果【假设】（创意 #23 全看，v2 增补原文）：'
    '①吞够才打得过 Boss，吞不够会被反杀；②先给吃不下的目标，变大后再吞；③吞进来的人数就是兵力，配尺寸或跳级数字做读数。'
)
HIGH_SHOW_TXT = 'D02 Attack Hole、D03 Jelly Hole、D07 Worms Zone、D09 Snake Clash!、D13 Crowd City、D15 Tasty Planet、D16 Tasty Blue、D22 ROLLA'

def badges(prio, ev, label=None):
    return (
        f'<span class="badges"><span class="priority {prio.lower()}">优先级 {prio}</span>'
        f'<span class="ev ev-{ev}">证据 {label or ev}</span></span>'
    )

def evnote(note):
    return f'<p class="small ev-note"><b>证据级说明：</b>{E(note)}</p>' if note else ''

def status_span(seat):
    if seat.startswith('已剔除') or seat == '舍弃':
        cls = 'st-drop'
    elif '待定' in seat:
        cls = 'st-pend'
    elif '对照' in seat:
        cls = 'st-ctrl'
    elif seat.startswith('保留') or '主推' in seat:
        cls = 'st-keep'
    else:
        cls = 'st-ref'
    return f'<span class="status {cls}">{E(seat)}</span>'

def worst_ev(*letters):
    letters = [x for x in letters if x in 'ABC']
    if not letters:
        return 'B'
    return max(letters, key=lambda x: 'ABC'.index(x))

def ev_in_text(s):
    found = re.findall(r'(?<![A-Za-z])([ABC])(?![A-Za-z])', s or '')
    return worst_ev(*found) if found else ''

def plain(s):
    return re.sub(r'\*\*', '', s or '').strip()

VTPL = '''<article class="card video-card" id="video-{fid}" data-kind="video" data-evidence="{ev}" data-video-id="{fid}" data-project="新孵化项目" data-priority="{prio}" data-search="{search}">
      <div class="top">{badges}<span class="kicker">{kicker}</span></div>
      <h4>{title}</h4><p class="small"><b>所属项目 / 方向：</b>新孵化项目 / {dtitle}</p>
      <p><b>参考原型事实：</b>{fact}</p>{evn}<p class="inference"><b>项目改造启发：</b>{insp}</p>
      <p class="small"><b>建议观察片段：</b>{observe}</p>{extra}{alink}
      <div class="video-mark"><span class="small"><b>标记：</b></span><button class="mark-btn" data-mark="未选">未选</button><button class="mark-btn" data-mark="已选">已选</button><button class="mark-btn" data-mark="高优先级">高优先级</button></div>
      <label class="video-field">备注 <input class="video-note" placeholder="例如：优先截取路线改道镜头"></label><label class="video-field">实际观察片段 <input class="video-observe" placeholder="例如：00:31–00:43"></label>
      <label class="video-field">目标助手 <select class="video-target"><option>Ignis</option><option>Sozai</option><option selected>Ignis / Sozai</option></select></label>
    </article>'''

def alink(url, text='观看公开视频 / 入口 ↗'):
    if not url:
        return '<p class="small">无可用外链（源清单记为缺口）。</p>'
    return f'<a href="{E(url)}" target="_blank" rel="noopener">{E(text)}</a>'

def store_links(stores, fallback_url=None, fallback_label='商店页'):
    if stores:
        parts = []
        for st in stores:
            parts.append(f'<a href="{E(st["url"])}" target="_blank" rel="noopener">{E(st["label"])} ↗</a>')
        return '；'.join(parts)
    if fallback_url:
        return f'<a href="{E(fallback_url)}" target="_blank" rel="noopener">{E(fallback_label)} ↗</a>'
    return '待验证（源未给商店链接）'

def build_w5_cards(w5):
    new_dirs, new_vids, cards, discarded_html = [], [], [], []
    for it in w5:
        pid = it['id']
        seat = it['seat']
        dtitle = f'W5-{pid} {it["name"]} · {it["D"]}'
        did = f'inc-w5-{pid}'
        tags = [it['C'] or 'W5', it['D'], 'W5 搜打撤/射击', seat]
        tags = [t for t in tags if t]
        fact = (
            f'【商店/描述归纳，未实机 30 分钟】{it["mech"]}。'
            f'量级：{it["scale"]}'
            + (f'；GP 安装档 {it["gp_inst"]}（2026-11-13 回读）' if it['gp_inst'] else '')
            + f'。分类：{it["stc"]}。画面：{it["K"]}。发行：{it["pub"]}。'
            f'UX 备注：{it["note"]}。'
        )
        hook = f'待补（创意未连看）。UX 建议首 3 秒【假设】：{it["first3"]}。剪辑段为建议，未逐帧核。'
        loop = '待补（创意未连看；机制仅有 UX 商店归纳，见原作品事实）。'
        reform = it['reform']
        learn_line = f'{it["learn_q"]}（产品初筛，门槛/改造标【假设】）'
        if pid <= 80:
            prio = it['priority']
            d = dict(
                id=did, project='新孵化项目', title=dtitle, priority=prio,
                system=f'{it["D"]}（UX 分类）', tags=tags, scope='待补', play='待补',
                reference=it['name'], fact=fact, loop=loop, decisions='待补',
                inference=reform, hook=hook, videos=[], evidence='B', evidence_note=W5_EV_NOTE,
                w5=dict(seat=seat, feishu_L=it['feishu_L'], learn=it['learn_q'], advice=it['advice'], store=it['store']),
            )
            vhtml = []
            for v in it['videos']:
                n = v['n']
                vid = f'v-w5-{pid}-{n}'
                fid = f'{vid}-{did}'
                vtitle = f'{it["name"]}｜W5 测片 {pid}_{n}'
                vfact = (
                    f'UX 2026-11-13 oembed 核链（返回 200）。建议剪辑段（未逐帧核）：{v["ux_note"]}。'
                    f'创意未连看。UX 建议视频可表现：{it["vis_ux"]}（待创意判）。'
                )
                insp = f'UX 包装【假设】：{it["pack"]}。产品改造逻辑见方向卡（【假设】）。'
                obs = f'UX 建议观察段（未逐帧核）：{v["ux_note"]}'
                rec = dict(
                    id=vid, title=vtitle, category=it['D'], priority=prio, direction=dtitle,
                    url=v['url'], observe=obs, fact=vfact, inspiration=insp,
                    evidence=v['evidence'], evidence_note=v['evidence_note'],
                )
                new_vids.append(rec)
                d['videos'].append(vid)
                search = ' '.join([dtitle, '新孵化项目', 'W5', str(pid), seat, vtitle, it['D']])
                vhtml.append(VTPL.format(
                    fid=fid, ev=v['evidence'], prio=prio, search=E(search),
                    badges=badges(prio, v['evidence']), kicker=E(f'{it["D"]} · {seat}'),
                    title=E(vtitle), dtitle=E(dtitle), fact=E(vfact),
                    evn=evnote(v['evidence_note']), insp=E(insp), observe=E(obs),
                    extra='', alink=alink(v['url']),
                ))
            new_dirs.append(d)
            pending = ' pending' if '待定' in seat else ''
            feishu_note = ''
            if it['feishu_L'] != seat.split('·')[0] and not (seat.startswith(it['feishu_L'])):
                feishu_note = f'　<b>飞书 L 列：</b>{E(it["feishu_L"])}（与页面状态对照：{E(seat)}）'
            elif seat != it['feishu_L']:
                feishu_note = f'　<b>飞书 L 列：</b>{E(it["feishu_L"])}（页面按产品建议写 {E(seat)}）'
            dsearch = ' '.join([dtitle, '新孵化项目', d['system'], *tags, it['name'], 'W5', str(pid), seat])
            card = f'''<article class="card direction-card w5-card{pending}" id="dir-{did}" data-kind="direction" data-evidence="B" data-dir-id="{did}" data-project="新孵化项目" data-priority="{prio}" data-search="{E(dsearch)}">
      <div class="top">{badges(prio,'B')}{status_span(seat)}<span class="kicker">W5 孵化候选 · {E(seat)}</span></div>
      <h3>{E(dtitle)}</h3><div class="chips">{''.join(f'<span class="chip">{E(t)}</span>' for t in tags)}</div>
      <p class="meta"><b>玩法系统：</b>{E(d['system'])}<br>
      <b>体验标签（Atlas）：</b>待补（词表未冻结，本版不新造） · <b>原型复杂度：</b>待补 · <b>参与方式：</b>待补<br>
      <b>学习门槛（产品初筛）：</b>{E(learn_line)}<br>
      <b>状态：</b>{E(seat)}{feishu_note}<br>
      <b>参考原型：</b>{E(it['name'])}（{E(it['plat'])}；{store_links([], it['store'])}）</p>
      <p class="fact"><b>原作品事实：</b>{E(fact)}</p>
      {evnote(W5_EV_NOTE)}
      <p class="inference"><b>项目改造启发：</b>{E(reform)}</p>
      <div class="w5box"><p><b>产品初筛（11-13）：</b>{E(it['advice'])}　<b>学习门槛：</b>{E(it['learn_q'])}</p>
      <p>{E(it['learn_full'])}</p>
      <p><b>主席建议：</b>{E(W5_CHAIR)}</p></div>
      <h4>核心循环</h4><p>{E(loop)}</p><h4>关键取舍</h4><p>待补</p>
      <p><b>买量/素材钩子：</b>{E(hook)}</p>
      <details open><summary>视频参考（{len(vhtml)} 个）</summary><div class="video-grid">{''.join(vhtml)}</div></details>
    </article>'''
            cards.append(card)
        else:
            # 已剔除：折叠列表，含商店与视频链接，不进卡片/payload
            vlinks = '；'.join(
                f'<a href="{E(v["url"])}" target="_blank" rel="noopener">{E(v["ux_note"] or v["ytid"])} ↗</a>'
                for v in it['videos']
            )
            discarded_html.append(
                f'<li><b>W5-{pid} {E(it["name"])}</b>（{store_links([], it["store"])}；{E(it["plat"])}）'
                f'：状态 <b>已剔除</b>（产品原文「舍弃」，按 W4 惯例）；学习门槛 {E(it["learn_q"])}【假设】。'
                f'{E(it["learn_full"])} 改造逻辑：{E(it["reform"])} '
                f'量级：{E(it["scale"])}。视频：{vlinks}</li>'
            )
    return new_dirs, new_vids, cards, discarded_html

def build_devour_cards(devour):
    new_dirs, new_vids, cards = [], [], []
    d24 = None
    for it in devour:
        if it['id'] == 'D24':
            d24 = it
            continue
        did_code = it['id']  # D01
        did = f'inc-{did_code.lower()}'  # inc-d01
        dtitle = f'{did_code} {it["name"]} · 吞噬类'
        prio = it['priority']
        seat = it['seat']
        tags = ['吞噬类', seat]
        if it['show_high']:
            tags.append('视频可表现「高」（创意原文）')
        evs = [ev_in_text(it['scale'])] + [v['evidence'] for v in it['videos']]
        ev = worst_ev(*evs)
        ev_note = (
            f'商店/平台页数字与官方视频按源清单证据级录入；ST 档案为 2026-10-16 第三方估算（B），本轮未复采。'
            f'本卡按原作事实最低一级标 {ev}。改造/因果为【假设】，属 C，不抬高本卡证据级。'
        )
        bullets = it['bullets']
        fact_parts = [
            f'吞噬点（总表原文）：{it["devour_point"]}。',
            f'量级（总表原文）：{it["scale"]}。',
            f'平台：{plain(it["platform_raw"])}。',
        ]
        if bullets:
            fact_parts.append('逐款说明：' + ' '.join(plain(b) for b in bullets))
        if it['overlap_note']:
            fact_parts.append(it['overlap_note'])
        fact = ''.join(fact_parts)
        why = it['why']
        # 改造启发：产品未筛，只转写 UX 观察 + 创意三种因果【假设】，不编新改法
        insp_dir = (
            f'待补（产品未对本专题逐款做初筛）。UX 观察（不拍板）：{why}。'
            + (f' 创意视频可表现「高」（v2 增补原文名单之一）。' if it['show_high'] else '')
            + f' {DEVOUR_CAUSAL}'
        )
        hook = '待补（本专题创意未给独立剪法；各视频卡保留源清单的建议时间点与首 3 秒观察）。'
        loop = '待补（未实机前 30 分钟；机制见原作品事实中的吞噬点，结论待验证）。'
        d = dict(
            id=did, project='新孵化项目', title=dtitle, priority=prio,
            system='吞噬成长（UX 专题收集）', tags=tags, scope='待补', play='待补',
            reference=it['name'], fact=fact, loop=loop, decisions='待补',
            inference=insp_dir, hook=hook, videos=[], evidence=ev, evidence_note=ev_note,
        )
        vhtml = []
        for v in it['videos']:
            code = v['code']
            n = code.split('_', 1)[1]
            vid = f'v-{did_code.lower()}-{n}'
            fid = f'{vid}-{did}'
            flags = []
            if v['unwatched']:
                flags.append('未看')
            if v.get('not_downloaded'):
                flags.append('本轮仍未下载')
            if v.get('extra'):
                flags.append('附加')
            flag_txt = ('（' + '，'.join(flags) + '）') if flags else ''
            vtitle = f'{it["name"]}｜{code}{flag_txt}'
            local_line = ''
            if v['local_files']:
                local_line = '本地原片：' + '、'.join(LOCAL_DIR + f for f in v['local_files']) + '。'
                if code == 'D20_3':
                    local_line += '本条使用 D20_3_e_zEZkTB_KE.mp4；旧文件 D20_3_dOuf_EfTDC4_WRONG.mp4 保留不引用。'
            elif v.get('not_downloaded'):
                local_line = '源清单注明本轮仍未下载，无本地原片。'
            else:
                local_line = '下载表未列本地文件（或为附加未下）。'
            evn = ''
            if v.get('evidence_missing'):
                evn = '源清单该条未单列证据级，按低一级标 B。'
            elif v['evidence'] == 'C':
                evn = f'源清单证据等级：{plain(v["evidence_raw"] or "C")}。'
            elif v['evidence'] == 'B':
                evn = f'源清单证据等级：{plain(v["evidence_raw"] or "B")}。'
            else:
                evn = f'源清单证据等级：{plain(v["evidence_raw"] or "A")}。'
            vfact = (
                f'出处：{plain(v["source"])}。一句说明：{plain(v["blurb"])}。'
                f'实机/伪实机：{plain(v["kind"]) or "待验证"}。'
                f'大吃小/反转：{plain(v["eat"]) or "待验证"}。'
                f'首 3 秒：{plain(v["first3"]) or "待验证"}。'
                f'{local_line}'
            )
            if v['unwatched']:
                vfact += '【未看】片源已由 UX 补齐，创意未补看（v2 增补原文）；补看不会改排名。'
            insp = '待补（产品未做本条改造；方向卡转写了 UX 观察与创意三种因果【假设】）。'
            obs = plain(v['observe']) or '待验证（源未给建议时间点）'
            rec = dict(
                id=vid, title=vtitle, category='吞噬类', priority=prio, direction=dtitle,
                url=v['url'], observe=obs, fact=vfact, inspiration=insp,
                evidence=v['evidence'], evidence_note=evn,
            )
            new_vids.append(rec)
            d['videos'].append(vid)
            search = ' '.join([dtitle, '新孵化项目', '吞噬', did_code, code, seat, vtitle, ' '.join(flags)])
            kicker = '吞噬类' + ((' · ' + '，'.join(flags)) if flags else '')
            extra = ''
            if v['local_files']:
                extra = '<p class="small"><b>本地原片：</b>' + E('、'.join(LOCAL_DIR + f for f in v['local_files'])) + '</p>'
            vhtml.append(VTPL.format(
                fid=fid, ev=v['evidence'], prio=prio, search=E(search),
                badges=badges(prio, v['evidence']), kicker=E(kicker),
                title=E(vtitle), dtitle=E(dtitle), fact=E(vfact),
                evn=evnote(evn), insp=E(insp), observe=E(obs),
                extra=extra, alink=alink(v['url']),
            ))
        new_dirs.append(d)
        high_chip = ''
        if it['show_high']:
            high_chip = '<span class="chip chip-high">视频可表现「高」（创意原文）</span>'
        stores = store_links(it['stores'])
        dsearch = ' '.join([dtitle, '新孵化项目', '吞噬类', did_code, it['name'], seat] + [x['title'] for x in new_vids if x['id'].startswith(f'v-{did_code.lower()}-')])
        show_line = f'　<b>视频可表现：</b>高（创意 v2 增补原文，名单：{E(HIGH_SHOW_TXT)}）' if it['show_high'] else ''
        chips = ''.join(f'<span class="chip">{E(t)}</span>' for t in tags if t != '视频可表现「高」（创意原文）') + high_chip
        card = (
            f'<article class="card direction-card devour-card" id="dir-{did}" data-kind="direction" data-evidence="{ev}" data-dir-id="{did}" data-project="新孵化项目" data-priority="{prio}" data-search="{E(dsearch)}">'
            f'<div class="top">{badges(prio, ev)}{status_span(seat)}<span class="kicker">吞噬类参考 · {E(seat)}</span></div>'
            f'<h3>{E(dtitle)}</h3><div class="chips">{chips}</div>'
            f'<p class="meta"><b>玩法系统：</b>吞噬成长（UX 专题收集）<br>'
            f'<b>体验标签（Atlas）：</b>待补（词表未冻结，本版不新造） · <b>原型复杂度：</b>待补 · <b>参与方式：</b>待补<br>'
            f'<b>筛选建议：</b>{E(seat)}{show_line}<br>'
            f'<b>参考原型：</b>{E(it["name"])}（{stores}）</p>'
            f'<p class="fact"><b>原作品事实：</b>{E(fact)}</p>'
            f'{evnote(ev_note)}'
            f'<p class="inference"><b>项目改造启发：</b>{E(insp_dir)}</p>'
            f'<div class="devourbox"><p><b>为什么适合孵化（UX 观察，不拍板）：</b>{E(why)}</p>'
            f'<p>{E(DEVOUR_CAUSAL)}</p></div>'
            f'<h4>核心循环</h4><p>{E(loop)}</p><h4>关键取舍</h4><p>待补</p>'
            f'<p><b>买量/素材钩子：</b>{E(hook)}</p>'
            f'<details><summary>视频参考（{len(vhtml)} 个）</summary><div class="video-grid">{"".join(vhtml)}</div></details>'
            f'</article>'
        )
        cards.append(card)
    # D24 fold
    d24_html = ''
    if d24:
        vlinks = []
        for v in d24['videos']:
            vlinks.append(f'<a href="{E(v["url"])}" target="_blank" rel="noopener">{E(v["code"])} ↗</a>（{E(plain(v["source"])[:80])}；证据 {E(v["evidence"])}）')
        d24_html = (
            f'<li><b>D24 {E(d24["name"])}</b>（{store_links(d24["stores"])}）：'
            f'{E(d24["devour_point"])} {E(d24["why"])} 量级：{E(d24["scale"])}。'
            f'不进 D01–D23 方向卡，只作对照、不进排名（v2 增补原文）。视频：{"；".join(vlinks)}</li>'
        )
    return new_dirs, new_vids, cards, d24_html


def main():
    s = SRC.read_text(encoding='utf-8')
    assert 'k2IncubationReferenceVideoMarksV1' in s
    product = parse_product()
    w5 = build_w5(product)
    devour = parse_devour()

    w5_dirs, w5_vids, w5_cards, w5_disc = build_w5_cards(w5)
    dv_dirs, dv_vids, dv_cards, d24_html = build_devour_cards(devour)

    # payload
    pl_line = s.index('const payload = ')
    i = s.index('{', pl_line)
    payload, end = json.JSONDecoder().raw_decode(s[i:])
    old_dir_ids = [d['id'] for d in payload['directions']]
    old_vid_ids = [v['id'] for v in payload['videos']]
    assert 'inc-w5-74' not in old_dir_ids
    assert 'inc-d01' not in old_dir_ids
    payload = deepcopy(payload)
    payload['directions'] += w5_dirs + dv_dirs
    payload['videos'] += w5_vids + dv_vids
    pj = json.dumps(payload, ensure_ascii=False).replace('</', '<\\/')
    s = s[:i] + pj + s[i+end:]

    # 插入卡片：在研究卡之后、网格闭合之前
    anchor = '</article></div><details class="discarded tab-only" data-project="新孵化项目"'
    assert s.count(anchor) == 1
    index_w5 = '<li>'.join(
        f'<a href="#dir-inc-w5-{it["id"]}" data-goto="dir-inc-w5-{it["id"]}">{it["id"]} {E(it["name"])}</a>（{E(it["seat"])} · Q{E(it["learn_q"])}）'
        for it in w5 if it['id'] <= 80
    )
    # fix join
    index_w5 = ''.join(
        f'<li><a href="#dir-inc-w5-{it["id"]}" data-goto="dir-inc-w5-{it["id"]}">{it["id"]} {E(it["name"])}</a>（{E(it["seat"])} · 学习门槛 {E(it["learn_q"])}）</li>'
        for it in w5 if it['id'] <= 80
    )
    index_dv = ''.join(
        f'<li><a href="#dir-inc-{it["id"].lower()}" data-goto="dir-inc-{it["id"].lower()}">{it["id"]} {E(it["name"])}</a>（{E(it["seat"])}'
        + (' · 可表现高' if it['show_high'] else '') + '）</li>'
        for it in devour if it['id'] != 'D24'
    )
    intro = f'''<article class="card direction-card w5-intro tab-only" id="w5-devour-index" data-kind="direction" data-evidence="B" data-dir-id="inc-w5-index" data-project="新孵化项目" data-priority="P0" data-search="W5 吞噬 D01 孵化 模块一 市场素材参考原型 74 75 79">
      <div class="top">{badges('P0','B')}<span class="kicker">模块一 · 孵化分区 · 2026-11-13 增补索引</span></div>
      <h3>W5 候选与吞噬类专题（并入本页，不另起页面）</h3>
      <p class="fact">本页仍是创意库模块一「市场素材参考原型」的 K2 / 孵化分区。v8 把孵化 W5（74–83）和吞噬类 D01–D23 并进「新孵化项目」页签；不新增词表或命名规则，不改已有条目，不上传 AdClaw。D01 Hole.io / D06 Donut County / D17 Katamari Damacy REROLL 与原「吞噬扩张」方向下已有参考片并存，不替换原卡。</p>
      <p class="small"><b>W5 状态（产品初筛，舍弃按飞书惯例写「已剔除」）：</b>保留 74、75、79；保留·对照 77、78；待定 76、80（80 为片源缺口）；已剔除 81、82、83（只在折叠列表）。学习门槛：74低 75中 76中 77低 78低 79低 80低 81高 82高 83高。创意未连看，核心循环/剪法写待补。{E(W5_CHAIR)}</p>
      <p class="small"><b>吞噬类：</b>以 <code>devour_candidates_v2.md</code> 为准。创意视频可表现「高」照抄原文：{E(HIGH_SHOW_TXT)}。补下 4 条标「未看」：D11_3、D11_4、D17_3、D20_3（新片 D20_3_e_zEZkTB_KE.mp4，旧片 _WRONG 保留）。D24 主循环并非吞噬向，只在对照折叠列出，不进 D01–D23 卡。{E(DEVOUR_CAUSAL)}</p>
      <div class="two-col"><div><h4>W5 74–80</h4><ul class="source-list">{index_w5}</ul></div>
      <div><h4>吞噬 D01–D23</h4><ul class="source-list index-compact">{index_dv}</ul></div></div>
    </article>
'''
    # 索引卡不要进 payload.directions（避免导出空视频）。data-kind=direction 便于筛选可见。
    s = s.replace(
        anchor,
        '</article>\n' + intro + '\n'.join(w5_cards) + '\n' + '\n'.join(dv_cards) + '</div><details class="discarded tab-only" data-project="新孵化项目"',
        1,
    )

    disc_w5 = (
        '<details class="discarded tab-only" data-project="新孵化项目" style="margin-top:12px">'
        '<summary>W5 已剔除（3 款，不进卡片区；产品原文「舍弃」，按 W4 惯例录成「已剔除」）</summary>'
        f'<ul class="source-list">{"".join(w5_disc)}</ul></details>'
    )
    disc_d24 = (
        '<details class="discarded tab-only" data-project="新孵化项目" style="margin-top:12px">'
        '<summary>吞噬类对照（D24，主循环并非吞噬向，不进 D01–D23 方向卡）</summary>'
        f'<ul class="source-list">{d24_html}</ul></details>'
    )
    s = s.replace(
        '</ul></details></section>\n<section><h2>工作区来源盘点与边界</h2>',
        '</ul></details>' + disc_w5 + disc_d24 + '</section>\n<section><h2>工作区来源盘点与边界</h2>',
        1,
    )

    s = s.replace(
        '<li><b>NEO 资料（分离保留）</b>',
        '<li><b>孵化 W5（v8 新增）</b>：/workspace/incubation/weekly_candidates_20261113.md（sha256 144e76f72efeed41908adc8347ce2a4819f5b835ca830a602e70d203ce4863f9）；'
        '/workspace/incubate/w5_round_20261113/items.json；产品初筛 /workspace/incubate/w5_round_20261113/product/w5_product_screen_20261113.html'
        '（sha256 51c2434dd1cd14da5db3ec6a0817d459718cd4716da4e1cfd19928d12097dd7f）。量级为 ST 月度估算或 Steam recommendations，不新编。</li>'
        '<li><b>吞噬类 D01–D23（v8 新增）</b>：/workspace/incubation/devour_candidates_v2.md（Jarvis 合成，sha256 d0c169640a466c366a37673d7a50ed1af7a230372f4cd1280778f36a836962af），'
        '底本 /workspace/incubation/devour_candidates_20261111.md（UX 终版 sha256 6dd9c654813e286add6f90710bd9e0e4b79a1dc8e78d489fea69c9cd26314b0e）；'
        '本地原片 /workspace/incubate/devour_20261111/vids/（D20_3 用 D20_3_e_zEZkTB_KE.mp4）。创意可表现「高」与「未看」四条按 v2 增补原文。库内原吞噬扩张 5 条参考片保留。</li>'
        '<li><b>NEO 资料（分离保留）</b>',
        1,
    )

    # 文案 / 版本
    n_inc = 18 + 7 + 23  # 原孵化18 + W5 7 + D01-23
    s = s.replace('<title>K2 新包装与新孵化参考原型库 · v7 · 2026-11-10</title>',
                  '<title>K2 新包装与新孵化参考原型库 · v8 · 2026-11-13</title>', 1)
    CSS = (
        '.w5box,.devourbox{background:#f3faf6;border:1px dashed #8dca9d;border-radius:9px;padding:6px 11px;font-size:13px;margin-top:10px}'
        '.w5box p,.devourbox p{margin:5px 0}'
        '.w5-card.pending{border-color:#f0c36d}'
        '.devour-card{border-color:#c9e4a8}'
        '.status{font-size:11px;font-weight:800;padding:3px 8px;border-radius:999px}'
        '.st-keep{background:#dcfce7;color:#166534}'
        '.st-ctrl{background:#e0e7ff;color:#3730a3}'
        '.st-pend{background:#fef9c3;color:#854d0e}'
        '.st-drop{background:#fee2e2;color:#991b1b}'
        '.st-ref{background:#f3e8ff;color:#6b21a8}'
        '.chip-high{background:#fff1d8;color:#8a5300}'
        '.two-col{display:grid;grid-template-columns:1fr 1fr;gap:16px}'
        '.index-compact{columns:2;column-gap:16px}'
        '@media(max-width:800px){.two-col,.index-compact{display:block;columns:auto}}'
        '.w5-intro{grid-column:1/-1;background:#f7fbff}'
    )
    s = s.replace('</style>', CSS + '\n</style>', 1)
    s = s.replace('版本 <b>v7</b> · 2026-11-10', '版本 <b>v8</b> · 2026-11-13', 1)
    s = s.replace('上一版 v6 · 2026-11-08', '上一版 v7 · 2026-11-10', 1)
    CHANGE = '''<details class="changelog" id="changelog-v8"><summary>v8 变更日志（2026-11-13）</summary><ul>
<li>孵化 W5（74–83）并入「新孵化项目」页签：74/75/79 保留（P0），77/78 保留·对照（P1），76/80 待定（P2，80 为片源缺口），81/82/83 已剔除（只在折叠列表，产品原文「舍弃」按 W4 惯例改写）。每条附产品学习门槛、理由和改造逻辑（【假设】按产品初筛原文），商店与视频链接可点。创意未连看的字段写「待补」，不编剪法或新数字。</li>
<li>吞噬类 D01–D23 作为专题参考并入同一孵化分区（模块一），不另起页面。出处链接、证据级、事实/假设/待验证、本地原片文件名照 v2 清单保留。创意视频可表现「高」8 款与补下 4 条「未看」按原文标注。D20_3 使用 D20_3_e_zEZkTB_KE.mp4。与原「吞噬扩张」下 Hole.io / Donut County / Katamari 参考片并存，不替换。D24 只在对照折叠列出。</li>
<li>localStorage 键 k2IncubationReferenceVideoMarksV1 不变，v6/v7 已有视频标记继续有效。未冻结词表，不新增标签体系、不改命名。未上传 AdClaw。</li></ul></details>'''
    # 把 v8 changelog 接到已有 changelog 后
    s = s.replace('</details></div></header>', '</details>' + CHANGE + '</div></header>', 1)
    s = s.replace(
        f'<b>当前库（v7）：</b>5 条 K2 新包装方向 + 18 条新孵化方向（含 W4 8 条）+ 4 张研究卡（11-09）。',
        f'<b>当前库（v8）：</b>5 条 K2 新包装方向 + {n_inc} 条新孵化方向（原 18，含 W4 8 条；+W5 7 条；+吞噬 D01–D23 共 23 条）+ 4 张研究卡（11-09）。W5 已剔除 81–83 与吞噬对照 D24 在折叠列表。',
        1,
    )
    s = s.replace('新孵化项目（18 + 研究 4）</button>', f'新孵化项目（{n_inc} + 研究 4）</button>', 1)
    s = s.replace(
        'W4 卡的优先级按席位映射（主推 P0、备选 P1、待定 P2）。',
        'W4 卡的优先级按席位映射（主推 P0、备选 P1、待定 P2）。'
        'W5 按产品主席建议+UX 主推映射：74/79/75 保留为主推 P0，77/78 对照 P1，76/80 待定 P2。'
        '吞噬类优先级只反映 UX 筛选建议（主推 P0，并列可看 P1，其余/题材参考 P2），不是产品或创意拍板。',
        1,
    )
    s = s.replace(
        '<footer>K2 新包装与新孵化参考原型库 · v7 · 2026-11-10 · HTML only</footer>',
        '<footer>K2 新包装与新孵化参考原型库 · v8 · 2026-11-13 · HTML only</footer>',
        1,
    )

    OUT.write_text(s, encoding='utf-8')
    print('written', OUT, 'bytes', OUT.stat().st_size)
    print('new dirs', len(w5_dirs)+len(dv_dirs), 'new vids', len(w5_vids)+len(dv_vids))
    print('old dirs kept', len(old_dir_ids), 'old vids kept', len(old_vid_ids))
    # uniqueness
    ids = [d['id'] for d in payload['directions']]
    vids = [v['id'] for v in payload['videos']]
    new_dups_d=[x for x in ids if ids.count(x)>1 and x not in old_dir_ids]
    new_dups_v=[x for x in vids if vids.count(x)>1 and x not in old_vid_ids]
    assert not new_dups_d, new_dups_d[:10]
    assert not new_dups_v, new_dups_v[:10]
    print('preexisting payload dups (kept as in v7):', sorted({x for x in vids if vids.count(x)>1}))
    for x in old_dir_ids:
        assert x in ids
    for x in old_vid_ids:
        assert x in vids
    print('id unique and old preserved OK')

if __name__ == '__main__':
    main()
