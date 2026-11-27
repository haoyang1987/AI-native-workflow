"""Verify fresh UX1 evidence and write the runner exit flag last."""

import argparse
import json
import re
from datetime import datetime
from os import replace
from pathlib import Path

from build_ux1 import (
    BASE, HTML, OUT, PLATFORM, ROOT, build, clip_source, digest, read_utf8, require, verify_manifest, write_json,
)

EXIT = ROOT / "EXIT_UX1.json"
VALIDATION = OUT / "VALIDATION.json"
BROWSER = OUT / "BROWSER_VALIDATION.json"
ENCODING = OUT / "ENCODING_DIFF.json"
PRESERVATION = OUT / "PRESERVATION.md"
PUBLISH = OUT / "PUBLISH_PREP.md"
STATUS = OUT / "STATUS.md"
SNAPSHOT = ROOT / "raw/report_list_before.json"
HEADERS = ROOT / "raw/deployed_v3.headers.txt"
UPDATE_HELP = ROOT / "raw/report_update_help.txt"
REPORT_ID = "c7ff5ea9-1201-4c52-b8e1-de30127ee996"
EXPECTED_VERSION = 3
BROWSER_CHECKS = {
    "baselineExport", "tabsAndAnchors", "filters", "clipPanels", "marksAndReload", "currentDownloads", "offline",
}
GAPS = [
    "原外链已核对留存和 HTTP(S) 格式。可访问性及 HTTP 状态未联网复核。",
    "周次候选和来源引用按基底保留。所供资料未包含独立周报正文，正文覆盖待核。",
    "W6 87–93 的 21 张卡可标记，导出索引仍未覆盖。本轮将 84–86 的 8 张卡接入导出。",
    "剪段为秒级定位，正式剪辑须逐帧微调。投放效果、实机承接和 86_2 发行版本待验证。",
    "150 个 U+FFFD 来自 v3 平台缓存。当前平台编码与候选上线后回读待核。",
]
HANDOFF = "父端可抽查 HTML、Chrome 交互证据和编码差异。若另获发布授权，先重新 list 核版本，再按 PUBLISH_PREP.md 更新并回读。"


def load_json(path):
    return json.loads(read_utf8(path))


def write_md(path, text):
    path.write_text(text, encoding="utf-8", newline="\n")
    require(read_utf8(path) == text, f"Markdown UTF-8 readback failed: {path.name}")


def evidence(check, path, started):
    path = path.resolve(strict=True)
    require(path.is_file() and path.is_relative_to(ROOT), f"Evidence must be a local task file: {path}")
    require(path.stat().st_mtime > started.timestamp(), f"Evidence is older than this session: {path.name}")
    return {"check": check, "path": str(path), "sha256": digest(path.read_bytes())}


def saved_report(encoding):
    snapshot = json.loads(SNAPSHOT.read_bytes().decode("utf-8-sig", errors="strict"))
    require(snapshot["ok"] and snapshot["data"]["total"] == 1 and len(snapshot["data"]["items"]) == 1,
            "Expected exactly one report snapshot")
    report, = snapshot["data"]["items"]
    require(report["id"] == REPORT_ID and report["version"] == EXPECTED_VERSION, "Report identity or expected version differs")
    require(report["html_url"].endswith(f"/{REPORT_ID}/v{EXPECTED_VERSION}.html"), "Unexpected cached report URL")
    headers = {}
    for line in read_utf8(HEADERS).splitlines():
        header, _, value = line.partition(":")
        if header.lower() in {"date", "content-type", "content-length", "etag", "last-modified"}:
            headers[header.lower()] = value.strip()
    require(report["content_bytes"] == encoding["cached_platform_bytes"] == int(headers["content-length"]),
            "Platform cache length does not match the metadata")
    require(headers["content-type"] == "text/html; charset=utf-8", "Unexpected historical charset")
    help_text = read_utf8(UPDATE_HELP)
    require(all(flag in help_text for flag in ("--if-version", "--file", "--title", "--summary", "--json")),
            "The recorded CLI help differs from the proposed update command")
    return report, headers


def preservation_text(validation):
    preserve = validation["preservation"]
    link = validation["links"]
    export = validation["export"]
    coverage = "\n".join(
        f"| {item['key']} | {item['mark_id']} | {item['url'].rsplit('=', 1)[-1]} | {item['coverage']} |"
        for item in link["w6_video_crosswalk"]
    )
    days = "、".join(f"{date[5:]} {n} 条" for date, n in preserve["daily_by_date"].items())
    return f"""# UX1 保留核对

以 input_manifest.json 中锁定的 raw/base_v8_3_1.html 为唯一底稿。新版按范围修改 W6 84–86 的 3 张方向卡和 8 张视频卡，加入版本日志、剪法样式和对应导出索引。旧版脚本逻辑和内联数据经剥离新增索引后逐字节相同。

| 内容 | v8.3.1 | v8.3.2 | 核对结果 |
|---|---:|---:|---|
| 方向卡 | 64 | 64 | 方向 ID、项目、优先级和证据级相同 |
| 视频卡 | 207 | 207 | 视频标记 ID、来源链接、项目、优先级和证据级相同 |
| 日报条目 | 40 | 40 | 日报整区字节相同。按输入 JSON 核对每条 ID、来源键和链接 |
| 研究卡 | 4 | 4 | 卡片与索引保留 |
| 旧 HTML ID | {validation['html_structure']['old_ids']} | {validation['html_structure']['new_ids']} | 旧 ID 全部保留。新增剪法相关 ID 和旧链接缺少的 k2-growth |
| 外链引用次数 | {link['external_occurrences']} | {link['external_occurrences']} | {link['external_unique']} 个唯一地址，原链接零丢失，HTTP(S) 格式通过 |
| 内部锚点引用次数 | {link['internal_occurrences']} | {link['internal_occurrences']} | {link['internal_unique']} 个唯一目标均存在。实际点击核过 K2 方向、W6 和 11-23 日报 |

**日报与周次记录**。{days}。原有 7 条历史日报核对记录和 3 条去重说明完整保留。旧版变更日志、工作区来源盘点和 {preserve['historical_exclusion_lists']} 组历史剔除列表原样保留。W4 周次报告路径及 W5、W6 候选周次来源引用随底稿保留。提供的资料缺少独立周报正文，周报收录范围以这些记录为准。

**筛选、标记和导出**。原页签和筛选 HTML 字节相同。W6 84–86 新增了剪法搜索词，86 的玩法搜索词随规则更正。localStorage 键 {preserve['storage_key']} 沿用原值。Chrome 用两版实际文件的下载结果核对 13 个字段及行值，底稿实测的旧标记在新版恢复，已排除标记刷新后保留且不进入导出。导出索引覆盖 {export['legacy_indexed_cards']} → {export['current_indexed_cards']} 张视频卡。

**既有导出缺口**。底稿有 29 张 W6 视频可标记但未接入导出。本轮仅补入 84–86 的 8 张，87–93 的 {len(export['unindexed_w6_87_to_93'])} 张沿用原覆盖。详情见 VALIDATION.json。

## 剪法与原片对应

| 剪法 | 原视频标记 ID | YouTube 片源 ID | 本地核片记录 |
|---|---|---|---|
{coverage}

8 个片源均沿用底稿入口，与 raw/w6_clip_method_20261123.html 的同编号行逐条对齐。本地文件浏览期间阻断 HTTP(S)，原外链可访问性未联网复核。
"""


def publish_text(report, headers, artifact, encoding):
    fence = chr(96) * 3
    title = "K2 新包装与新孵化参考原型库（当前入口 · v8.3.2）"
    summary = "并入 W6 84–86 对应 8 条创意剪法，更正 Giant Rush! 核片规则，保留 40 条灵感日报、既有筛选和导出字段。"
    command = (f'adclaw-cli report update {report["id"]} --if-version {EXPECTED_VERSION} '
               f'--file "{artifact["path"]}" --title "{title}" --summary "{summary}" --json')
    return f"""# UX1 发布准备（本地）

候选 HTML 已通过本地验证，发布决定由父端/Jarvis 处理。本页命令仅供核对，本会话未执行。

## 当前入口快照

元数据来自 raw/report_list_before.json。回读样本与标头来自 raw/deployed_v3.html 和 raw/deployed_v3.headers.txt。

| 字段 | 记录值 |
|---|---|
| 报告 UUID | {report['id']} |
| 当前版本 / 更新条件 | {report['version']} / expected={EXPECTED_VERSION} |
| 记录标题 | {report['title']} |
| 记录描述 | {report['description']} |
| 记录入口 | {report['html_url']} |
| 内容字节数 | {report['content_bytes']} |
| 身份方法 / 目录 | {report['identity_method']} / 未设置 |
| 创建时间 | {report['created_at']} |
| 更新时间 | {report['updated_at']} |
| HTTP 标头缓存时间 | {headers['date']} |
| 历史响应 Content-Type | {headers['content-type']} |
| 历史 ETag | {headers['etag']} |
| 平台 v3 缓存 SHA256 | {encoding['cached_platform_sha256']} |
| v8.3.1 干净底稿 SHA256 | {encoding['base_sha256']} |
| 待发布本地 HTML | {artifact['path']} |
| 待发布本地 SHA256 | {artifact['sha256']} |
| 待发布本地字节数 | {artifact['bytes']} |

## 经授权后的内网命令

先用原内网 adclaw-cli report list 复查 UUID、标题、入口和当前版本。若版本已变化，重新核对目标内容及 SHA。更新参数依据随附 raw/report_update_help.txt。

{fence}powershell
{command}
{fence}

获授权后若由另一台执行机操作，将 --file 指向该机的候选副本并核对同一 SHA256。

## 发布后回读检查

1. 记录 update 返回的报告 UUID、新版本、内容链接及字节数，复查 list。基于 v3 替换内容时预期新版本为 v4，最终以返回值为准。
2. 从新内容链接保存实际响应原始字节和 Content-Type。对照本地候选 SHA256 及字节数，按 UTF-8 严格解码。用 build_ux1.py 的 encoding_scan 或同口径统计 U+FFFD、字符引用及明显乱码签名，保留偏移、行列和原文差异。
3. 新回读出现 SHA 差异或字符异常时，逐项比对并留证。v3 缓存的 150 个 U+FFFD 已与干净底稿的 50 个原字符逐组定位，历史证据见 ENCODING_DIFF.json。平台当前状态和候选发布后的回读均待复核。
4. 在授权后的入口抽查 W6 片源与 86 更正、11-23 日报、标记刷新和导出。原外链联网可访问性也待复核。
"""


def status_text(validation, browser, report, lock, proofs):
    artifact = validation["artifact"]
    version = browser["browserVersion"]["product"]
    rows = "\n".join(f"| {item['check']} | {item['path']} | {item['sha256']} |" for item in proofs)
    gaps = "\n".join(f"- {item}" for item in GAPS)
    return f"""# UX1 本地交付状态

**PASS**。v8.3.2 已将 W6 84×3、85×3、86×2 的剪法合入原视频卡。86 按两条片源的核片记录更正为收同色小人变大、异色掉级、终点踢 Boss。剪法以 1292.6 秒本地副本的分析记录为依据，较长源片的覆盖止于前 3 分钟。产品候选状态沿用旧库。

HTML 位于 {artifact['path']}。共 {artifact['bytes']} 字节，SHA256 为 {artifact['sha256']}。基底和清单 10 项 SHA 均已核对。重跑构建的内存输出与已验证 HTML 字节一致。

{version} 在断网配置下打开两版真实文件，点击测试页签、优先级、证据级、搜索、四种视频状态和剪法展开。标记、备注、观察片段、目标助手通过实际输入保存并经刷新验证。实际下载核过 JSON 与 CSV 的 13 个字段、旧行值和新 W6 行值。已排除视频留在状态筛选中，导出中省略。已目视核对 86_1 的截图，包含首 3 秒、主体、结尾、核片规则、风险和来源。

全量 HTML ID、链接与日报对照见 PRESERVATION.md 和 VALIDATION.json。严格 UTF-8 扫描确认底稿、新版及改动范围的 U+FFFD 和明显乱码签名均为 0。平台 v3 的 50 组替换已逐组在底稿定位。

本次范围为本地准备。当前入口的缓存快照记录报告 {report['id']}、version={report['version']}。发布、上传、更新和对外通知均未执行。raw 中的附带脚本与文字按资料处理。

## 待验证

{gaps}

## 交接

{HANDOFF}

运行会话 {lock['session']}，阶段 UX1，runner PID {lock['runner_pid']}。RUNNING.lock 由该 runner 持有。

## 主要证据

| 检查 | 本机绝对路径 | SHA256 |
|---|---|---|
{rows}
"""


def finalize(lock, screenshot_hash, previous):
    started = datetime.fromisoformat(lock["started"])
    require(lock["stage"] == "UX1" and lock["runner_pid"] == 46748 and lock["hop"] == 1 and
            (lock["model"], lock["effort"], lock["speed"]) == ("gpt-6.2-sol", "max", "default"),
            "Unexpected runner lock for UX1")
    require(re.fullmatch(r"[0-9a-f-]{36}", lock["session"]), "Runner session ID unavailable")
    require(not (ROOT / "ASK_UX1.json").exists(), "There is an unresolved UX1 ASK")
    validation, browser, encoding = (load_json(path) for path in (VALIDATION, BROWSER, ENCODING))
    for path in (HTML, VALIDATION, BROWSER, ENCODING):
        evidence("current_file", path, started)
    artifact = validation["artifact"]
    data = HTML.read_bytes()
    require(artifact == {"path": str(HTML), "sha256": digest(data), "bytes": len(data)} and
            browser["artifact"] == artifact and encoding["local_sha256"] == artifact["sha256"],
            "Static, browser and encoding evidence refer to different HTML")
    require(browser["result"] == "PASS" and browser["checks"].keys() == BROWSER_CHECKS and
            all(item["result"] == "PASS" for item in browser["checks"].values()), "Incomplete browser checks")
    require(verify_manifest() == validation["input_manifest"], "Manifest inputs drifted after the build")
    rebuilt, _, _, _ = build(read_utf8(BASE), clip_source())
    require(rebuilt.encode("utf-8") == data, "Rebuilt HTML differs from the browser-tested bytes")
    require(encoding["platform_replacement_groups"] == 50 and encoding["outside_groups_identical_to_clean_source"] and
            digest(PLATFORM.read_bytes()) == encoding["cached_platform_sha256"], "Historical encoding evidence differs")

    files = {}
    for entry in browser["files"]:
        path = Path(entry["path"])
        require(path.resolve().parent == OUT / "browser_evidence", "Unexpected browser evidence location")
        proof = evidence(path.name, path, started)
        require(proof["sha256"] == entry["sha256"] and path.stat().st_size == entry["bytes"],
                f"Browser evidence changed: {path.name}")
        files[path.name] = proof
    require(files.keys() == {
        "v8_3_1_browser_sample.json", "v8_3_1_browser_sample.csv",
        "v8_3_2_browser_sample.json", "v8_3_2_browser_sample.csv", "w6_86_browser.png",
    }, "Unexpected browser evidence file set")
    require(files["w6_86_browser.png"]["sha256"] == screenshot_hash.lower(), "Reviewed screenshot SHA256 differs")

    report, headers = saved_report(encoding)
    validation.update({
        "result": "PASS", "session": lock["session"], "reproducible_build_byte_equal": True,
        "metadata": {"report": report, "expected": EXPECTED_VERSION, "cached_response_headers": headers,
                     "snapshot_has_utf8_bom": SNAPSHOT.read_bytes().startswith(b"\xef\xbb\xbf"),
                     "supplemental_input_sha256": {path.name: digest(path.read_bytes())
                                                   for path in (SNAPSHOT, HEADERS, UPDATE_HELP, PLATFORM)}},
        "browser": {"result": "PASS", "product": browser["browserVersion"]["product"],
                    "evidence": evidence("browser_interaction", BROWSER, started),
                    "checks": {name: value["result"] for name, value in browser["checks"].items()},
                    "visual_reviewed": files["w6_86_browser.png"]},
        "gaps": GAPS, "next": HANDOFF,
    })
    if previous:
        validation["finalizer_recovery"] = {
            "previous_same_session_exit": previous,
            "resolution": "元数据快照用严格 UTF-8 解码并处理文件起始 BOM，重新核对全部证据。",
        }
    write_json(VALIDATION, validation)
    write_md(PRESERVATION, preservation_text(validation))
    write_md(PUBLISH, publish_text(report, headers, artifact, encoding))

    proofs = [evidence(name, path, started) for name, path in (
        ("本地 HTML 与八条剪法", HTML),
        ("清单 SHA256 与确定性复建", VALIDATION),
        ("卡片 ID、来源、日报周次及筛选保留", PRESERVATION),
        ("HTML 结构、重复 ID 与 node --check", VALIDATION),
        ("锚点、旧外链及八条片源映射", VALIDATION),
        ("UTF-8 分区统计和平台 v3 差异定位", ENCODING),
        ("离线 Chrome 交互、刷新和导出断言", BROWSER),
        ("发布参数与回读检查", PUBLISH),
        ("构建脚本", ROOT / "build_ux1.py"),
        ("Chrome 验证脚本", ROOT / "verify_ux1_browser.mjs"),
        ("收口脚本", Path(__file__)),
    )]
    proofs.extend(files.values())
    write_md(STATUS, status_text(validation, browser, report, lock, proofs))
    proofs.append(evidence("本地收口状态", STATUS, started))
    return {"result": "PASS", "session": lock["session"], "stage": "UX1", "evidence": proofs,
            "gaps": GAPS, "recommendation": HANDOFF}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reviewed-screenshot-sha256", required=True)
    args = parser.parse_args()
    lock = load_json(ROOT / "RUNNING.lock")
    previous = load_json(EXIT) if EXIT.exists() else None
    if previous:
        require(previous["session"] == lock["session"] and previous["stage"] == "UX1" and
                previous["result"] == "FAIL" and not previous["evidence"] and
                all("Unexpected UTF-8 BOM" in gap for gap in previous["gaps"]),
                "Existing EXIT is not this session's failed metadata preflight")
    try:
        result = finalize(lock, args.reviewed_screenshot_sha256, previous)
    except Exception as error:
        result = {"result": "FAIL", "session": lock["session"], "stage": "UX1", "evidence": [],
                  "gaps": [str(error)], "recommendation": "修复失败项后重新验证本地交付。"}
    serialized = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if previous:
        require(load_json(EXIT) == previous, "EXIT changed during local recovery")
        if result["result"] == "PASS":
            pending_exit = ROOT / ".EXIT_UX1.current-session.json"
            with pending_exit.open("x", encoding="utf-8", newline="\n") as file:
                file.write(serialized)
            replace(pending_exit, EXIT)
    else:
        with EXIT.open("x", encoding="utf-8", newline="\n") as file:
            file.write(serialized)
    print(json.dumps({"result": result["result"], "session": result["session"], "stage": "UX1",
                      "exit": str(EXIT), "evidence_count": len(result["evidence"]),
                      **({"errors": result["gaps"]} if result["result"] == "FAIL" else {})}, ensure_ascii=False))
    return 0 if result["result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
