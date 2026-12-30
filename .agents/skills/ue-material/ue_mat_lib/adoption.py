"""制作人对 AI 看片建议的采纳情况。可选记录，不卡流程。"""
import re

STATUSES = {
    "adopted": "采纳",
    "partial": "部分采纳",
    "skipped": "未采纳",
}
ALIASES = dict((k, k) for k in STATUSES)
ALIASES.update((v, k) for k, v in STATUSES.items())
RULE_ID = re.compile(r"(?:CP|UE)-[0-9]{2,}")
MAX_REASON = 200
LOCAL_PATH = re.compile(r"(?i)(?:^|[\s(（])(?:/(?:workspace|tmp|mnt|srv|opt|var|root|data)/|file://)|[A-Za-z]:[\\/]")


def validate_adoptions(entries):
    if not isinstance(entries, list):
        return ["review_adoptions 必须是数组，没有记录时省略或填 []"]
    errors = []
    for i, entry in enumerate(entries, 1):
        label = "review_adoptions 第 %d 条" % i
        if not isinstance(entry, dict):
            errors.append(label + "必须是对象")
            continue
        keys = set(entry)
        if not {"rule_id", "mode", "status"}.issubset(keys) or keys - {"rule_id", "mode", "status", "reason"}:
            errors.append(label + "须包含 rule_id、mode、status，只可另加 reason")
        rid = entry.get("rule_id")
        if not isinstance(rid, str) or not RULE_ID.fullmatch(rid):
            errors.append(label + "的 rule_id 须为 CP-xx 或 UE-xx")
        elif rid in {"UE-15", "UE-16", "UE-17"}:
            errors.append(label + "的 rule_id 属于 qc 事件检查范围：" + rid)
        if entry.get("mode") not in ("layout", "final"):
            errors.append(label + "的 mode 须为 layout 或 final")
        if not isinstance(entry.get("status"), str) or entry["status"] not in STATUSES:
            errors.append(label + "的 status 须为 adopted（采纳）、partial（部分采纳）或 skipped（未采纳）")
        if "reason" in entry:
            reason = entry["reason"]
            if not isinstance(reason, str) or len(reason) > MAX_REASON or "\n" in reason or "\r" in reason:
                errors.append(label + "的 reason 须为一句话，不超过 %d 字" % MAX_REASON)
            elif LOCAL_PATH.search(reason):
                errors.append(label + "的 reason 不能包含本地路径")
    return errors
