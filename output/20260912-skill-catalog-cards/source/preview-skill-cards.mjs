// Isolated preview: a fresh database, metadata-only fixtures, no real accounts.
import { fixture } from './display-fixture.mjs';
const f = await fixture();
const samples = [
  ['adclaw-aggclaw', '分析全球广告创意，寻找市场机会、竞品投放案例与可借鉴的创意策略。'],
  ['adclaw-sensortower-intelligence', '查询应用下载、收入估算、排名与外部市场情报。'],
  ['deep-research', '围绕明确问题开展多来源研究，核对证据冲突并形成可追溯结论。'],
  ['adclaw-query-remote-data', '查询移动端发行与投放数仓数据，包括 ROI、CPI、消耗、安装、收入和留存。'],
  ['adclaw-metric-fluctuation-analysis', '对比两期指标，按维度拆解变化贡献并解释核心影响因素。'],
  ['ignis-cli', '制作、继续和检查创意任务，管理素材资产、会话与异步生成结果。'],
  ['adclaw-material-understanding', '检索素材与相似视频，理解镜头、玩法、美术、文案、音频和 CTA。'],
  ['imagegen', '按描述生成图片，或对已有图片进行编辑。'],
  ['obsidian-cli', '阅读、搜索和管理个人知识库中的笔记、任务与属性。'],
  ['canva:canva-branded-presentation', '根据品牌规范和内容大纲制作演示文稿。'],
  ['ponytail-review', '检查指定代码是否存在多余抽象、可移除依赖或可由原生能力替代的复杂逻辑。'],
  ['code-review', '审查代码改动的正确性、需求覆盖与项目规则。'],
  ['manage-taskboard', '管理任务议题、状态与评论，让每项工作拥有清晰的执行和交付记录。'],
  ['personal-material-learning-loop', '串联市场洞察、素材制作、投放测试与反馈沉淀，维护个人素材学习闭环。'],
  ['eli5', '根据读者的理解程度，把复杂概念解释清楚。'],
];
const skills = samples.map(([name, description]) => ({ name, description, path: `${f.workspace}/skills/${name}/SKILL.md`, scope: 'repo', enabled: true }));
const oldClient = f.app.serialDispatch.clientForHost;
f.app.serialDispatch.clientForHost = host => {
  const client = oldClient(host);
  return { ...client, request: (method, p) => method === 'skills/list'
    ? Promise.resolve({ data: p.cwds.map(cwd => ({ cwd, skills })) }) : client.request(method, p) };
};
const b = f.binding('p2', f.other);
f.app.database.saveProjectReadme('p2', '# Skill 分组卡片预览\n\n这是独立演示数据，不连接真实账号，不会执行任务。\n\n' + Object.entries({default_thread_id:b.threadId,default_codex_project_id:b.codexProjectId,default_codex_project_kind:b.codexProjectKind,default_codex_host_id:b.codexHostId,default_binding_workspace_path:b.workspacePath}).map(([k,v]) => `${k}: ${v}`).join('\n'), f.app.database.getProjectReadme('p2').version);
console.log(JSON.stringify({ url: f.base, pid: process.pid, synthetic: true, skills: skills.length }));
for (const signal of ['SIGINT', 'SIGTERM']) process.once(signal, async () => { await f.close(); process.exit(0); });
