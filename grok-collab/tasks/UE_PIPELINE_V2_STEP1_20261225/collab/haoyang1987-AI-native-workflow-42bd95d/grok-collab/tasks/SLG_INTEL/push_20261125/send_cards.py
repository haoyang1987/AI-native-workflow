#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""推 11-25 日报摘要卡。日报已上传 AdClaw；创意库因 409 未能更新，按钮仍指向当前已发布入口 v3。"""
import os, json, uuid, urllib.request
from pathlib import Path

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261125/feishu_send.json")
DAILY = "https://adclaw.funplus.com.cn/creativeplus/html_report/68220129-f056-46eb-947e-64125d538671/v1.html"
LIB = "https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html"

TITLE = "SLG 灵感日报 11-25"
BODY = """今天 6 条，均为可参考视频原型：

**1. 用丧尸尸潮防守，把据点守下来**
交给创意策划与产品策划，对照实玩开局画“据点暴露在尸潮中→防守动作→据点是否守住”的三段，检查观众能否指出防守对象和失败条件；画面以看片为准。

**2. 把一辈子过完，再让下一代接着长**
交给产品策划与创意策划，按说明画“规划一天→技能或战斗增长→年老收束→下一代开局变化”的对照，检查观众能否说出这一世选择如何变成下一世条件；画面仍待看片。

**3. 把新角色的技能一个一个讲清楚**
交给创意策划对照预告，画“技能名出现→动作兑现→战场效果”的逐技能分镜，检查观众能否复述至少两个技能的区别；未在说明里出现的技能不补写。

**4. 免费的奇幻帝国策略，先当画面和结构参考**
交给创意策划看片，抽取“部队交战→占领或战役推进”的可见结构，只作画面和叙事对照，不把重制版机制写成我方已有功能。

**5. 用限时竞赛，把主城主题皮肤奖出去**
交给创意策划对照预告，看“竞赛开始→主城主题外观→属性或头像框奖励”是否被分开讲清，再决定要不要做成“限时外观奖励一眼能看懂”的分镜草案；未写明的玩法细节不补写。

**6. 开局几分钟，把组军和自动战斗接上**
交给创意策划对照开局几分钟，画“组好一队→自动开打→胜负可见”的同机位对照，检查与 11-16 已报片源相比是否多了更清楚的组军步骤；不把已报机制重复写成新发现。

创意库未能更新：对当前入口执行 report update --if-version 3 返回 409，但官方 list 仍为 v8.3.1 / v3（更新时间仍为 11-23 09:13）。今日 6 条和 11-24 的 8 条只在本地 v8.3.4，不得称已入库。「打开创意库」仍指向未更新的 v3。入库不等于批准制作。"""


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
        return json.load(urllib.request.urlopen(r, timeout=60))
    except urllib.error.HTTPError as e:
        return json.loads(e.read() or b"{}")


def token():
    r = req("POST", "/auth/v3/tenant_access_token/internal", {
        "app_id": os.environ["FEISHU_APP_ID"],
        "app_secret": <REDACTED>"FEISHU_APP_SECRET"],
    })
    if "tenant_access_token" not in r:
        raise SystemExit("token failed: " + json.dumps(r, ensure_ascii=False)[:1000])
    return r["tenant_access_token"]


def send_card(tok):
    elements = [{"tag": "markdown", "content": BODY}]
    for i, b in enumerate([
        {"text": "打开完整报告", "url": DAILY},
        {"text": "打开创意库", "url": LIB},
    ]):
        elements.append({
            "tag": "button",
            "text": {"tag": "plain_text", "content": b["text"]},
            "type": "primary" if i == 0 else "default",
            "behaviors": [{"type": "open_url", "default_url": b["url"]}],
        })
    card = {
        "schema": "2.0",
        "header": {"title": {"tag": "plain_text", "content": TITLE}, "template": "blue"},
        "body": {"elements": elements},
    }
    r = req("POST", "/im/v1/messages?receive_id_type=chat_id", {
        "receive_id": CHAT,
        "msg_type": "interactive",
        "content": json.dumps(card, ensure_ascii=False),
        "uuid": str(uuid.uuid4()),
    }, token=tok)
    print("card", r.get("code"), r.get("msg"), (r.get("data") or {}).get("message_id"))
    if r.get("code") != 0:
        print(json.dumps(r, ensure_ascii=False)[:2000])
        raise SystemExit(1)
    return (r.get("data") or {}).get("message_id")


if __name__ == "__main__":
    tok = token()
    card_id = send_card(tok)
    out = {
        "daily_message_id": card_id,
        "daily_url": DAILY,
        "library_url": LIB,
        "daily_id": "68220129-f056-46eb-947e-64125d538671",
        "daily_version": 1,
        "upload_failed": False,
        "library_published": False,
        "library_fail_reason": "adclaw-cli report update --if-version 3 返回 REPORT_API_409，但官方 list 仍为 version 3 / v8.3.1（updated_at 仍 2026-11-23 09:13:57 +08）。未再试、未新建报告。",
        "md_sha256": "7c4b562ee9c6d9052b68f6d9194d0fc30d604b3d3f91a38fa2dc7d670e3b9e94",
        "html_sha256": "d868e93f63ca6781bd67e430e406f0781d42483bd28f5a3e8bf107ea46d70f1b",
        "library_local_version": "v8.3.4",
        "library_local_sha256": "3ac45655496a2172c3fbaf886f222e2aa4c2527319f80c9c4c1b13da8ebdae2f",
        "library_local_bytes": 1145635,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
