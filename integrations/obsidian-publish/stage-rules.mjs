#!/usr/bin/env node
// Repository-only, deterministic rule staging. Does not publish or read a vault.
import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { redact } from './redact.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const folder = '70-AI事项/工作流规则';
const sources = [
  ['工作台项目规则', 'AGENTS.md'],
  ['日常操作', 'docs/operations.md'],
  ['协作分工', 'docs/collaboration-pilot.md'],
  ['任务与记忆契约', 'docs/task-contract.md'],
  ['三引擎架构', 'docs/architecture/tri-engine-grokbot-gemini-codex.md'],
  ['项目路由', 'docs/project-routing.md'],
  ['GitHub同步', 'docs/github-sync.md'],
];

function checkPath(root, target, mayCreate) {
  const rel = path.relative(root, target);
  if (!rel || rel === '..' || rel.startsWith('..' + path.sep) || path.isAbsolute(rel)) throw Error('PATH_SCOPE');
  let current = root;
  for (const segment of rel.split(path.sep)) {
    current = path.join(current, segment);
    const stat = fs.lstatSync(current, { throwIfNoEntry: false });
    if (!stat && mayCreate) return;
    if (!stat || stat.isSymbolicLink()) throw Error('INVALID_PATH');
  }
}

function projectLinks(text, source, destinations) {
  return text.replace(/\[([^\]\n]+)\]\((<[^>\n]+>|[^)\n]+)\)/g, (all, label, link) => {
    const url = link.replace(/^<|>$/g, '');
    if (/^(https?:|mailto:)/i.test(url)) return all;
    if (url.startsWith('#')) return label + '（原文内章节）';
    const rel = path.posix.normalize(path.posix.join(path.posix.dirname(source), url.split('#')[0]));
    return destinations.has(rel) ? `[[${folder}/${destinations.get(rel)}|${label}]]` : `${label}（源文件引用：\`${rel}\`）`;
  });
}

export function stageRules(output, root = ROOT) {
  const target = path.join(output, folder);
  checkPath(root, target, true);
  checkPath(path.join(root, 'output'), output, true);
  const destinations = new Map(sources.map(([title, rel]) => [rel, title]));
  const notes = sources.map(([title, rel]) => {
    const source = path.join(root, rel);
    checkPath(root, source, false);
    const raw = fs.readFileSync(source);
    const hash = createHash('sha256').update(raw).digest('hex');
    const body = projectLinks(redact(raw.toString('utf8').replace(/\r\n/g, '\n')), rel, destinations);
    return [title, [
      '---', 'type: workflow-rule-mirror', 'source_path: ' + JSON.stringify(rel),
      'source_sha256: ' + hash, '---', '', '# ' + title, '',
      `[[${folder}/索引|返回规则索引]]`, '', '本页为单向镜像，执行时读取源文件。', '',
      '> [!note]- 规则正文', ...body.split('\n').map(line => '> ' + line), '',
    ].join('\n')];
  });
  const links = notes.map(([title]) => `- [[${folder}/${title}|${title}]]`);
  const index = ['---', 'type: workflow-rule-index', '---', '', '# 共享规则索引', '',
    '这里只投影仓库内的共享规则。状态、审批和交付证据保留在对应项目主本。', '',
    ...links, ''].join('\n');
  fs.mkdirSync(path.dirname(target), { recursive: true, mode: 0o700 });
  fs.mkdirSync(target, { mode: 0o700 });
  for (const [title, note] of [...notes, ['索引', index]]) {
    fs.writeFileSync(path.join(target, title + '.md'), note, { flag: 'wx', mode: 0o600 });
  }
  return { rules: notes.length, index: 1 };
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  try {
    if (process.argv.length !== 3) throw Error('ONE_OUTPUT_REQUIRED');
    console.log(JSON.stringify(stageRules(path.resolve(process.argv[2]))));
  } catch {
    console.error('RULE_STAGING_STOPPED: check repository sources and unused local output directory');
    process.exitCode = 1;
  }
}
