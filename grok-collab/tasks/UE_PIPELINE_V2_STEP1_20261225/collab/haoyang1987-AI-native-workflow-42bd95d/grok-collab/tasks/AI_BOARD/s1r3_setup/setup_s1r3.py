# -*- coding: utf-8 -*-
import shutil, hashlib, re, sys
from pathlib import Path
R=Path(r'C:\Users\Admin\Documents\Codex'); O=R/'ai_board_s1r2'; D=R/'ai_board_s1r3'
if D.exists(): sys.exit('REFUSE exists')
(D/'runner'/'logs').mkdir(parents=True); (D/'out_S1r3').mkdir()
shutil.copytree(O/'in', D/'in')
(D/'in'/'BRIEF_AI_BOARD_S1r2.md').unlink()
shutil.copy(R/'_staging_BRIEF_AI_BOARD_S1r3.md', D/'in'/'BRIEF_AI_BOARD_S1r3.md')
shutil.copytree(O/'out_S1r2_noskill', D/'in'/'out_S1r2_noskill_ref')
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
files=sorted(p for p in (D/'in').rglob('*') if p.is_file() and p.name!='SHA256SUMS')
(D/'in'/'SHA256SUMS').write_text(''.join(f'{sha(p)}  {p.relative_to(D/"in").as_posix()}\n' for p in files),encoding='utf-8',newline='\n')
bsha=sha(D/'in'/'BRIEF_AI_BOARD_S1r3.md')
# prompt
p=(O/'runner'/'prompt_ai_board_s1r2.md').read_text(encoding='utf-8')
p=p.replace('in/BRIEF_AI_BOARD_S1r2.md`（sha256 f9d91a897a1917a478dea84ab16fbe3f9bc816dfa3b69e8c6fd59068bbae056a）——**S1r2 规格',f'in/BRIEF_AI_BOARD_S1r3.md`（sha256 {bsha}）——**S1r3 规格')
i=p.index('## 必用 Skills'); j=p.index('## 本会话只做')
skills='''## 必用 Skills（S1r3 硬门：开头显式调用，会话记录里必须有加载）
本机已装（`C:\\Users\\Admin\\.codex\\skills\\`）：`ui-ux-pro-max`、`redesign-existing-projects`、`canvas-design`、`banner-design`（=截图里的 ckm:banner-design）。
**开工第一件事**（写任何 HTML 之前），依次显式调用并读完对应 SKILL.md（用读文件工具打开 `C:\\Users\\Admin\\.codex\\skills\\<name>\\SKILL.md`），然后按其流程执行：
1. `$ui-ux-pro-max`：先定信息架构与组件（顶栏三问 KPI、流水线、任务区、异常条、详情抽屉），再定视觉。可跑其 `scripts/search.py` 做本地检索（纯本地、无网络），把检索结论写进 STATUS。
2. `$redesign-existing-projects`：以上轮 S1 截图（`in/out_S1_ref/*.png`）为「旧项目」，按它的 Scan→Diagnose→Fix 审计，列出问题清单再改。必须改掉：信息过密像说明书；定位不清晰（像通用任务墙）；「等浩洋」不够突出；流水线节点与任务区关系弱。
3. `$canvas-design`：整体构图与层次（海报级指挥台氛围，但仍是可用产品界面，不是纯概念海报）。只取其构图/设计哲学方法，不要输出 PDF/海报替代产品界面。
4. 可选：`$imagegen` 只用于极少量装饰纹理（不得出整页）；`$banner-design` 仅可做顶栏 hero 参考。本轮不做 figma。
- `in/out_S1r2_noskill_ref/`：上次未装 Skill 时的半成品（无 STATUS/EXIT），**可参考、不可照抄**（不得复制其 HTML/CSS 后小改）。
- **硬门**：runner 会读本会话 jsonl，三个必用 Skill 的 `skills/<name>/SKILL.md` 必须出现在你的工具调用记录里，缺一个即 FAIL。
- STATUS 必须有「Skill 使用表」：每个 Skill 一行 = 用在哪一步 + 产出了什么具体决定；未用的可选 Skill 写「未用」及原因。

'''
p=p[:i]+skills+p[j:]
for a,b in [('ai_board_s1r2','ai_board_s1r3'),('out_S1r2','out_S1r3'),('AI_BOARD_S1r2','AI_BOARD_S1r3'),('S1r2','S1r3')]: p=p.replace(a,b)
p=p.replace('实际用了哪些 Skill（按序）','Skill 使用表（每个 Skill 用在哪里、产出什么决定）')
p=p.replace('（会话 ai_board_s1r3；','（会话 ai_board_s1r3；hop=1；')
(D/'runner'/'prompt_ai_board_s1r3.md').write_text(p,encoding='utf-8',newline='\n')
# gate
g=(O/'runner'/'gate_s1r2.py').read_text(encoding='utf-8')
g=g.replace('S1r2','S1r3').replace('out_S1r3','out_S1r3')
g=g.replace("    print('GATE_WHY=' + (' '.join(why) if why else 'none'))", '''    why += skill_check(seg)
    print('GATE_WHY=' + (' '.join(why) if why else 'none'))''',1)
g=g.replace("if __name__ == '__main__':", '''REQ_SKILLS = ('ui-ux-pro-max', 'redesign-existing-projects', 'canvas-design')
def skill_check(seg):
    sf = Path(seg) / 'runner' / 'logs' / 'session_ai_board_s1r3.txt'
    try: sid = sf.read_text(encoding='utf-8-sig').strip()
    except Exception: print('SKILL session_file_missing'); return ['skill_session_missing']
    hits = list((Path.home() / '.codex' / 'sessions').rglob(f'*{sid}*.jsonl')) if sid else []
    if not hits: print(f'SKILL jsonl_missing sid={sid}'); return ['skill_jsonl_missing']
    found = {k: 0 for k in REQ_SKILLS}
    for line in hits[0].read_text(encoding='utf-8', errors='replace').splitlines():
        try: o = json.loads(line)
        except Exception: continue
        pl = o.get('payload') or {}
        if o.get('type') != 'response_item' or pl.get('type') not in ('function_call', 'custom_tool_call', 'local_shell_call'): continue
        blob = json.dumps(pl, ensure_ascii=False).replace('\\\\\\\\', '/').replace('\\\\', '/')
        for k in REQ_SKILLS:
            if re.search(r'skills/+' + re.escape(k) + r'/+SKILL\\.md', blob, re.I): found[k] += 1
    print(f'SKILL jsonl={hits[0]} loads={found}')
    return [f'skill_not_loaded_{k}' for k, v in found.items() if v == 0]

if __name__ == '__main__':''')
(D/'runner'/'gate_s1r3.py').write_text(g,encoding='utf-8',newline='\n')
# runner
r=(O/'runner'/'run_seg_home.sh').read_text(encoding='utf-8')
r=r.replace('gate_s1r2.py','gate_s1r3.py').replace('out_S1r2','out_S1r3').replace('AI_BOARD_S1r2','AI_BOARD_S1r3').replace('S1r2 runner','S1r3 runner')
(D/'runner'/'run_seg_home.sh').write_text(r,encoding='utf-8',newline='\n')
st=(O/'runner'/'_start_s1r2.sh').read_text(encoding='utf-8').replace('ai_board_s1r2','ai_board_s1r3').replace('out_S1r2/EXIT_AI_BOARD_S1r2','out_S1r3/EXIT_AI_BOARD_S1r3').replace('"s1r2"','"s1r3"')
(D/'runner'/'_start_s1r3.sh').write_text(st,encoding='utf-8',newline='\n')
ex=[f'{sha(D/"in"/p.relative_to(D/"in"))}  in/{p.relative_to(D/"in").as_posix()}' for p in files]+[f'{sha(D/"in"/"SHA256SUMS")}  in/SHA256SUMS']
ex+=[f'{sha(D/"runner"/n)}  runner/{n}' for n in ('prompt_ai_board_s1r3.md','gate_s1r3.py','run_seg_home.sh','_start_s1r3.sh')]
(D/'runner'/'EXPECTED_SHA.txt').write_text('\n'.join(ex)+'\n',encoding='utf-8',newline='\n')
print('BRIEF_SHA',bsha); print('SETUP_OK',D)
