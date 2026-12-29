import ctypes
from ctypes import wintypes as wt
import datetime
import hashlib
import json
import os
import pathlib
import re
import subprocess
import time
import traceback
from PIL import ImageGrab

W = pathlib.Path(r"C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1")
D = W / "qa/g5_playback_r2"
FILM = W / "out/K2_007A01_g1_S01-S04.mp4"
EXPECTED = "182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b"
TITLE = "K2 G5 realtime silent playback r2"
TZ = datetime.timezone(datetime.timedelta(hours=8), "Asia/Shanghai")
CMD = [r"C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffplay.exe",
       "-loglevel", "info", "-stats", "-an", "-sn", "-volume", "0",
       "-sync", "video", "-noframedrop", "-vf", "showinfo",
       "-window_title", TITLE, "-left", "80", "-top", "70", "-x", "720", "-y", "900", str(FILM)]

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
    "stage": "G1_r2", "session": os.environ["CODEX_SESSION_ID"],
    "player": "ffplay", "command": subprocess.list2cmdline(CMD), "argv": CMD,
    "muted": True, "mute_method": "-an -volume 0", "timezone": "Asia/Shanghai",
    "speed": 1.0, "seeking_performed": False, "repeats": 1, "attempt": 2, "failed_attempts_this_session": 1, "previous_failed_attempt": str(D / "attempt1_result.json"),
    "film": str(FILM), "film_sha256": sha(FILM),
    "start_local": None, "end_local": None, "wall_clock_sec": 0.0,
    "start_screenshot": None, "end_screenshot": None,
    "silent_playback": {"performed": False},
    "stderr_log": str(D / "ffplay_stderr.log"), "capture_method": "PIL.ImageGrab native desktop capture; unedited player-window pixels",
    "title_source": "ffplay -stats media clock and Windows local wall clock; title updated with SetWindowTextW",
    "technical_log_boundary": "showinfo and stats corroborate the visible live player; frame logging alone is not a live-playback pass"
}

def title_at(clock, stamp, done=False):
    marker = " COMPLETE" if done else ""
    return f"ffplay G5 | {min(clock,16.0):05.2f}/16.00s MUTE{marker} | {stamp.strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]} +08:00"

def screenshot(name, clock, done=False):
    if not u.IsWindowVisible(hwnd) or u.IsIconic(hwnd):
        raise RuntimeError("ffplay window is not visible or is minimized")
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
        raise RuntimeError(f"ffplay window bounds invalid: {box}")
    p = D / name
    ImageGrab.grab(bbox=box).save(p)
    return {"path": str(p), "sha256": sha(p), "local_time": stamp.isoformat(),
            "media_clock_sec": clock, "window_rect": list(box), "visible": True}

try:
    if record["film_sha256"] != EXPECTED:
        raise RuntimeError("Frozen film SHA256 mismatch before live playback")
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
                    raise RuntimeError("ffplay stderr closed before live playback and end screenshot completed")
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
                            raise RuntimeError("No visible ffplay player window found within first three playback seconds")
                        continue
                    owner = wt.DWORD()
                    u.GetWindowThreadProcessId(hwnd, ctypes.byref(owner))
                    if owner.value != proc.pid:
                        raise RuntimeError(f"ffplay window owner mismatch: {owner.value} != {proc.pid}")
                    if not u.SetWindowPos(hwnd, wt.HWND(-1), 0, 0, 0, 0, 0x0043):
                        raise ctypes.WinError(ctypes.get_last_error())
                    u.SetForegroundWindow(hwnd)
                    record["hwnd"] = hwnd
                u.SetWindowTextW(hwnd, title_at(clock, now()))
                if record["start_screenshot"] is None and clock >= 0.10 and len(frames) >= 2:
                    if clock > 1.0:
                        raise RuntimeError(f"Live playback start screenshot was not captured near the start: media clock {clock}")
                    shot = screenshot("start.png", clock)
                    record["start_screenshot"] = shot["path"]
                    record["start_capture"] = shot
                    record["start_local"] = shot["local_time"]
                    shot_start_mono = time.perf_counter()
                    print(json.dumps({"event": "start_screenshot", **shot}), flush=True)
                if (shot_start_mono is not None and clock >= 16.0 and
                        time.perf_counter() - shot_start_mono >= 16.0 and len(frames) == 480 and 479 in frames):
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
                        raise RuntimeError("Frozen film SHA256 mismatch after live playback")
                    if max_dropped:
                        raise RuntimeError(f"ffplay reported {max_dropped} dropped frames")
                    if record["screenshot_span_sec"] < 16.0:
                        raise RuntimeError("Screenshot wall-clock span below 16.0 seconds")
                    record["silent_playback"] = {"performed": True, "muted": True, "wall_clock_sec": record["wall_clock_sec"], "status": "\u5b8c\u6574\u53ef\u89c1\u672c\u5730\u64ad\u653e\u5668\u5b9e\u65f6\u9759\u97f3\u56de\u653e\u5df2\u5b8c\u6210"}
                    finished = True
                    print(json.dumps({"event": "end_screenshot", **shot, "wall_clock_sec": record["wall_clock_sec"]}), flush=True)
                    record["graceful_close_message_posted"] = bool(u.PostMessageW(hwnd, 0x0010, 0, 0))
                    break
                if shot_start_mono is not None and time.perf_counter() - shot_start_mono > 22.0:
                    raise RuntimeError("Live player did not yield all completion evidence within 22 seconds after the start screenshot")
            if finished:
                break
except Exception:
    record["error"] = traceback.format_exc()
    record["silent_playback"] = {"performed": False, "status": "\u5b9e\u65f6\u9759\u97f3\u56de\u653e\u672a\u5b8c\u6210", "error": record["error"]}
    record["end_local"] = now().isoformat()
    if start_mono is not None:
        record["wall_clock_sec"] = round(time.perf_counter() - start_mono, 6)
    if hwnd:
        record["graceful_close_message_posted"] = bool(u.PostMessageW(hwnd, 0x0010, 0, 0))
finally:
    record["frame_log_count"] = len(frames)
    record["last_frame_pts_sec"] = last_pts
    record["last_media_clock_sec"] = last_clock
    if (D / "ffplay_stderr.log").exists():
        record["stderr_log_sha256"] = sha(D / "ffplay_stderr.log")
    with (W / "qa/g5_playback_r2.json").open("w", encoding="utf-8", newline="\n") as f:
        json.dump(record, f, ensure_ascii=False, indent=2)
    print(json.dumps(record, ensure_ascii=False, indent=2), flush=True)
