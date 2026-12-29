# Background host for mcp-for-blender (ahujasid) addon.
# Upstream addon refuses to start in `blender -b` because it relies on bpy.app.timers
# to drain its command queue. Here the SAME upstream BlenderMCPServer class is used,
# but the socket is bound by this shim to 127.0.0.1 only and the queue is pumped
# by a main-thread loop (still single main thread for all bpy access).
# Usage: blender --background --factory-startup <blend> --python mcp_bg_host.py -- \
#          --addon <addon.py> --host 127.0.0.1 --port 9876 --state <dir> --max-min 150
import bpy, sys, os, time, json, socket, threading, importlib.util, datetime, argparse, traceback

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--addon", required=True)
ap.add_argument("--host", default="127.0.0.1")
ap.add_argument("--port", type=int, default=9876)
ap.add_argument("--state", required=True)
ap.add_argument("--max-min", type=float, default=150.0)
a = ap.parse_args(argv)
if a.host not in ("127.0.0.1", "localhost"):
    raise SystemExit("REFUSE non-loopback host " + a.host)
os.makedirs(a.state, exist_ok=True)
os.environ["BLENDERMCP_NO_UPDATE_CHECK"] = "1"
os.environ["DISABLE_TELEMETRY"] = "true"

def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")

def wjson(name, obj):
    p = os.path.join(a.state, name)
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
    os.replace(tmp, p)

stop_file = os.path.join(a.state, "STOP")
if os.path.exists(stop_file):
    os.remove(stop_file)

spec = importlib.util.spec_from_file_location("blendermcp_addon_bg", a.addon)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
try:
    mod.register()  # props/classes; upstream auto-start returns early in background
except Exception as e:
    print("HOST register() warning:", e)

srv = mod.BlenderMCPServer(host="127.0.0.1", port=a.port)
srv.running = True
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
    s.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
s.bind(("127.0.0.1", a.port))
s.listen(5)
srv.socket = s
srv.server_thread = threading.Thread(target=srv._server_loop, daemon=True)
srv.server_thread.start()
bpy.types.blendermcp_server = srv
info = {"pid": os.getpid(), "host": "127.0.0.1", "port": a.port, "blend": bpy.data.filepath,
        "addon": a.addon, "addon_bl_info_version": list(mod.bl_info.get("version", ())),
        "blender": bpy.app.version_string, "background": bpy.app.background, "started": now()}
wjson("host_ready.json", info)
print("HOST_READY", json.dumps(info), flush=True)

t0 = time.time(); last_hb = 0; drains = 0; reason = "max_minutes"
try:
    while time.time() - t0 < a.max_min * 60:
        if os.path.exists(stop_file):
            reason = "stop_file"; break
        srv._drain_command_queue()
        drains += 1
        if time.time() - last_hb > 30:
            wjson("host_heartbeat.json", {"pid": os.getpid(), "ts": now(), "uptime_s": round(time.time() - t0, 1),
                                          "queue_size": srv.command_queue.qsize()})
            last_hb = time.time()
        time.sleep(0.05)
except Exception:
    reason = "exception"; traceback.print_exc()
finally:
    try:
        srv.stop()
    except Exception as e:
        print("HOST stop warning:", e)
    wjson("host_exit.json", {"pid": os.getpid(), "ts": now(), "reason": reason,
                             "uptime_s": round(time.time() - t0, 1)})
    print("HOST_EXIT", reason, flush=True)
