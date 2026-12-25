"""runner 的离线判定函数。所有输入均来自调用方，不读锁、不写状态、不外发。"""
import hashlib
import json


def matches_launch(config, header, speed, session):
    """HEADER 只传已提取的字段，速度取自启动记录。"""
    return bool(session and header.get("session") == session
                and header.get("model") == config["model"]
                and header.get("effort") == config["effort"]
                and speed == config["speed"])


def lock_state(lock):
    state = lock.get("state", lock.get("status", "running"))
    return state if lock.get("status", state) == state else "unknown"


def needs_reconciliation(lock, *, confirmed_dead, age_minutes, config):
    """True 只表示可对账。不能据此释放、接管或重发。"""
    return (lock_state(lock) == "running" and confirmed_dead is True
            and age_minutes is not None and age_minutes > config["stale_after_minutes"])


def plan_event(lock, identity, verdict, attempts):
    """以可信启动记录匹配锁。attempts 为 runner 已登记的事件键集合。"""
    hold = {"lock": "hold", "notify": False}
    fields = ("task", "stage", "session", "started", "machine", "pid")
    execution = [identity.get(field) for field in fields]
    if not all(execution) or execution != [lock.get(field) for field in fields]:
        return hold
    state = lock_state(lock)
    if state not in ("running", "waiting_ask") or verdict.get("valid") is not True:
        return hold

    if verdict.get("state") == "waiting_ask" and "result" not in verdict:
        event, action = "ASK", "waiting_ask"
    elif state == "running" and "state" not in verdict and verdict.get("result") in ("PASS", "FAIL"):
        event, action = "EXIT", "release"
    else:
        return hold

    # 一次执行最多一个待答事件和一个终态。重投同一事件只复用已有记录。
    payload = json.dumps([*execution[:4], event], ensure_ascii=False, separators=(",", ":"))
    key = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return {"lock": action, "notify": key not in attempts, "key": key}
