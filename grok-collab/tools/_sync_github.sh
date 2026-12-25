#!/usr/bin/env bash
# 把 /workspace/tasks 的文本资料同步到私有仓库 haoyang1987/AI-native-workflow 的 grok/collab 分支
# 用法：bash /workspace/tasks/_sync_github.sh [--no-push]
#   --no-push  只同步到本地 clone 并扫描，不 commit、不推送（首次初始化用）
# 凭据：只从环境变量 GITHUB_TOKEN_AINW 读取，通过临时 http.extraheader 传给 git；
#       不打印、不写入文件 / git config / remote URL。
set -euo pipefail

SRC=/workspace/tasks
CLONE=/workspace/gh/AI-native-workflow
DEST_DIR=grok-collab
BRANCH=grok/collab
REMOTE_URL=https://github.com/haoyang1987/AI-native-workflow.git
MAX_BYTES=1048576   # 1MB
NO_PUSH=0
[ "${1:-}" = "--no-push" ] && NO_PUSH=1

die() { echo "错误：$*" >&2; exit 1; }

if [ "$NO_PUSH" -eq 0 ]; then
  [ -n "${GITHUB_TOKEN_AINW:-}" ] || die "环境变量 GITHUB_TOKEN_AINW 未设置"
fi
[ -d "$SRC" ] || die "找不到 $SRC"
[ -d "$CLONE/.git" ] || die "找不到本地 clone $CLONE"

auth_git() {
  git -c http.extraheader="Authorization: Basic $(printf 'x-access-token:%s' "$GITHUB_TOKEN_AINW" | base64 -w0)" "$@"
}

cd "$CLONE"
[ "$(git remote get-url origin)" = "$REMOTE_URL" ] || die "origin 不是 $REMOTE_URL"
cur=$(git rev-parse --abbrev-ref HEAD)
[ "$cur" = "$BRANCH" ] || git checkout "$BRANCH"
if [ -n "$(git status --porcelain)" ]; then
  echo "提示：本地 clone 有未提交改动，将一并检查（只提交 $DEST_DIR/ 下的内容）"
fi

# 先拉远端分支（快进），避免与他人推送冲突
if [ "$NO_PUSH" -eq 0 ]; then
  if auth_git ls-remote --exit-code --heads origin "$BRANCH" >/dev/null 2>&1; then
    auth_git fetch -q origin "$BRANCH"
    git merge -q --ff-only "origin/$BRANCH" || die "本地分支与 origin/$BRANCH 无法快进，请人工处理（不要 force）"
  fi
fi

STAGE=$(mktemp -d)
trap 'rm -rf "$STAGE"' EXIT

# 1) 复制 + 大文件/非文本过滤 + 密钥扫描（在临时目录里做，不动源文件）
python3 - "$SRC" "$STAGE/tasks" "$STAGE/LARGE_FILES.md" "$STAGE/scan_report.txt" "$MAX_BYTES" <<'PY'
import os, sys, re, hashlib, shutil
src, out, large_md, report, maxb = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
TEXT_EXT = {'.md','.markdown','.json','.txt','.html','.htm','.py','.js','.mjs','.cjs','.ts','.csv','.tsv',
            '.yaml','.yml','.toml','.sh','.ps1','.css','.xml','.ini','.cfg'}
SKIP_DIRS = {'.git','__pycache__','node_modules','tasks_snapshot','local_only'}  # runner 任务快照会自我嵌套，路径过长，不进仓库
large, hits, skipped_snapshots = [], [], []
# 高置信密钥形态 -> 直接替换为 <REDACTED>
STRONG = [
  (re.compile(r'ghp_[A-Za-z0-9]{20,}'), 'ghp_'),
  (re.compile(r'github_pat_[A-Za-z0-9_]{20,}'), 'github_pat_'),
  (re.compile(r'(?<![A-Za-z0-9])sk-[A-Za-z0-9_\-]{16,}'), 'sk-'),
  (re.compile(r'xox[abprs]-[A-Za-z0-9\-]{10,}'), 'xox'),
  (re.compile(r'AKIA[0-9A-Z]{16}'), 'AKIA'),
  (re.compile(r'(?i)(Bearer\s+)[A-Za-z0-9._\-~+/=]{12,}'), 'Bearer'),
  (re.compile(r'(?i)(token=)[^\s&"\'<>]{6,}'), 'token='),
  (re.compile(r'(?i)((?:app_secret|client_secret|secret|password|passwd|api_key|access_token)["\']?\s*[:=]\s*["\']?)[^\s"\'<>,;]{6,}'), 'kv'),
]
# 只是词语提及（无值）时仅记录，不改
WEAK = re.compile(r'(?i)ghp_|github_pat_|(?<![A-Za-z0-9])sk-|xox[abprs]-|AKIA|token=|secret|password|app_secret|Bearer')

for root, dirs, files in os.walk(src):
    rel_dir = os.path.relpath(root, src)
    for d in list(dirs):
        if d == 'tasks_snapshot':
            rel_s = d if rel_dir == '.' else os.path.join(rel_dir, d)
            skipped_snapshots.append(rel_s)
    dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
    for fn in sorted(files):
        p = os.path.join(root, fn)
        rel = os.path.relpath(p, src)
        if os.path.islink(p) or rel == '_sync_github.sh':
            continue  # 同步脚本本身原样放到 grok-collab/tools/，不进 tasks/
        size = os.path.getsize(p)
        ext = os.path.splitext(fn)[1].lower()
        data = open(p, 'rb').read()
        is_text = ext in TEXT_EXT and b'\x00' not in data[:8192]
        if is_text:
            try:
                text = data.decode('utf-8')
            except UnicodeDecodeError:
                is_text = False
        if not is_text or size > maxb:
            reason = '超过 1MB' if is_text else '图片/视频/二进制或非白名单类型'
            large.append((rel, size, hashlib.sha256(data).hexdigest()[:12], reason))
            continue
        new = text
        for rx, tag in STRONG:
            def sub(m, tag=tag, rel=rel):
                hits.append((rel, tag, '替换为 <REDACTED>'))
                return (m.group(1) if m.groups() else '') + '<REDACTED>'
            new = rx.sub(sub, new)
        for i, line in enumerate(new.splitlines(), 1):
            for m in WEAK.finditer(line):
                if '<REDACTED>' not in line:
                    hits.append((rel, m.group(0), f'第 {i} 行仅为词语提及、无密钥值，保留'))
        dst = os.path.join(out, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, 'w', encoding='utf-8', newline='') as f:
            f.write(new)
        shutil.copystat(p, dst)

with open(large_md, 'w', encoding='utf-8') as f:
    f.write('# 未复制的大文件与非文本文件\n\n')
    f.write('> 由 `/workspace/tasks/_sync_github.sh` 自动生成。规则：只收文本（md/json/txt/html/py/js/csv 等）；'
            '单个文件超过 1MB、或图片/视频/二进制，一律不进仓库，只在此登记。原文件留在 Grok box 上。\n'
            '> 任务卡里引用的 `/workspace/playable`、`/workspace/k2`、`/workspace/neo` 等路径下的文件也都不在本仓库，引用原样保留。\n\n')
    f.write(f'共 {len(large)} 个。\n\n')
    f.write('| box 路径 | 大小（字节） | sha256 前 12 位 | 原因 |\n|---|---|---|---|\n')
    for rel, size, h, reason in large:
        f.write(f'| `/workspace/tasks/{rel}` | {size:,} | `{h}` | {reason} |\n')
    f.write('\n## 跳过的 runner 任务快照\n\n')
    f.write('以下 `tasks_snapshot` 目录未复制：它们是派活时对 `/workspace/tasks` 的快照，且部分发生自我嵌套，路径会超过系统限制。原目录留在 box 上。\n\n')
    if skipped_snapshots:
        for rel in skipped_snapshots:
            f.write(f'- `/workspace/tasks/{rel}`\n')
    else:
        f.write('（本轮没有发现）\n')
with open(report, 'w', encoding='utf-8') as f:
    for h in hits:
        f.write('\t'.join(h) + '\n')
print(f'大文件/非文本 {len(large)} 个；扫描命中 {len(hits)} 处')
PY

# 2) 落到本地 clone
mkdir -p "$CLONE/$DEST_DIR"
rm -rf "$CLONE/$DEST_DIR/tasks"
cp -a "$STAGE/tasks" "$CLONE/$DEST_DIR/tasks"   # 整体替换，源里删掉的文件这里也会删
cp "$STAGE/LARGE_FILES.md" "$CLONE/$DEST_DIR/LARGE_FILES.md"
mkdir -p "$CLONE/$DEST_DIR/tools" && cp "$SRC/_sync_github.sh" "$CLONE/$DEST_DIR/tools/_sync_github.sh"
if [ -s "$STAGE/scan_report.txt" ]; then
  echo "== 密钥扫描（tasks/）=="; cat "$STAGE/scan_report.txt"
fi

# 3) 全目录二次扫描：高置信密钥一律阻断提交
if grep -rInE 'ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|(^|[^A-Za-z0-9])sk-[A-Za-z0-9_-]{16,}|xox[abprs]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}' "$CLONE/$DEST_DIR" ; then
  die "grok-collab/ 中仍有疑似密钥，停止提交"
fi

[ "$NO_PUSH" -eq 1 ] && { echo "已同步到本地 clone（--no-push，未提交）"; exit 0; }

# 4) 有变化才提交、推送
cd "$CLONE"
git add -A -- "$DEST_DIR"
if git diff --cached --quiet -- "$DEST_DIR"; then
  ahead=$(git rev-list --count "origin/$BRANCH..HEAD" 2>/dev/null || echo 0)
  if [ "$ahead" = "0" ]; then
    echo "无变化，退出。"
    exit 0
  fi
  echo "无新改动，但本地领先 origin/$BRANCH $ahead 个提交，继续推送"
else
  git -c user.name=Jarvis -c user.email=jarvis@box commit -q -m "同步任务卡：$(date '+%Y-%m-%d %H:%M')（Asia/Shanghai）" -- "$DEST_DIR"
  echo "已提交 $(git rev-parse HEAD)"
fi
auth_git push origin "HEAD:refs/heads/$BRANCH"
echo "已推送到 origin/$BRANCH：$(git rev-parse HEAD)"
