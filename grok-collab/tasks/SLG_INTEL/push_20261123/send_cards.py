#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""推 11-23 日报/周报摘要卡。日报卡带完整报告 + 创意库两个按钮。"""
import os, json, uuid, urllib.request, argparse

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"

def req(method, path, data=None, token=<REDACTED>
    h = {"Content-Type": "application/json; charset=utf-8"}
    if token:
        h["Authorization"] = "Bearer " + token
    r = urllib.request.Request(
        B + path,
        data=json.dumps(data, ensure_ascii=False).encode() if data is not None else None,
        headers=h,
        method=method,
    )
    try:
        return json.load(urllib.request.urlopen(r))
    except urllib.error.HTTPError as e:
        return json.loads(e.read() or b"{}")

def send(title, body, buttons):
    tok = req("POST", "/auth/v3/tenant_access_token/internal", {
        "app_id": os.environ["FEISHU_APP_ID"],
        "app_secret": <REDACTED>"FEISHU_APP_SECRET"],
    })["tenant_access_token"]
    elements = [{"tag": "markdown", "content": body}]
    for i, b in enumerate(buttons):
        elements.append({
            "tag": "button",
            "text": {"tag": "plain_text", "content": b["text"]},
            "type": "primary" if i == 0 else "default",
            "behaviors": [{"type": "open_url", "default_url": b["url"]}],
        })
    card = {
        "schema": "2.0",
        "header": {"title": {"tag": "plain_text", "content": title}, "template": "blue"},
        "body": {"elements": elements},
    }
    r = req("POST", "/im/v1/messages?receive_id_type=chat_id", {
        "receive_id": CHAT,
        "msg_type": "interactive",
        "content": json.dumps(card, ensure_ascii=False),
        "uuid": str(uuid.uuid4()),
    }, token=tok)
    print("card", title, r.get("code"), r.get("msg"), (r.get("data") or {}).get("message_id"))
    if r.get("code") != 0:
        print(json.dumps(r, ensure_ascii=False)[:2000])
        raise SystemExit(1)
    return (r.get("data") or {}).get("message_id")

DAILY_BODY = """今天 8 条，均为可参考视频原型：

**1. 先抽建筑产线，再让工厂自己去打仗**
画“商店抽建筑→产线出兵→自动开战验证”的三段对照，检查观众能否指出战局变化来自哪一次建造选择。

**2. 派出队伍，把资源和生存一起带回来**
画“派出队伍→带回资源或战利品→据点可见变强”的往返对照，检查玩家能否复述这趟出门到底换来了什么。

**3. 可破坏场地上，把武器改装讲清楚**
当作“场地被打穿→武器改装后效果变化”的预告参考，判断哪些镜头能直接复刻或改造。

**4. 先改地形，再进入殖民地管理**
画“改地形（河、路、树）→出现建筑与动物→进入殖民地管理”的可见递进，检查每一步是否都留下能被指出的结果。

**5. 建城与英雄带队，用经典策略预告来对照表达**
对照预告里城镇成长和英雄出战是否出现在同一画面逻辑里，只提取表达方式，不拆地块摆放过程。

**6. 把挖掘机越造越大，再去地下采矿和防守**
画“扩建挖掘机→资源进账→地下遭遇”的同空间对照，检查观众能否指出变强来自这台机器而不是旁白。

**7. 搜集线索，再遭遇古神**
画“搜集线索→遭遇神怪→队伍状态变化”的分镜，检查线索和行为后果是否能被复述。

**8. 先换零件和程序，再看自动对战结果**
画“更换零件或程序→自动开战→胜负差异可见”的对照，检查改装前后的差异能否被一眼指出。

创意库已更新为 v8.3.1（今日 8 条已入库，去重后共 40 条；并上线此前未发布的 W6 候选 84–93，状态均为候选）。入库不等于批准制作。"""

WEEKLY_BODY = """本周公开视频里，更值得跟的是把“先改装或建造，再让结果自己去打仗或生存”拍清楚；监测清单上的商店变化仍以版本号和日期为主，信息量有限。飞书群未接入，不能把未核原文写成新结论。

**趋势判断**
- **建造/改装与自动验证被反复放在同一条可见链上**：本周《The Factory Must Fall》《Robo Fight》《Dwarven Digging Machine》与周五《Blacksmith Master》《ShipShaper》同类，支持研究怎么把因果关系讲清楚，还不能证明适合我方长期承接。
- **派出或改地形之后，回收要能被看见**：《Gateworlds》《Minor Deity》与周五《Antopolis》都指向“出发或改造的结果要落在同一空间里被看见”，不是已验证的留存方案。
- **商店侧几乎没有可执行的机制增量**：监测清单多为版本号或日期变化；Top Lords 商店更新说明改为 “War Engine System”，只是原文字样，不能写成已核实的新系统规则。经典策略预告只作表达参考。

**各课题建议**
- **K1**：只从《HoMM3 Remake》预告提取“建城与英雄出战如何同屏被看懂”的表达，不把英雄战斗、地块摆放做成要加的功能。
- **K2**：优先核对“建造选择→自动开战/派出回收”两类对照，《The Factory Must Fall》《Gateworlds》《Robo Fight》和周五《Antopolis》可作纸面草案输入。
- **NEO**：《Dwarven Digging Machine》和《The Factory Must Fall》可作“产线或机器变大被看见”的对照，不把挖掘机或工厂直接换成火车包装。
- **孵化**：优先看“改装后自动验证”“派出回收”“改地形再经营”三类是否还算轻度、能否在视频里表现；已列 #54–#93 只注编号，不重复展开。"""

if __name__ == "__main__":
    daily_id = send(
        "SLG 灵感日报 11-23",
        DAILY_BODY,
        [
            {"text": "打开完整报告", "url": "https://adclaw.funplus.com.cn/creativeplus/html_report/1fe0a6e2-2e06-4262-9a93-4a1972e8219e/v1.html"},
            {"text": "打开创意库", "url": "https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html"},
        ],
    )
    weekly_id = send(
        "SLG 市场周报 11-23",
        WEEKLY_BODY,
        [
            {"text": "打开完整报告", "url": "https://adclaw.funplus.com.cn/creativeplus/html_report/3b5f1ca6-edf4-4f1c-bd75-3412fea7f557/v1.html"},
        ],
    )
    Path = __import__("pathlib").Path
    out = {
        "daily_message_id": daily_id,
        "weekly_message_id": weekly_id,
        "daily_url": "https://adclaw.funplus.com.cn/creativeplus/html_report/1fe0a6e2-2e06-4262-9a93-4a1972e8219e/v1.html",
        "weekly_url": "https://adclaw.funplus.com.cn/creativeplus/html_report/3b5f1ca6-edf4-4f1c-bd75-3412fea7f557/v1.html",
        "library_url": "https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html",
    }
    Path("/workspace/tasks/SLG_INTEL/push_20261123/feishu_send.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(out, ensure_ascii=False, indent=2))
