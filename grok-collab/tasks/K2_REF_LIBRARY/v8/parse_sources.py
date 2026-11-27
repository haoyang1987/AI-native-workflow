#!/usr/bin/env python3
# 只从既有源文件抽字段，不编数字。
import json, re, html as htmllib
from pathlib import Path

ROOT = Path('/workspace/tasks/K2_REF_LIBRARY/v8')
ITEMS = json.loads(Path('/workspace/incubate/w5_round_20261113/items.json').read_text())
PRODUCT_HTML = Path('/workspace/incubate/w5_round_20261113/product/w5_product_screen_20261113.html').read_text()
DEVOUR_MD = Path('/workspace/incubation/devour_candidates_v2.md').read_text()
WEEKLY_MD = Path('/workspace/incubation/weekly_candidates_20261113.md').read_text()

def clean_html(x):
    x = re.sub(r'<br\s*/?>', '\n', x)
    x = re.sub(r'<[^>]+>', '', x)
    x = htmllib.unescape(x)
    return re.sub(r'[ \t]+\n', '\n', re.sub(r'\n+', '\n', x)).strip()

def parse_product():
    idx = PRODUCT_HTML.index('1. 逐条')
    idx2 = PRODUCT_HTML.index('</table>', idx)
    block = PRODUCT_HTML[idx:idx2]
    rows = re.findall(r'<tr>\s*(.*?)</tr>', block, re.S)
    out = {}
    for r in rows[1:]:
        cells = re.findall(r'<td>(.*?)</td>', r, re.S)
        pid = int(clean_html(cells[0]))
        out[pid] = {
            'learn_full': clean_html(cells[2]),
            'advice': clean_html(cells[3]),
            'reform': clean_html(cells[4]),
        }
    return out

# 飞书 L 与页面展示：舍弃→已剔除；对照在建议里保留「保留·对照」
FEISHU_L = {74:'保留',75:'保留',76:'待定',77:'保留',78:'保留',79:'保留',80:'待定',81:'已剔除',82:'已剔除',83:'已剔除'}
SEAT = {74:'保留',75:'保留',76:'待定',77:'保留·对照',78:'保留·对照',79:'保留',80:'待定·片源缺口',81:'已剔除',82:'已剔除',83:'已剔除'}
# 优先级映射说明见 EXIT：主推 P0 / 对照 P1 / 待定 P2（沿 W4 席位映射，来自产品主席建议+UX 主推）
PRIO = {74:'P0',75:'P0',79:'P0',77:'P1',78:'P1',76:'P2',80:'P2'}
LEARN_Q = {74:'低',75:'中',76:'中',77:'低',78:'低',79:'低',80:'低',81:'高',82:'高',83:'高'}

def yt(vid):
    return f'https://www.youtube.com/watch?v={vid}'

def w5_vid_evidence(note):
    # 拿不准按低一级。文案含「官方」且非仅「非官方」→ A，否则第三方实机/未标明 → B
    n = note or ''
    if '官方' in n and '非官方' not in n:
        return 'A', 'UX 清单将该条标为官方预告/官方 MV/官方实机预告；未再交叉核发行主体时仍按原文 A。'
    return 'B', '第三方玩家/主播实机或未标明官方渠道；A/B 拿不准，按低一级标 B。产品初筛未看完整视频，剪辑段为 UX 建议、未逐帧核。'

def build_w5(product):
    items = {x['id']: x for x in ITEMS}
    rows = []
    for it in ITEMS:
        pid = it['id']
        p = product[pid]
        videos = []
        for n,(vid,note) in enumerate(it['vids'],1):
            ev, evn = w5_vid_evidence(note)
            videos.append({
                'n': n,
                'ytid': vid,
                'url': yt(vid),
                'ux_note': note,
                'evidence': ev,
                'evidence_note': evn,
            })
        rows.append({
            'id': pid,
            'name': it['name'],
            'pub': it['pub'],
            'plat': it['plat'],
            'store': it['link'],
            'gp_inst': it.get('gp_inst') or '',
            'scale': it['scale'],
            'stc': it['stc'],
            'C': it['C'], 'D': it['D'], 'K': it['K'],
            'mech': it['mech'],
            'vis_ux': it['vis'],
            'first3': it['f3'],
            'pack': it['pack'],
            'note': it['note'],
            'learn_q': LEARN_Q[pid],
            'learn_full': p['learn_full'],
            'advice': p['advice'],
            'reform': p['reform'],
            'feishu_L': FEISHU_L[pid],
            'seat': SEAT[pid],
            'priority': PRIO.get(pid, ''),
            'videos': videos,
        })
    return rows

# ---------- devour ----------
UX_PUSH = {'D01','D15','D03'}          # 主推（仅供筛选）
UX_NEXT = {'D04','D02','D13','D06'}    # 紧随其后、可并列看
UX_THEME = {'D21','D22'}               # 只作题材参考
HIGH_SHOW = {'D02','D03','D07','D09','D13','D15','D16','D22'}
UNWATCHED = {'D11_3','D11_4','D17_3','D20_3'}
EXISTING_OVERLAP = {
    'D01': '库内原「吞噬扩张」方向已有 Hole.io 参考片 v-holeio，本条为 2026-11-11 专题扩收集，不替换原卡。',
    'D06': '库内原「吞噬扩张」方向已有 Donut County 官方 Reveal Trailer（v-donut-county），本条为专题扩收集，不替换原卡。',
    'D17': '库内原「吞噬扩张」方向已有 Katamari Damacy Press Kit 公开视频（v-katamari），本条为 REROLL 专题扩收集，不替换原卡。',
}

def md_links(s):
    return re.findall(r'\[([^\]]+)\]\((https?://[^)]+)\)', s)

def ev_letter(s):
    # 取文中出现的最低证据级
    found = re.findall(r'(?<![A-Za-z])([ABC])(?![A-Za-z])', s or '')
    if not found:
        return ''
    return max(found, key=lambda x: 'ABC'.index(x))  # C > B > A as worse? 
    # wait: A=best, C=worst, lowest level = max letter
    # 'ABC'.index: A=0,B=1,C=2, max is worst. Yes.

def split_table_row(line):
    line = line.strip()
    if not line.startswith('|'):
        return None
    # keep empty cells
    parts = [c.strip() for c in line.strip('|').split('|')]
    return parts

def parse_vid_table(block):
    lines = [ln for ln in block.splitlines() if ln.strip().startswith('|')]
    if not lines:
        return [], {}
    rows = []
    for ln in lines:
        parts = split_table_row(ln)
        if not parts:
            continue
        if re.match(r'^[-: ]+$', ''.join(parts).replace('|','')):
            continue
        if all(re.match(r'^-+$', p.replace(':','')) or p=='' for p in parts):
            continue
        rows.append(parts)
    if not rows:
        return [], {}
    header = rows[0]
    # map row name -> cells
    data = {}
    for r in rows[1:]:
        key = r[0].strip()
        data[key] = r[1:]
    # number of video cols = header after 列
    ncols = max(len(header)-1, 0)
    videos = []
    for i in range(ncols):
        def cell(k, default=''):
            # fuzzy key match
            for kk, vv in data.items():
                if kk == k or k in kk or kk.startswith(k):
                    return vv[i] if i < len(vv) else default
            return default
        link = cell('链接')
        url = ''
        m = re.search(r'https?://[^\s)）>]+', link or '')
        if m:
            url = m.group(0).rstrip('。；,，')
        ev = re.sub(r'[*]', '', cell('证据等级')).strip()
        ev_l = ev_letter(ev) if ev not in ('—','-','') else ''
        local = cell('本地')
        files = re.findall(r'`([^`]+)`', local)
        first3 = cell('首 3 秒')
        typ = cell('实机 / 伪实机')
        if not first3 and not typ:
            # D12 merged
            merged = cell('首 3 秒 / 类型')
            first3 = merged
            typ = merged
        videos.append({
            'col': i+1,
            'url': url,
            'source': re.sub(r'\*\*', '', cell('出处')),
            'evidence_raw': ev,
            'evidence': ev_l,
            'blurb': cell('一句说明'),
            'observe': cell('建议时间点'),
            'first3': first3,
            'eat': cell('大吃小 / 反转'),
            'kind': typ,
            'local_raw': local,
            'local_files': files,
            'empty': (not url) or ev in ('—','-') or '空缺' in (link or '') or '未找到' in (link or ''),
        })
    return videos, data

def parse_additional(text, start_n):
    """Parse 附加： lines for extra videos. 每个链接只取到下一个链接之前的说明。"""
    out = []
    n = start_n
    for m in re.finditer(r'^附加[^\n]*', text, re.M):
        line = m.group(0)
        line_items = []
        for um in re.finditer(r'https?://[^\s)）>，,;；]+', line):
            url = um.group(0).rstrip('。')
            after = line[um.end():]
            nxt = re.search(r'https?://', after)
            if nxt:
                after = after[:nxt.start()]
            ev = ev_letter(after)
            files = re.findall(r'`([^`]+)`', after)
            item = {
                'col': n,
                'url': url,
                'source': after.strip(' ：:（()）。；;，,、'),
                'evidence_raw': ev or '',
                'evidence': ev or 'B',
                'evidence_missing': not bool(ev),
                'blurb': after.strip(),
                'observe': '',
                'first3': '',
                'eat': '',
                'kind': '',
                'local_raw': after,
                'local_files': files,
                'empty': False,
                'extra': True,
                'not_downloaded': False,
            }
            line_items.append(item)
            n += 1
        # 「二者本轮仍未下载」约束本行里还没有本地文件的附加片
        if '仍未下载' in line or '未新下' in line or '本轮未下' in line:
            for it in line_items:
                if not it['local_files']:
                    it['not_downloaded'] = True
        out.extend(line_items)
    return out

def inventory_files():
    s = DEVOUR_MD.split('## 5. 下载、抽帧与缺口')[1].split('## 6.')[0]
    inv = {}  # key: youtube/bili id or filename stem -> filename
    for m in re.finditer(r'`(D\d{2}_\d+_[^`]+)`', s):
        fn = m.group(1)
        if '_WRONG' in fn:
            continue
        inv[fn] = fn
        # trailing id after Dxx_n_
        mm = re.match(r'D\d{2}_\d+_(.+)\.mp4$', fn)
        if mm:
            inv[mm.group(1)] = fn
    return inv

def url_key(url):
    m = re.search(r'[?&]v=([^&]+)', url)
    if m: return m.group(1)
    m = re.search(r'bilibili.com/video/(BV[\w]+)', url)
    if m: return m.group(1)
    return ''

def assign_codes(did, videos, inv):
    # attach inventory filenames
    for v in videos:
        key = url_key(v['url'])
        if key and key in inv and not v['local_files']:
            v['local_files'] = [inv[key]]
            if '本轮仍未下载' not in (v.get('blurb') or ''):
                v['not_downloaded'] = False
        elif key and key in inv:
            if inv[key] not in v['local_files']:
                v['local_files'].append(inv[key])
    used=set()
    for v in videos:
        v['code']=None
        for f in v['local_files']:
            mm=re.match(r'(D\d{2}_\d+)', f)
            if mm:
                v['code']=mm.group(1)
                used.add(int(mm.group(1).split('_')[1]))
                break
    n=1
    for v in videos:
        if v['code']:
            continue
        while n in used:
            n+=1
        v['code']=f'{did}_{n}'
        used.add(n)
        n+=1
    for v in videos:
        v['unwatched']=v['code'] in UNWATCHED

def parse_summary_table():
    s = DEVOUR_MD.split('## 1. 24 款总表')[1].split('## 2. 逐款视频')[0]
    rows = []
    for ln in s.splitlines():
        if not ln.startswith('| D'):
            continue
        parts = split_table_row(ln)
        if not parts or not re.match(r'D\d+', parts[0]):
            continue
        did, name, plat, scale, hook, why = parts[0], parts[1], parts[2], parts[3], parts[4], parts[5]
        stores = md_links(plat)
        rows.append({
            'id': did,
            'name': name,
            'platform_raw': plat,
            'stores': [{'label': a, 'url': b} for a,b in stores],
            'scale': scale,
            'devour_point': hook,
            'why': why,
        })
    return {r['id']: r for r in rows}

def parse_devour():
    global INV
    INV = inventory_files()
    summary = parse_summary_table()
    s2 = DEVOUR_MD.split('## 2. 逐款视频')[1].split('## 3. 未入')[0]
    parts = re.split(r'\n### (D\d{2}) (.+)', s2)
    items = []
    # parts: intro, id, title, body, id, title, body...
    for i in range(1, len(parts), 3):
        did, title, body = parts[i], parts[i+1].strip(), parts[i+2]
        # bullets before first table
        pre = body.split('| 列 |')[0]
        bullets = [re.sub(r'^- ', '', ln).strip() for ln in pre.splitlines() if ln.startswith('- ')]
        videos, _ = parse_vid_table(body)
        # drop empty slots
        main = [v for v in videos if not v['empty']]
        # start_n for additional
        used = set()
        for v in main:
            for f in v['local_files']:
                mm = re.search(r'_(\d+)_', f)
                if mm:
                    used.add(int(mm.group(1)))
            used.add(v['col'])
        start_n = (max(used) if used else 0) + 1
        extras = parse_additional(body, start_n)
        allv = main + extras
        assign_codes(did, allv, INV)
        for v in allv:
            if not v.get('evidence'):
                v['evidence'] = 'B'
                v['evidence_missing'] = True
        sm = summary[did]
        # priority
        if did in UX_PUSH:
            prio, seat = 'P0', '主推（UX 筛选建议，非拍板）'
        elif did in UX_NEXT:
            prio, seat = 'P1', '并列可看（UX 筛选建议，非拍板）'
        elif did in UX_THEME:
            prio, seat = 'P2', '题材参考（UX：量级尚小，非量级依据）'
        else:
            prio, seat = 'P2', '未进主推（UX 筛选建议，非拍板）'
        show_high = did in HIGH_SHOW
        items.append({
            'id': did,
            'title_raw': title,
            'name': sm['name'],
            'platform_raw': sm['platform_raw'],
            'stores': sm['stores'],
            'scale': sm['scale'],
            'devour_point': sm['devour_point'],
            'why': sm['why'],
            'bullets': bullets,
            'priority': prio,
            'seat': seat,
            'show_high': show_high,
            'overlap_note': EXISTING_OVERLAP.get(did, ''),
            'videos': allv,
            'd24_only': did == 'D24',
        })
    return items

if __name__ == '__main__':
    product = parse_product()
    w5 = build_w5(product)
    devour = parse_devour()
    Path('/tmp/w5_parsed.json').write_text(json.dumps(w5, ensure_ascii=False, indent=2))
    Path('/tmp/devour_parsed.json').write_text(json.dumps(devour, ensure_ascii=False, indent=2))
    print('W5', len(w5), 'videos', sum(len(x['videos']) for x in w5))
    for x in w5:
        print(f"  {x['id']} {x['name']} seat={x['seat']} q={x['learn_q']} vids={len(x['videos'])} ev={[v['evidence'] for v in x['videos']]}")
    print('DEVOUR', len(devour))
    for x in devour:
        evs = [v['evidence'] for v in x['videos']]
        un = [v['code'] for v in x['videos'] if v['unwatched']]
        miss = [v['code'] for v in x['videos'] if v.get('evidence_missing')]
        undl = [v['code'] for v in x['videos'] if v.get('not_downloaded')]
        print(f"  {x['id']} {x['name']} prio={x['priority']} seat={x['seat']} high={x['show_high']} nvid={len(x['videos'])} ev={evs} unwatched={un} ev_miss={miss} undl={undl}")
