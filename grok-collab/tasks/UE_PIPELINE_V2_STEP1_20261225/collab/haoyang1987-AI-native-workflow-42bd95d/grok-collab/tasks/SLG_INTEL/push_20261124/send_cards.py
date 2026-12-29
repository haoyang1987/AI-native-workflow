#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""推 11-24 日报摘要卡。AdClaw 上传失败，改附 HTML；创意库按钮仍指向当前已发布入口 v3。"""
import os, json, uuid, urllib.request
from pathlib import Path

CHAT = "oc_760b3871f16e21e7dd67592a5ebfa99c"
B = "https://open.feishu.cn/open-apis"
HTML = "/workspace/tasks/SLG_INTEL/push_20261124/slg_intel_20261124.html"
OUT = Path("/workspace/tasks/SLG_INTEL/push_20261124/feishu_send.json")
LIB = "https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html"

TITLE = "SLG 灵感日报 11-24"
BODY = """今天 8 条，均为可参考视频原型：

**1. 让季节和民俗一起改变聚落**
交给产品策划与创意策划，画“季节或民俗事件到来→聚落外观或危机变化→经营应对”的对照，检查观众能否指出变化来自哪一类条件。

**2. 带机甲小队，去把地表夺回来**
交给创意策划与产品策划，画“编成机甲小队→进入灾后地表→夺回区域”的三段对照，检查观众能否复述出战目标。

**3. 出牌之后，让自动战斗里的单位行动跟着变**
交给产品策划与创意策划，画“出牌→单位行动变化→战斗结果”的同机位对照，检查观众能否指出胜负来自哪一张牌。

**4. 新载具和装备，要能看清怎么进入战场**
交给创意策划，对照预告里新载具和装备如何进入战场，画“装备到位→投入交战→战局变化”的待验证分镜，不把未看到的后勤细节写成已核实机制。

**5. 先改造火星，再让殖民地跟着变绿**
交给产品策划与创意策划，从直播说明出发画“改造环境→地表或殖民地外观变化”的对照草案，具体画面仍待看片后确认，不把整场直播当成已拆完的机制结论。

**6. 把地面产线接到太空计划**
交给产品策划与创意策划，画“地面产线运转→太空计划目标出现→新设施或进度兑现”的预告对照，检查观众能否说出新目标是从哪条产线长出来的。

**7. 把照料牲口写成家族延续**
交给创意策划，画“照料牲口→家族经营延续”的可见兑现，检查观众能否看出这一代选择如何变成下一代条件。

**8. 新英雄、神器和战宠放在同一支预告里**
交给创意策划对照这条预告，看新英雄、神器和战宠是否被分开讲清各自能力，再决定要不要做成“新单位一次讲清楚”的分镜草案；能力细节仍待看片，不根据标题补写技能。

完整报告因公司 PC（BJQJPC-0853）当前离线，未能上传 AdClaw，已把 HTML 作为附件发在本条下面。创意库尚未并入今日 8 条，当前入口仍为 v8.3.1。入库不等于批准制作。"""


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
    elements.append({
        "tag": "button",
        "text": {"tag": "plain_text", "content": "打开创意库"},
        "type": "primary",
        "behaviors": [{"type": "open_url", "default_url": LIB}],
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


def send_file(tok):
    import subprocess
    j = json.loads(subprocess.run([
        "curl", "-s",
        "-H", "Authorization: Bearer " + tok,
        "-F", "file_type=stream",
        "-F", "file_name=slg_intel_20261124.html",
        "-F", "file=@" + HTML,
        B + "/im/v1/files",
    ], capture_output=True, text=True, timeout=60).stdout)
    print("upload", j.get("code"), j.get("msg"), (j.get("data") or {}).get("file_key"))
    key = (j.get("data") or {}).get("file_key")
    if not key:
        print(json.dumps(j, ensure_ascii=False)[:2000])
        raise SystemExit(1)
    r = req("POST", "/im/v1/messages?receive_id_type=chat_id", {
        "receive_id": CHAT,
        "msg_type": "file",
        "content": json.dumps({"file_key": key}, ensure_ascii=False),
        "uuid": str(uuid.uuid4()),
    }, token=tok)
    print("file", r.get("code"), r.get("msg"), (r.get("data") or {}).get("message_id"))
    if r.get("code") != 0:
        print(json.dumps(r, ensure_ascii=False)[:2000])
        raise SystemExit(1)
    return (r.get("data") or {}).get("message_id"), key


if __name__ == "__main__":
    tok = token()
    card_id = send_card(tok)
    file_id, file_key = send_file(tok)
    out = {
        "daily_message_id": card_id,
        "html_file_message_id": file_id,
        "html_file_key": file_key,
        "library_url": LIB,
        "daily_url": None,
        "upload_failed": True,
        "upload_fail_reason": "公司 PC BJQJPC-0853 (machineId d812de87-cbd5-4df2-999c-d02ba6616ca1) 离线，adclaw-cli 无法上传日报或更新创意库。家里电脑 WIN-20261115RFX 已连接但未安装 adclaw-cli，未改用其他机器。",
        "md_sha256": "1d9927112967d53fe79b7edc1fb46f9b657fef58fe6cd5a33c03a5eb48b17098",
        "html_sha256": "c3de60bcd2459106629de40d5337d64a4bbca4ea3a9f50b5c9e7494b4761f3d1",
        "library_local_version": "v8.3.3",
        "library_local_sha256": "661f0da184451bf8662810eb42d261ee4b714800863b68c10ed72e3f5f183fc4",
        "library_published": False,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
