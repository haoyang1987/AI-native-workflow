#!/usr/bin/env node
// Check relative Markdown links and heading anchors. External URLs are skipped.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const SKIP_DIRS = new Set(['.git', 'node_modules', 'dist', 'output', 'outputs', 'work']);
const LINK_RE = /!?\[[^\]]*]\(([^)]+)\)/g;
const HEADING_RE = /^(#{1,6})\s+(.*)$/gm;

function walkMarkdown(dir, files = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name.startsWith('.') && entry.name !== '.agents') continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      if (!SKIP_DIRS.has(entry.name)) walkMarkdown(full, files);
    } else if (entry.isFile() && entry.name.endsWith('.md')) {
      files.push(full);
    }
  }
  return files;
}

function stripCode(text) {
  return text.replace(/```[\s\S]*?```/g, '');
}

function slug(text) {
  return text
    .replace(/<[^>]+>/g, '')
    .replace(/\[([^\]]+)]\([^)]+\)/g, '$1')
    .trim()
    .toLowerCase()
    .replace(/[^\p{L}\p{N}\-_ ]+/gu, '')
    .replace(/\s+/g, '-')
    .replace(/-+/g, '-')
    .replace(/^-|-$/g, '');
}

function headingIds(file) {
  const text = stripCode(fs.readFileSync(file, 'utf8'));
  const counts = new Map();
  const ids = new Set();
  for (const match of text.matchAll(HEADING_RE)) {
    const base = slug(match[2]);
    const n = counts.get(base) ?? 0;
    counts.set(base, n + 1);
    ids.add(n === 0 ? base : `${base}-${n}`);
  }
  return ids;
}

function parseTarget(raw) {
  let target = raw.trim();
  if (target.startsWith('<') && target.includes('>')) target = target.slice(1, target.indexOf('>'));
  const titled = target.match(/^(\S+)\s+"/);
  if (titled) target = titled[1];
  return decodeURIComponent(target);
}

const broken = [];
let checked = 0;
for (const file of walkMarkdown(ROOT)) {
  const text = stripCode(fs.readFileSync(file, 'utf8'));
  for (const match of text.matchAll(LINK_RE)) {
    const target = parseTarget(match[1]);
    if (!target || /^(https?:|mailto:)/i.test(target)) continue;
    const [filePart, anchor] = target.split('#');
    const dest = filePart ? path.resolve(path.dirname(file), filePart) : file;
    checked += 1;
    const rel = path.relative(ROOT, file);
    if (filePart && !fs.existsSync(dest)) {
      broken.push(`${rel} -> ${target}`);
      continue;
    }
    if (anchor && dest.endsWith('.md') && fs.existsSync(dest)) {
      const ids = headingIds(dest);
      if (!ids.has(anchor) && !ids.has(slug(anchor))) broken.push(`${rel} -> ${target}`);
    }
  }
}

if (broken.length) {
  console.error(`链接检查失败：${broken.length} 处，已核对 ${checked} 条相对链接`);
  for (const item of broken) console.error(item);
  process.exit(1);
}
console.log(JSON.stringify({ ok: true, checked, broken: 0 }));
