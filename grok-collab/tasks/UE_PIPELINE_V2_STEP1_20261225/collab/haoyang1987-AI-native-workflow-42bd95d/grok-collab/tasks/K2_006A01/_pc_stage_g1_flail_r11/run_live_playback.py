"""G1_FLAIL 实时静音回放：沿用 G3_PHYS_G5 已去掉 -autoexit 的官方脚本（11a1773f…），只改 9.0s/270 帧与路径；计时条件与阈值逻辑不变（媒体钟到 DURATION 且首截图后再过 DURATION 才采 end.png）；采到后用 reap_ffplay / 墙钟+60s 超时回收 ffplay。禁止加 -autoexit。"""
import argparse
import ctypes
from ctypes import wintypes as wt
import datetime
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import time
import traceback
from PIL import ImageGrab

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

parser = argparse.ArgumentParser(description="G1_FLAIL 可见窗口实时静音回放，输出真实首尾截图与结果记录。禁止 ffplay -autoexit。")
parser.add_argument("--expected-sha256", required=True, help="播放前由主任务冻结的 G1_FLAIL 成片 SHA256")
parser.add_argument("--session-id", default=os.environ.get("CODEX_SESSION_ID"), help="主任务本轮真实会话 ID")
args = parser.parse_args()
if not re.fullmatch(r"[0-9a-fA-F]{64}", args.expected_sha256):
    parser.error("--expected-sha256 必须是完整的 64 位 SHA256")
if not args.session_id or args.session_id.lower() == "unknown":
    parser.error("必须提供主任务本轮真实会话 ID")

W = pathlib.Path(r"C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11")
D = W / "qa/g5_playback"
FILM = W / "out/K2_006A01_g1_flail_L7.mp4"
EXPECTED = args.expected_sha256.lower()
SOURCE_SCRIPT_SHA256 = "11a1773f7b05982c9b6d35b106a781914898ac984c7b312de32e37de6e9b92fb"  # G3_PHYS_G5 no-autoexit script this was adapted from (only path/duration/frame count)
DURATION = 9.0
FRAME_COUNT = 270
TITLE = "K2 G1_FLAIL G5 实时静音回放"
TZ = datetime.timezone(datetime.timedelta(hours=8), "Asia/Shanghai")
TIMEOUT_AFTER_WALL = 60.0  # 墙钟时长 + 此秒数后结束仍未退出的 ffplay，并如实记录
CMD = [r"C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffplay.exe",
       "-loglevel", "info", "-stats", "-an", "-sn", "-volume", "0",
       "-sync", "video", "-noframedrop", "-vf", "showinfo",
       "-window_title", TITLE, "-left", "80", "-top", "70", "-x", "800", "-y", "1000", str(FILM)]

if any((D / name).exists() for name in ("result.json", "start.png", "end.png", "ffplay_stderr.log")):
    parser.error("本目录已有回放证据；停止以免覆盖，交主任务处理")

def now():
    return datetime.datetime.now(TZ)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

u = ctypes.WinDLL("user32", use_last_error=True)
u.FindWindowW.argtypes = [wt.LPCWSTR, wt.LPCWSTR]
u.FindWindowW.restype = wt.HWND
u.IsWindowVisible.argtypes = [wt.HWND]
u.IsWindowVisible.restype = wt.BOOL
u.IsIconic.argtypes = [wt.HWND]
u.IsIconic.restype = wt.BOOL
u.SetWindowTextW.argtypes = [wt.HWND, wt.LPCWSTR]
u.SetWindowTextW.restype = wt.BOOL
u.SetWindowPos.argtypes = [wt.HWND, wt.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wt.UINT]
u.SetWindowPos.restype = wt.BOOL
u.SetForegroundWindow.argtypes = [wt.HWND]
u.GetWindowRect.argtypes = [wt.HWND, ctypes.POINTER(wt.RECT)]
u.GetWindowRect.restype = wt.BOOL
u.GetWindowThreadProcessId.argtypes = [wt.HWND, ctypes.POINTER(wt.DWORD)]
u.PostMessageW.argtypes = [wt.HWND, wt.UINT, wt.WPARAM, wt.LPARAM]
u.RedrawWindow.argtypes = [wt.HWND, ctypes.c_void_p, ctypes.c_void_p, wt.UINT]
try:
    u.SetProcessDPIAware()
except Exception:
    pass

hwnd = None
proc = None
frames = set()
last_pts = None
last_clock = None
max_dropped = 0
start_mono = None
shot_start_mono = None
finished = False
record = {
    "stage": "G1_FLAIL", "session": args.session_id,
    "player": "ffplay", "command": subprocess.list2cmdline(CMD), "argv": CMD,
    "muted": True, "mute_method": "-an -volume 0", "timezone": "Asia/Shanghai",
    "speed": 1.0, "seeking_performed": False, "repeats": 1, "attempt": 1, "failed_attempts_this_session": 0,
    "source_script_sha256": SOURCE_SCRIPT_SHA256,
    "script_sha256_before": None,  # filled with this file SHA at start (already no -autoexit)
    "script_sha256_after": None,
    "expected_duration_sec": DURATION, "expected_frames": FRAME_COUNT,
    "film": str(FILM), "film_sha256": sha(FILM),
    "start_local": None, "end_local": None, "wall_clock_sec": 0.0,
    "start_screenshot": None, "end_screenshot": None,
    "silent_playback": {"performed": False},
    "stderr_log": str(D / "ffplay_stderr.log"), "capture_method": "PIL.ImageGrab 原生桌面截图；播放器窗口像素未经编辑",
    "title_source": "ffplay -stats 媒体时钟与 Windows 本地墙钟；SetWindowTextW 更新标题",
    "technical_log_boundary": "showinfo 与 stats 仅佐证可见实时播放器；帧日志本身不构成实时回放通过",
    "execution_method": "同步阻塞读取 ffplay stderr 事件流；无 sleep、进程状态轮询或文件轮询"
}



def self_sha256():
    return hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()


def reap_ffplay(reason="cleanup"):
    """Confirm our ffplay child has exited. Prefer WM_CLOSE (no -autoexit); after a short wait, terminate then kill. Record honestly."""
    global proc, hwnd
    info = {"reason": reason, "terminate_used": False, "kill_used": False, "exit_code": None, "exited": False}
    if hwnd:
        try:
            record["graceful_close_message_posted"] = bool(u.PostMessageW(hwnd, 0x0010, 0, 0))
        except Exception as e:
            info["post_close_error"] = str(e)
    if proc is None:
        info["exited"] = True
        record["ffplay_reap"] = info
        return info
    try:
        proc.wait(timeout=8)
    except Exception:
        pass
    if proc.poll() is None:
        info["terminate_used"] = True
        try:
            proc.terminate()
            proc.wait(timeout=5)
        except Exception:
            pass
    if proc.poll() is None:
        info["kill_used"] = True
        try:
            proc.kill()
            proc.wait(timeout=5)
        except Exception as e:
            info["kill_error"] = str(e)
    info["exit_code"] = proc.poll()
    info["exited"] = proc.poll() is not None
    record["ffplay_reap"] = info
    record["ffplay_exit_code"] = info["exit_code"]
    record["ffplay_exited"] = info["exited"]
    if not info["exited"]:
        record.setdefault("warnings", [])
        if isinstance(record.get("warnings"), list):
            record["warnings"].append("ffplay still alive after reap")
    return info

def title_at(clock, stamp, done=False):
    marker = " 完成" if done else ""
    return f"ffplay G1_FLAIL G5 | {min(clock,DURATION):05.2f}/{DURATION:05.2f}s 静音{marker} | {stamp.strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]} +08:00"

def screenshot(name, clock, done=False):
    if not u.IsWindowVisible(hwnd) or u.IsIconic(hwnd):
        raise RuntimeError("ffplay 窗口不可见或已最小化")
    stamp = now()
    if not u.SetWindowTextW(hwnd, title_at(clock, stamp, done)):
        raise ctypes.WinError(ctypes.get_last_error())
    u.RedrawWindow(hwnd, None, None, 0x0101)
    try:
        ctypes.WinDLL("dwmapi").DwmFlush()
    except Exception:
        pass
    rect = wt.RECT()
    if not u.GetWindowRect(hwnd, ctypes.byref(rect)):
        raise ctypes.WinError(ctypes.get_last_error())
    box = (rect.left, rect.top, rect.right, rect.bottom)
    if rect.right - rect.left < 200 or rect.bottom - rect.top < 200:
        raise RuntimeError(f"ffplay 窗口尺寸无效：{box}")
    p = D / name
    ImageGrab.grab(bbox=box).save(p)
    return {"path": str(p), "sha256": sha(p), "local_time": stamp.isoformat(),
            "media_clock_sec": clock, "window_rect": list(box), "visible": True}

try:
    if record["film_sha256"] != EXPECTED:
        raise RuntimeError("回放前成片 SHA256 与冻结值不符")
    record["player_launch_local"] = now().isoformat()
    start_mono = time.perf_counter()
    proc = subprocess.Popen(CMD, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    record["pid"] = proc.pid
    print(json.dumps({"event": "player_launched", "pid": proc.pid, "player_launch_local": record["player_launch_local"]}), flush=True)
    pending = ""
    with (D / "ffplay_stderr.log").open("wb") as log:
        while True:
            chunk = proc.stderr.read1(8192)
            if not chunk:
                if not finished:
                    raise RuntimeError("实时回放及结束截图完成前，ffplay stderr 已关闭")
                break
            log.write(chunk)
            log.flush()
            pending += chunk.decode("utf-8", errors="replace")
            lines = re.split(r"[\r\n]", pending)
            pending = lines.pop()
            for raw_line in lines:
                line = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", raw_line)
                frame = re.search(r"\bn:\s*(\d+)\s+pts:\s*(-?\d+)\s+pts_time:([.\-\d]+)", line)
                if frame:
                    frames.add(int(frame.group(1)))
                    last_pts = float(frame.group(3))
                stat = re.search(r"^\s*(-?\d+\.\d+)\s+(?:M-V|A-V):\s*[+\-\d.]+\s+fd=\s*(\d+)", line)
                if not stat or finished:
                    continue
                clock = float(stat.group(1))
                last_clock = clock
                max_dropped = max(max_dropped, int(stat.group(2)))
                if hwnd is None:
                    hwnd = u.FindWindowW(None, TITLE)
                    if not hwnd:
                        if time.perf_counter() - start_mono > 3.0:
                            raise RuntimeError("播放开始三秒内未找到可见 ffplay 窗口")
                        continue
                    owner = wt.DWORD()
                    u.GetWindowThreadProcessId(hwnd, ctypes.byref(owner))
                    if owner.value != proc.pid:
                        raise RuntimeError(f"ffplay 窗口所属进程不符：{owner.value} != {proc.pid}")
                    if not u.SetWindowPos(hwnd, wt.HWND(-1), 0, 0, 0, 0, 0x0043):
                        raise ctypes.WinError(ctypes.get_last_error())
                    u.SetForegroundWindow(hwnd)
                    record["hwnd"] = hwnd
                u.SetWindowTextW(hwnd, title_at(clock, now()))
                if record["start_screenshot"] is None and clock >= 0.10 and len(frames) >= 2:
                    if clock > 1.0:
                        raise RuntimeError(f"开始截图未在起始一秒内采得：媒体时钟 {clock}")
                    shot = screenshot("start.png", clock)
                    record["start_screenshot"] = shot["path"]
                    record["start_capture"] = shot
                    record["start_local"] = shot["local_time"]
                    shot_start_mono = time.perf_counter()
                    print(json.dumps({"event": "start_screenshot", **shot}), flush=True)
                if (shot_start_mono is not None and clock >= DURATION and
                        time.perf_counter() - shot_start_mono >= DURATION and
                        len(frames) == FRAME_COUNT and FRAME_COUNT - 1 in frames):
                    shot = screenshot("end.png", clock, True)
                    record["end_screenshot"] = shot["path"]
                    record["end_capture"] = shot
                    record["end_local"] = shot["local_time"]
                    record["launch_to_end_sec"] = round(time.perf_counter() - start_mono, 6)
                    record["screenshot_span_sec"] = round((datetime.datetime.fromisoformat(shot["local_time"]) - datetime.datetime.fromisoformat(record["start_capture"]["local_time"])).total_seconds(), 6)
                    record["wall_clock_sec"] = record["screenshot_span_sec"]
                    record["media_clock_at_end_sec"] = clock
                    record["last_frame_pts_sec"] = last_pts
                    record["frame_log_count"] = len(frames)
                    record["dropped_frames_reported"] = max_dropped
                    record["film_sha256_after"] = sha(FILM)
                    if record["film_sha256_after"] != EXPECTED:
                        raise RuntimeError("回放后成片 SHA256 与冻结值不符")
                    if max_dropped:
                        raise RuntimeError(f"ffplay 报告丢帧数：{max_dropped}")
                    if record["screenshot_span_sec"] < DURATION:
                        raise RuntimeError(f"首尾截图墙钟间隔不足 {DURATION} 秒")
                    record["silent_playback"] = {"performed": True, "muted": True, "wall_clock_sec": record["wall_clock_sec"], "status": "\u5b8c\u6574\u53ef\u89c1\u672c\u5730\u64ad\u653e\u5668\u5b9e\u65f6\u9759\u97f3\u56de\u653e\u5df2\u5b8c\u6210"}
                    finished = True
                    print(json.dumps({"event": "end_screenshot", **shot, "wall_clock_sec": record["wall_clock_sec"]}), flush=True)
                    record["graceful_close_message_posted"] = bool(u.PostMessageW(hwnd, 0x0010, 0, 0))
                    break
                if start_mono is not None and time.perf_counter() - start_mono > (DURATION + TIMEOUT_AFTER_WALL):
                    raise TimeoutError(f"ffplay 超时：自启动已超过 {DURATION + TIMEOUT_AFTER_WALL:.0f} 秒（墙钟 {DURATION}+{TIMEOUT_AFTER_WALL:.0f}），结束进程并如实记录")
                if shot_start_mono is not None and time.perf_counter() - shot_start_mono > (DURATION + TIMEOUT_AFTER_WALL):
                    raise TimeoutError(f"开始截图后 {DURATION + TIMEOUT_AFTER_WALL:.0f} 秒内，播放器未产出完整回放证据；结束 ffplay 并如实记录")
            if finished:
                break
except Exception as exc:
    record["error"] = traceback.format_exc()
    record["error_type"] = type(exc).__name__
    record["timed_out"] = isinstance(exc, TimeoutError)
    record["silent_playback"] = {"performed": False, "status": "\u5b9e\u65f6\u9759\u97f3\u56de\u653e\u672a\u5b8c\u6210", "error": record["error"], "timed_out": record["timed_out"]}
    record["end_local"] = now().isoformat()
    if start_mono is not None:
        record["wall_clock_sec"] = round(time.perf_counter() - start_mono, 6)
finally:
    record["frame_log_count"] = len(frames)
    record["last_frame_pts_sec"] = last_pts
    record["last_media_clock_sec"] = last_clock
    if (D / "ffplay_stderr.log").exists():
        record["stderr_log_sha256"] = sha(D / "ffplay_stderr.log")
    reap_ffplay("finally_after_playback")
    if not record.get("ffplay_exited"):
        if record["silent_playback"].get("performed"):
            record.setdefault("warnings", [])
            if isinstance(record.get("warnings"), list):
                record["warnings"].append("playback evidence complete but ffplay failed to exit")
        else:
            record["silent_playback"] = {"performed": False, "status": "ffplay 未在超时内退出", "error": record.get("error")}
    record["result"] = "PASS" if record["silent_playback"]["performed"] else "FAIL"
    _self = self_sha256()
    record["script_sha256_before"] = _self
    record["script_sha256_after"] = _self
    with (D / "result.json").open("w", encoding="utf-8", newline="\n") as f:
        json.dump(record, f, ensure_ascii=False, indent=2)
    # official gate path required by BRIEF / validator
    g5 = W / "qa" / "g5_playback.json"
    with g5.open("w", encoding="utf-8", newline="\n") as f:
        json.dump(record, f, ensure_ascii=False, indent=2)
    print(json.dumps(record, ensure_ascii=False, indent=2), flush=True)
