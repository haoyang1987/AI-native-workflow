#!/usr/bin/env node
// Local inspection by default. Only explicit pull/push may contact a remote.
import { spawnSync } from 'node:child_process';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const REPOSITORY = 'haoyang1987/AI-native-workflow';
const REMOTES = [
  `https://github.com/${REPOSITORY}.git`,
  `https://github.com/${REPOSITORY}`,
  `git@github.com:${REPOSITORY}.git`,
  `ssh://git@github.com/${REPOSITORY}.git`,
];

function exec(cwd, binary, args, allowFailure = false, localOnly = false) {
  const r = spawnSync(binary, args, {
    cwd, encoding: 'utf8', timeout: 60_000, maxBuffer: 8 * 1024 * 1024,
    env: { ...process.env, GIT_TERMINAL_PROMPT: '0',
      ...(localOnly && { GIT_OPTIONAL_LOCKS: '0', GIT_NO_LAZY_FETCH: '1', GIT_ALLOW_PROTOCOL: '' }) },
  });
  // Do not echo command stderr: transport errors can contain credential-bearing URLs.
  if (r.error || (r.status !== 0 && !allowFailure)) {
    throw new Error(`${binary} 操作失败；请检查网络、独立登录或仓库权限。未自动重试。`);
  }
  return { code: r.status, out: r.stdout || '' };
}

function privateRepository(cwd) {
  const r = exec(cwd, 'gh', ['repo', 'view', REPOSITORY, '--json', 'nameWithOwner,isPrivate']);
  const repo = JSON.parse(r.out);
  if (repo.nameWithOwner.toLowerCase() !== REPOSITORY.toLowerCase() || !repo.isPrivate) {
    throw new Error('目标仓库必须是已核对的个人私有仓库；没有修改可见性。');
  }
}

export function excludedPath(path) {
  return /(^|\/)(\.codex|\.adclaw|\.ignis|\.datalens|secrets|node_modules|sessions)(\/|$)/i.test(path)
    || /(^|\/)\.env(?:\.|$)/i.test(path) && !path.endsWith('/.env.example') && path !== '.env.example'
    || /(^|\/)(auth\.json|credentials(?:\.[^/]+)?|id_rsa|id_ed25519|config\.toml)$/i.test(path)
    || /\.(pem|key|p12|pfx|sqlite3?|db|log)(-(wal|shm|journal))?$/i.test(path)
    || /(^|\/)issue-memory\/.*\/state\.json$/i.test(path);
}

export function runSync({ cwd = process.cwd(), command = 'status', reviewedHead,
  allowedRemotes = REMOTES, checkPrivate = privateRepository } = {}) {
  if (!['status', 'pull', 'push'].includes(command)) throw new Error('只支持 status、pull、push。');
  const localOnly = command === 'status';
  const inspect = (args, allowFailure = false) => exec(cwd, 'git',
    localOnly ? ['-c', 'core.fsmonitor=false', ...args] : args, allowFailure, localOnly);
  const git = (...args) => inspect(args).out.trim();
  const root = git('rev-parse', '--show-toplevel');
  cwd = root;
  const urls = [git('remote', 'get-url', '--all', 'origin'), git('remote', 'get-url', '--push', '--all', 'origin')];
  if (urls.some(url => !allowedRemotes.includes(url))) {
    throw new Error('origin 的读取/推送地址不匹配目标仓库，或配置了多个地址；没有同步。');
  }
  const branch = git('branch', '--show-current');
  if (!branch) throw new Error('当前是 detached HEAD；先确认项目分支，脚本不会自动切换。');
  git('check-ref-format', `refs/heads/${branch}`);
  const ref = `refs/heads/${branch}`;
  const tracking = `refs/remotes/origin/${branch}`;
  const head = git('rev-parse', 'HEAD');
  const dirty = () => inspect(['status', '--porcelain=v1', '-z', '--untracked-files=normal']).out.length > 0;
  if (command === 'pull' && dirty()) {
    throw new Error('本地有未提交或未跟踪内容，停止拉取；未 stash、覆盖、切分支或合并。');
  }
  if (command === 'push' && reviewedHead !== head) {
    throw new Error('推送必须提供已审阅的完整提交号 --reviewed-head，且与当前 HEAD 一致。');
  }
  if (localOnly) {
    const cached = inspect(['show-ref', '--verify', '--quiet', tracking], true);
    if (cached.code === 1) return {
      repository: REPOSITORY, branch, head, remoteHead: null, remoteFresh: false,
      ahead: null, behind: null, changedPaths: null, hasUncommittedContent: dirty(),
      action: 'checked', note: '缺少本地跟踪引用，远端状态未知。未联网或修改引用。',
    };
    if (cached.code !== 0) throw new Error('无法读取本地跟踪引用。');
  } else {
    checkPrivate(cwd);
    const remote = exec(cwd, 'git', ['ls-remote', '--exit-code', '--heads', 'origin', ref], true);
    if (remote.code === 2) throw new Error('远端尚无同名分支。先确认分支用途并单独建立，脚本不自动创建。');
    if (remote.code !== 0) throw new Error('无法核验远端分支，未同步。');
    git('fetch', '--no-tags', 'origin', `+${ref}:${tracking}`);
  }
  const remoteHead = git('rev-parse', tracking);
  const [ahead, behind] = git('rev-list', '--left-right', '--count', `${head}...${remoteHead}`).split(/\s+/).map(Number);
  const changedPaths = ahead ? inspect(['diff', '--name-only', '-z', `${remoteHead}...${head}`]).out.split('\0').filter(Boolean) : [];
  const result = {
    repository: REPOSITORY, branch, head, remoteHead, ahead, behind,
    hasUncommittedContent: dirty(), changedPaths,
    note: '仅统计/传输 Git 提交；未提交文件不会上传。路径列表不能替代内容审阅。',
  };
  if (localOnly) return { ...result, action: 'checked', remoteFresh: false,
    note: '仅与本地跟踪快照比较，未联网核验远端。路径列表不能替代内容审阅。' };
  if (ahead && behind) throw new Error('两边已有不同提交，停止同步；请核对差异，不自动合并或强推。');
  if (git('rev-parse', 'HEAD') !== head || git('branch', '--show-current') !== branch) {
    throw new Error('检查期间本地分支或提交变化，停止同步；重新检查。');
  }
  if (command === 'pull') {
    if (ahead) throw new Error('本地有尚未推送的提交；请先审阅并交接，不自动重排提交。');
    if (dirty()) throw new Error('检查期间出现本地修改；停止拉取。');
    if (behind) git('-c', 'merge.autostash=false', 'merge', '--ff-only', remoteHead);
    return { ...result, head: git('rev-parse', 'HEAD'), ahead: 0, behind: 0, action: behind ? 'pulled' : 'up_to_date' };
  }
  if (behind) throw new Error('远端已有新提交；先在安全交接点拉取，不覆盖远端。');
  if (!ahead) return { ...result, action: 'up_to_date' };
  // Inspect names in every outgoing commit, including files removed again before HEAD.
  const commits = git('rev-list', `${tracking}..HEAD`).split('\n');
  for (const commit of commits) {
    const paths = exec(cwd, 'git', ['diff-tree', '--root', '-m', '--no-commit-id', '--name-only', '-r', '-z', commit]).out.split('\0').filter(Boolean);
    if (paths.some(excludedPath)) {
      throw new Error('待推送历史涉及凭据/本机状态排除路径；请单独审阅并准备干净提交，未读取这些文件内容或推送。');
    }
  }
  // Push the reviewed immutable commit, not a possibly moving HEAD. No force flags.
  git('push', '--no-follow-tags', 'origin', `${head}:${ref}`);
  const confirmed = git('ls-remote', '--heads', 'origin', ref).split(/\s+/)[0];
  if (confirmed !== head) throw new Error('推送后远端确认不一致；结果待核对，不自动重试。');
  return { ...result, remoteHead: confirmed, ahead: 0, behind: 0, action: 'pushed', pushedCommits: commits.length };
}

if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  try {
    const args = process.argv.slice(2);
    const command = args.shift() || 'status';
    let cwd = process.cwd(), reviewedHead;
    while (args.length) {
      const key = args.shift(), value = args.shift();
      if (!value) throw new Error('参数缺少值。');
      if (key === '--cwd') cwd = resolve(value);
      else if (key === '--reviewed-head') reviewedHead = value;
      else throw new Error('未知参数；只接受 --cwd 和 --reviewed-head。');
    }
    console.log(JSON.stringify(runSync({ cwd, command, reviewedHead }), null, 2));
  } catch (error) {
    console.error(error.message);
    process.exitCode = 1;
  }
}
