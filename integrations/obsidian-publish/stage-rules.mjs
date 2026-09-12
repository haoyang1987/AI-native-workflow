#!/usr/bin/env node
// Explicit rule allowlist only. Creates a reviewable staging tree, never touches the vault.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { redact } from '../obsidian-sync/obsidian-sync.mjs';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..');
const output=path.resolve(process.argv[2]??'');
if(!output.startsWith(path.join(ROOT,'output')+path.sep)) throw new Error('OUTPUT_SCOPE');
const folder='70-AI事项/工作流规则';
const sources=[
  ['用户级协作规则','/Users/zhaohaoyang/.codex/AGENTS.md'],
  ['工作台项目规则',path.join(ROOT,'AGENTS.md')],
  ['简洁交付与复盘',path.join(ROOT,'docs/taskboard-delivery.md')],
  ['协作试运行协议',path.join(ROOT,'docs/collaboration-pilot.md')],
  ['任务与记忆契约',path.join(ROOT,'docs/task-contract.md')],
  ['议题记忆契约',path.join(ROOT,'docs/taskboard-issue-memory.md')],
  ['看板工作流',path.join(ROOT,'docs/taskboard-workflow.md')],
  ['串行队列',path.join(ROOT,'docs/taskboard-serial-queue.md')],
  ['模型调度试用',path.join(ROOT,'docs/model-routing-pilot-v1.md')],
  ['项目路由',path.join(ROOT,'docs/project-routing.md')],
  ['个人稳定策略',path.join(ROOT,'personal/POLICY.md')],
  ['GitHub同步',path.join(ROOT,'docs/github-sync.md')],
];
const workspaces=JSON.parse(fs.readFileSync(path.join(ROOT,'integrations/obsidian-publish/workspaces.json'),'utf8'));
for(const [project,roots] of Object.entries(workspaces)) roots.forEach((root,i)=>{
  const source=path.join(root,'AGENTS.md');
  if(root!==ROOT && fs.existsSync(source)) sources.push([`${project}-工作区${i+1}规则`,source]);
});
const destinations=new Map(sources.map(([title,source])=>[source,`${folder}/${title}`]));
function projectLinks(text,source) {
  return text.replace(/\[([^\]\n]+)\]\((<[^>\n]+>|[^)\n]+)\)/g,(all,label,url)=>{
    url=url.replace(/^<|>$/g,'');
    if(/^(https?:|mailto:)/i.test(url)) return all;
    if(url.startsWith('#')) return `${label}（原文内章节）`;
    const resolved=path.resolve(path.dirname(source),url.split('#')[0]);
    return destinations.has(resolved)?`[[${destinations.get(resolved)}|${label}]]`:`${label}（源文件引用：\`${resolved}\`）`;
  });
}
const target=path.join(output,folder);
fs.mkdirSync(target,{recursive:true,mode:0o700});
const stamp=new Date().toISOString(), links=[];
for(const [title,source] of sources) {
  if(fs.lstatSync(source).isSymbolicLink()) throw new Error('SOURCE_SYMLINK');
  const body=projectLinks(redact(fs.readFileSync(source,'utf8')),source);
  const note=`---\ntype: workflow-rule-mirror\nsource_path: ${JSON.stringify(source)}\nsynced_at: ${JSON.stringify(stamp)}\n---\n\n# ${title}\n\n[[${folder}/索引|返回规则索引]]\n\n本页为单向镜像；执行时读取源文件。\n\n> [!note]- 规则正文\n${body.split('\n').map(x=>'> '+x).join('\n')}\n`;
  fs.writeFileSync(path.join(target,title+'.md'),note,{flag:'wx',mode:0o600});
  links.push(`- [[${folder}/${title}|${title}]]`);
}
let readmeCount=0;
if(process.argv[3]) {
  const snap=path.resolve(process.argv[3]);
  if(!snap.startsWith(path.join(ROOT,'output')+path.sep)) throw new Error('SNAPSHOT_SCOPE');
  const snapshot=JSON.parse(fs.readFileSync(snap,'utf8'));
  const readmes=new Map(snapshot.records.map(r=>[r.projectId,r.projectReadme?.readme]));
  for(const [id,readme] of readmes) {
    if(!/^[A-Za-z0-9][A-Za-z0-9._-]{0,99}$/.test(id) || typeof readme?.content!=='string') throw new Error('README_SHAPE');
    const name=`${id}-看板项目说明`,body=redact(readme.content);
    fs.writeFileSync(path.join(target,name+'.md'),`---\ntype: taskboard-project-mirror\nproject_id: ${JSON.stringify(id)}\nsource_version: ${readme.version}\nsynced_at: ${JSON.stringify(snapshot.capturedAt)}\n---\n\n# ${name}\n\n[[${folder}/索引|返回规则索引]]\n\n来源为 Taskboard 项目README；本页不修改绑定或执行权限。\n\n> [!note]- 项目说明\n${body.split('\n').map(x=>'> '+x).join('\n')}\n`,{flag:'wx',mode:0o600});
    links.push(`- [[${folder}/${name}|${name}]]`);readmeCount++;
  }
}
const index=`---\ntype: workflow-rule-index\nsynced_at: ${JSON.stringify(stamp)}\n---\n\n# 规则与记忆入口\n\n[[50-重点专项/AI工作流专项规划和推进|AI专项首页]] · [[70-AI事项/议题记录/索引|全部议题档案]]\n\n先看 [[${folder}/简洁交付与复盘|简洁交付与复盘]]。每条议题的适用约束、决策和上下文在议题页的“议题记忆”展开查看；没有记忆的旧议题保留缺口，不补造执行记录。\n\n## 有效规则镜像\n\n${links.join('\n')}\n\n## 范围\n\n本索引覆盖用户级与已登记项目的AGENTS、共享工作流契约、个人稳定规则，以及有议题的看板项目README；不全量复制厂商Skill、账号配置或原生会话。原规则仍在源位置维护。历史章节保留其日期，不代表当前运行状态；引用的其他文件可让Codex按源路径读取。\n\n完整议题正文、评论、附件索引与可读取的memory在议题页；媒体内容未复制。\n`;
fs.writeFileSync(path.join(target,'索引.md'),index,{flag:'wx',mode:0o600});
console.log(JSON.stringify({rules:sources.length,projectReadmes:readmeCount,index:1}));
