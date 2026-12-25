#!/usr/bin/env node
// Publish reviewed Markdown projections with apply_patch; never write source tasks.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

export function defaultVault(env = process.env) {
  if (env.OBSIDIAN_VAULT) return path.resolve(env.OBSIDIAN_VAULT);
  const home = env.HOME || os.homedir();
  return path.join(home, 'Library/Mobile Documents/iCloud~md~obsidian/Documents/Haoyang的知识库/个人工作台');
}
export const VAULT = defaultVault();
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../..');
const STATE = path.join(ROOT, 'output/obsidian-publish-state/manifest.json');
const ALLOWED = ['70-AI事项/工作流规则/', '50-重点专项/AI专项复盘/', '50-重点专项/AI专项历史/'];
const HISTORICAL = '70-AI事项/议题记录/';
const HOME = '50-重点专项/AI工作流专项规划和推进.md';
export const hash = text => createHash('sha256').update(text).digest('hex');
function stop(code) { throw new Error(code); }
export function allowed(name, previousManifest = false) {
  return !name.includes('\\') && !name.includes('\n') && !name.split('/').some(p => !p || p === '..' || p === '.')
    && name.endsWith('.md') && (name === HOME || ALLOWED.some(prefix => name.startsWith(prefix))
      || (previousManifest && name.startsWith(HISTORICAL)));
}
function noLinks(target) {
  let p = path.parse(target).root;
  for (const part of target.slice(p.length).split(path.sep).filter(Boolean)) {
    p = path.join(p, part);
    if (!fs.existsSync(p)) { try { if (fs.lstatSync(p).isSymbolicLink()) stop('SYMLINK'); } catch(e) { if(e.code!=='ENOENT') throw e; } continue; }
    if (fs.lstatSync(p).isSymbolicLink()) stop('SYMLINK');
  }
}
function readOrNull(target) {
  noLinks(target);
  try { return fs.readFileSync(target, 'utf8'); } catch (e) { if (e.code === 'ENOENT') return null; throw e; }
}
export function makePatch(target, before, after) {
  if (before === after) return '';
  const lines = s => s.replace(/\n$/, '').split('\n');
  if (before === null) return `*** Add File: ${target}\n${lines(after).map(x=>'+'+x).join('\n')}\n`;
  return `*** Update File: ${target}\n@@\n${lines(before).map(x=>'-'+x).join('\n')}\n${lines(after).map(x=>'+'+x).join('\n')}\n`;
}
function walk(root, rel='') {
  noLinks(path.join(root, rel));
  return fs.readdirSync(path.join(root, rel), {withFileTypes:true}).flatMap(e => {
    const next = rel ? `${rel}/${e.name}` : e.name;
    if(e.isSymbolicLink()) stop('SOURCE_SYMLINK');
    if(e.isDirectory()) return walk(root,next);
    if(!e.isFile() || !allowed(next)) stop('SOURCE_SCOPE');
    return [next];
  });
}
export function prepare({source, vault=VAULT, manifest={}, reviewed={}}) {
  for(const map of [manifest,reviewed]) for(const [name,digest] of Object.entries(map)) {
    if(!allowed(name, map === manifest) || !/^[a-f0-9]{64}$/.test(digest)) stop('INVALID_MANIFEST');
  }
  const files=walk(source), entries={...manifest}, checks=[], patches=[];
  for (const name of files.sort()) {
    const after=fs.readFileSync(path.join(source,name),'utf8');
    if(!after.endsWith('\n') || after.includes('\0')) stop('INVALID_MARKDOWN');
    const target=path.join(vault,name), before=readOrNull(target), beforeHash=before===null?null:hash(before);
    if(before!==null && before!==after && manifest[name]!==beforeHash && reviewed[name]!==beforeHash) stop('UNREVIEWED_TARGET_CHANGE');
    if(before===null && manifest[name]) stop('TARGET_REMOVED_BY_USER');
    const patch=makePatch(target,before,after);
    if(patch) { patches.push(patch); checks.push({target,beforeHash}); }
    entries[name]=hash(after);
  }
  return {files:files.length, changed:patches.length, entries, checks, patch:'*** Begin Patch\n'+patches.join('')+'*** End Patch\n'};
}
function main() {
  try {
    const args=process.argv.slice(2), opts={};
    for(let i=0;i<args.length;i++) {
      if(args[i]==='--apply') opts.apply=true;
      else if(['--source','--reviewed'].includes(args[i]) && args[i+1]) opts[args[i].slice(2)]=args[++i];
      else stop('ARGS');
    }
    if(!opts.source) stop('ARGS');
    const source=path.resolve(opts.source);
    if(!source.startsWith(path.join(ROOT,'output')+path.sep)) stop('SOURCE_SCOPE');
    const stateText=readOrNull(STATE), manifest=stateText ? JSON.parse(stateText) : {};
    const reviewed=opts.reviewed?JSON.parse(fs.readFileSync(opts.reviewed,'utf8')):{};
    const result=prepare({source,manifest,reviewed});
    if(opts.apply) {
      for(const check of result.checks) {
        const now=readOrNull(check.target);
        if((now===null?null:hash(now))!==check.beforeHash) stop('TARGET_CHANGED');
      }
      if(result.changed) {
        const applied=spawnSync('apply_patch',[],{input:result.patch,encoding:'utf8',maxBuffer:12_000_000});
        if(applied.status!==0) stop('PATCH_FAILED');
      }
      for(const [name,digest] of Object.entries(result.entries)) {
        // Older entries not in this batch may have been edited by the user; check only this source batch.
        if(allowed(name) && fs.existsSync(path.join(source,name)) && hash(fs.readFileSync(path.join(VAULT,name),'utf8'))!==digest) stop('VERIFY_FAILED');
      }
      noLinks(path.dirname(STATE));fs.mkdirSync(path.dirname(STATE),{recursive:true,mode:0o700});
      const next=JSON.stringify(result.entries,null,2)+'\n';
      const p='*** Begin Patch\n'+makePatch(STATE,stateText,next)+'*** End Patch\n';
      if(stateText!==next && spawnSync('apply_patch',[],{input:p,encoding:'utf8'}).status!==0) stop('MANIFEST_FAILED');
    }
    console.log(JSON.stringify({mode:opts.apply?'applied':'preview',files:result.files,changed:result.changed}));
  } catch { console.error('OBSIDIAN_PUBLISH_STOPPED: inspect source scope or locally changed target; details suppressed');process.exitCode=1; }
}
if(process.argv[1] && path.resolve(process.argv[1])===fileURLToPath(import.meta.url)) main();
