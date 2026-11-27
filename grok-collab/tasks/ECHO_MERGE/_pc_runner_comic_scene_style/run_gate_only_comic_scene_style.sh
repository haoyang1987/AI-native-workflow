#!/bin/bash
# 只重跑 COMIC_SCENE_STYLE 官方 gate：不启动 Codex，不覆盖 r1 FAIL 旗。
# 用法：run_gate_only_comic_scene_style.sh <ORIG_SEG_DIR>
# ORIG_SEG_DIR 默认/应为 C:/Users/Admin/Documents/Codex/echo_comic_scene_style
set -u
now(){ date '+%Y-%m-%dT%H:%M:%S+08:00'; }
ORIG="${1:?ORIG_SEG_DIR}"
EXD=$(cd "$(dirname "$0")" && pwd)
TAG=comic_scene_style_gate_fix
GATEPY="$EXD/gate_comic_scene_style.py"
PY=/c/Users/Admin/Documents/Codex/_tools/python312/python.exe
[ -x "$PY" ] || PY=python
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8

file_sha(){ "$PY" -c 'import hashlib,sys
h=hashlib.sha256()
with open(sys.argv[1],"rb") as f:
    for c in iter(lambda:f.read(1024*1024), b""):
        h.update(c)
print(h.hexdigest())' "$1"; }

OUT="$ORIG/gate_fix"
RD="$OUT/runner"; LD="$RD/logs"; mkdir -p "$LD"
RLOG="$LD/$TAG.runner.log"; FLAG="$RD/EXIT_runner_$TAG.flag"; ST="$RD/STATUS_runner_$TAG.md"
GLOG="$LD/gate_full_$TAG.log"
R1FLAG="$ORIG/runner/EXIT_runner_comic_scene_style.flag"

EXPECT_GATE=54b568e4752c0adce6d8210e3e9102b0a978d158dfb1a4222ced8ac9ea61b3b2
EXPECT_BRIEF=1479d58af14c8329cf67e578c7cb9458dbccd728054f7e7df886c3e84ce2e23d
EXPECT_ZIP=e2d37d20f8ecc749a0d8d7ad98321ab241ca9ba27d7786bb0ddf7f8329cc6852
EXPECT_APP=865feb27aaea868daa9527363f6b10a3c1b226855dd6f892bd568054bb21e9b8
EXPECT_REND=89e673ad045667f45cb7706417d4882c996083720a733f4c5fc121ce05c0c81d
EXPECT_CSS=1fee7545c13d75cea733363d3d3fb787a93db33fb89ab703f9d47599abe01500
EXPECT_SCENE=ff3f40a2a76f4106785026b18de6617bef4f67ebba341e14437556db13e8a0e2
EXPECT_R1FLAG=c3972f2defbfaecc391b8941786dc13d45b3f3c79c7d8074acd1f25a4a7fa09c

L(){ echo "$1" >> "$RLOG"; }
S(){ echo "$1" >> "$ST"; }

: > "$RLOG"; : > "$ST"
L "GATE_ONLY_START $(now) orig=$ORIG"
S "# COMIC_SCENE_STYLE gate-only re-run"
S "- 开始：$(now)"

fail_pre(){
  L "PRECHECK_FAIL $1"
  S "- 预检失败：$1（$(now)）"
  echo "FAIL $TAG precheck $1 $(now)" > "$FLAG"
  echo "PRECHECK_FAIL" >&2
  echo "$1" >&2
  exit 2
}

[ -f "$GATEPY" ] || fail_pre "missing_gate_py"
GOT=$(file_sha "$GATEPY")
[ "$GOT" = "$EXPECT_GATE" ] || fail_pre "gate_py_sha_mismatch:$GOT"

if [ -f "$R1FLAG" ]; then
  GOT=$(file_sha "$R1FLAG")
  [ "$GOT" = "$EXPECT_R1FLAG" ] || fail_pre "r1_flag_changed:$GOT"
else
  L "WARN r1 flag missing at $R1FLAG (continue if reconstructed tree)"
  S "- 注意：未找到 r1 旗 $R1FLAG"
fi

BRIEF="$ORIG/in/BRIEF_COMIC_SCENE_STYLE.md"
[ -f "$BRIEF" ] || fail_pre "missing_style_brief"
GOT=$(file_sha "$BRIEF")
[ "$GOT" = "$EXPECT_BRIEF" ] || fail_pre "style_brief_sha_mismatch:$GOT"

APP="$ORIG/out/dist/site/app.mjs"
REND="$ORIG/out/dist/site/views/render.mjs"
CSS="$ORIG/out/dist/site/styles.css"
SCENE="$ORIG/out/dist/site/views/comic-scene.mjs"
for p in "$APP" "$REND" "$CSS" "$SCENE"; do
  [ -f "$p" ] || fail_pre "missing_site:$(basename "$p")"
done
GOT=$(file_sha "$APP"); [ "$GOT" = "$EXPECT_APP" ] || fail_pre "app_sha_mismatch:$GOT"
GOT=$(file_sha "$REND"); [ "$GOT" = "$EXPECT_REND" ] || fail_pre "render_sha_mismatch:$GOT"
GOT=$(file_sha "$CSS"); [ "$GOT" = "$EXPECT_CSS" ] || fail_pre "css_sha_mismatch:$GOT"
GOT=$(file_sha "$SCENE"); [ "$GOT" = "$EXPECT_SCENE" ] || fail_pre "comic_scene_sha_mismatch:$GOT"

if [ -f "$ORIG/box_sync_comic_scene_style_clean.zip" ]; then
  GOT=$(file_sha "$ORIG/box_sync_comic_scene_style_clean.zip")
  [ "$GOT" = "$EXPECT_ZIP" ] || fail_pre "clean_zip_sha_mismatch:$GOT"
fi

# 禁止误跑会新开 Codex 的整段 runner
if [ "${GATE_ONLY:-1}" != 1 ]; then
  fail_pre "GATE_ONLY_not_set"
fi

gr=1
"$PY" "$GATEPY" "$ORIG" > "$GLOG" 2>&1 && gr=0
L "GATE rc=$gr log=$GLOG $(now)"
S "- gate rc=$gr（$(now)）"

if ! grep -q '^GATE_FULL=' "$GLOG" 2>/dev/null; then
  line="FAIL $TAG gate_log_form_missing gate_rc=$gr $(now)"
  { echo "$line"
    echo "evidence=$GLOG sha256=$(file_sha "$GLOG")"
    echo "runner_log=$RLOG"
    echo "gate_py=$GATEPY sha256=$EXPECT_GATE"
    echo "codex_exit=skipped_gate_only"
  } > "$FLAG"
  S "- 结束：$(now) 结论 **FAIL**（gate_log_form_missing）"
  exit 1
fi

if [ $gr -eq 0 ]; then
  verd=PASS; why=gate_ok
else
  verd=FAIL; why="gate_rc=$gr"
fi
line="$verd $TAG $why $(now)"
L "EXIT $line"
S "- 结束：$(now) 结论 **$verd**（$why）；旗 $FLAG"
{ echo "$line"
  echo "evidence=$GLOG sha256=$(file_sha "$GLOG")"
  echo "evidence=$RLOG sha256=$(file_sha "$RLOG")"
  echo "runner_log=$RLOG"
  echo "gate_py=$GATEPY sha256=$EXPECT_GATE"
  echo "codex_exit=skipped_gate_only"
  echo "orig_seg=$ORIG"
  echo "r1_flag=$R1FLAG"
} > "$FLAG.tmp" && mv "$FLAG.tmp" "$FLAG"
echo "$verd rc=$gr"
echo "flag=$FLAG"
echo "log=$GLOG"
cat "$GLOG"
exit $gr
