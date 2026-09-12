#!/usr/bin/env node
/**
 * Offline, one-way Taskboard -> Obsidian projection.
 * It intentionally has no vault, network, watcher, or write-back support.
 */
import { execFileSync } from "node:child_process";
import { mkdirSync, readFileSync, writeFileSync, lstatSync, realpathSync } from "node:fs";
import { resolve, relative, sep, join, isAbsolute } from "node:path";
import { fileURLToPath } from "node:url";

export const DEFAULT_TASKCTL = "/Applications/Codex Taskboard.app/Contents/Resources/bin/taskctl";
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
const COMPONENT = /^[A-Za-z0-9][A-Za-z0-9._-]{0,99}$/;
const SAFE_ERROR = new Set(["OBS_SYNC_ARGS", "OBS_SYNC_PATH", "OBS_SYNC_SYMLINK", "OBS_SYNC_EXISTS", "OBS_SYNC_TASKCTL", "OBS_SYNC_PARTIAL", "OBS_SYNC_SNAPSHOT"]);

function fail(code) { const error = new Error(code); error.code = code; throw error; }
function safeCode(error) { return SAFE_ERROR.has(error?.code) ? error.code : "OBS_SYNC_SNAPSHOT"; }
function object(result) { return result?.data ?? result?.result ?? result; }
function items(result) {
  const value = object(result);
  if (Array.isArray(value)) return value;
  for (const key of ["items", "tasks", "issues", "projects", "comments", "attachments", "data"]) if (Array.isArray(value?.[key])) return value[key];
  return [];
}
function idOf(value) { return value?.id ?? value?.issueId ?? value?.identifier; }
function projectIdOf(value) { return value?.id ?? value?.projectId; }

export function redact(value, key = "") {
  if (Array.isArray(value)) return value.map((item) => redact(item));
  if (value && typeof value === "object") return Object.fromEntries(Object.entries(value).map(([k, v]) => [k, redact(v, k)]));
  if (typeof value !== "string") return value;
  if (/(private.?key|authorization|bearer|token|api.?key|secret|password)/i.test(key)) return "[REDACTED]";
  let text = value
    .replace(/-----BEGIN(?: [A-Z0-9]+)? PRIVATE KEY-----[\s\S]*?-----END(?: [A-Z0-9]+)? PRIVATE KEY-----/gi, "[REDACTED_PRIVATE_KEY]")
    .replace(/\b(Bearer|Token)\s+[A-Za-z0-9._~+/=-]+/gi, "$1 [REDACTED]")
    .replace(/["']?\b(api[_-]?key|access[_-]?token|refresh[_-]?token|token|secret|password)["']?\s*[:=]\s*["']?[^\s,;"']+["']?/gi, "$1=[REDACTED]");
  text = text.replace(/https?:\/\/[^\s)\]}]+/gi, (url) => {
    try {
      const parsed = new URL(url);
      if (parsed.username || parsed.password) return "[REDACTED_AUTH_URL]";
      if (/^(localhost|127\.0\.0\.1|\[::1\])$/i.test(parsed.hostname)) return "[REDACTED_LOOPBACK_URL]";
      if (/(^|\/)config(?:\/|$)/i.test(parsed.pathname)) return "[REDACTED_CONFIG_URL]";
      const sensitive = [...parsed.searchParams.keys()].some((name) => /token|key|secret|signature|auth|code|config|password/i.test(name));
      if (!sensitive) return url;
      for (const name of [...parsed.searchParams.keys()]) if (/token|key|secret|signature|auth|code|config|password/i.test(name)) parsed.searchParams.set(name, "REDACTED");
      return parsed.toString();
    } catch { return "[REDACTED_URL]"; }
  });
  return text;
}

function checkedRoot(path) {
  const root = resolve(path);
  if (lstatSync(root).isSymbolicLink()) fail("OBS_SYNC_SYMLINK");
  return root;
}
function within(root, target) { const rel = relative(root, target); return rel === "" || (!rel.startsWith(`..${sep}`) && rel !== ".."); }
function assertSafeTarget(root, target, allowMissingLeaf = true) {
  const absolute = resolve(target);
  if (!within(root, absolute)) fail("OBS_SYNC_PATH");
  let cursor = root;
  for (const part of relative(root, absolute).split(sep).filter(Boolean)) {
    cursor = join(cursor, part);
    try { if (lstatSync(cursor).isSymbolicLink()) fail("OBS_SYNC_SYMLINK"); }
    catch (error) { if (error?.code === "ENOENT" && allowMissingLeaf) break; throw error; }
  }
  return absolute;
}
function ensureDir(root, output) {
  const dir = assertSafeTarget(root, output);
  mkdirSync(dir, { recursive: true, mode: 0o700 });
  assertSafeTarget(root, dir, false);
  return dir;
}
function parseArgs(argv) {
  const [command, ...rest] = argv;
  const options = {};
  for (let index = 0; index < rest.length; index += 2) {
    if (!rest[index]?.startsWith("--") || !rest[index + 1]) fail("OBS_SYNC_ARGS");
    options[rest[index].slice(2)] = rest[index + 1];
  }
  if (!["capture", "render"].includes(command) || !options.output || (command === "render" && !options.snapshot)) fail("OBS_SYNC_ARGS");
  if (Object.keys(options).some((key) => !["output", "snapshot", "taskctl", "vault-prefix", "memory-map"].includes(key))) fail("OBS_SYNC_ARGS");
  if ([options.output, options.snapshot].filter(Boolean).some((path) => isAbsolute(path) || path.split(/[\\/]/).includes(".."))) fail("OBS_SYNC_PATH");
  return { command, options };
}
function runJson(taskctl, args) {
  let stdout;
  try { stdout = execFileSync(taskctl, [...args, "--json"], { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"], timeout: 10_000, maxBuffer: 5_000_000 }); }
  catch { fail("OBS_SYNC_TASKCTL"); }
  try { return JSON.parse(stdout); } catch { fail("OBS_SYNC_TASKCTL"); }
}
function compactIssue(issue, comments, issueAttachments, commentAttachments, memory) {
  return { issue: redact(issue), comments: redact(comments), attachments: redact({ issue: issueAttachments, comments: commentAttachments }), memory: redact(memory) };
}
function safeProjectId(project) { const id = projectIdOf(project); return typeof id === "string" && COMPONENT.test(id) ? id : null; }
function bindingWorkspace(issue) {
  const binding = issue?.threadBinding ?? issue?.binding;
  if (!binding || !["threadId", "codexProjectId", "codexProjectKind", "codexHostId", "workspacePath"].every((key) => typeof binding[key] === "string" && binding[key])) return null;
  return binding.workspacePath;
}
function parseMemoryMap(raw, fallbackRoot) {
  if (!raw) return new Map([["*", [checkedRoot(fallbackRoot)]]]);
  let value;
  try { value = JSON.parse(raw); } catch { fail("OBS_SYNC_ARGS"); }
  if (!value || Array.isArray(value) || typeof value !== "object") fail("OBS_SYNC_ARGS");
  return new Map(Object.entries(value).map(([projectId, roots]) => {
    if (!COMPONENT.test(projectId) || !Array.isArray(roots) || roots.some((path) => typeof path !== "string")) fail("OBS_SYNC_ARGS");
    return [projectId, roots.map((path) => checkedRoot(path))];
  }));
}
function readMemory(memoryMap, projectId, issue) {
  const issueId = idOf(issue);
  if ((issue?.projectId ?? issue?.project?.id) !== projectId) return { status: "missing", gap: "PROJECT_MISMATCH" };
  const workspace = bindingWorkspace(issue);
  if (!workspace) return { status: "missing", gap: "NO_COMPLETE_BINDING" };
  let workspaceReal;
  try { workspaceReal = realpathSync(workspace); } catch { return { status: "missing", gap: "WORKSPACE_UNREADABLE" }; }
  const allowed = memoryMap.get(projectId) ?? memoryMap.get("*") ?? [];
  let root;
  try { root = allowed.find((candidate) => realpathSync(candidate) === workspaceReal); } catch { return { status: "missing", gap: "WORKSPACE_UNREADABLE" }; }
  if (!root) return { status: "missing", gap: "WORKSPACE_NOT_ALLOWED" };
  if (!UUID.test(issueId)) return { status: "missing", gap: "INVALID_ISSUE_ID" };
  const file = assertSafeTarget(root, join(root, "runs", "issue-memory", projectId, issueId, "memory.md"));
  try { return { status: "present", content: readFileSync(file, "utf8") }; }
  catch (error) { return error?.code === "ENOENT" ? { status: "missing", gap: "MEMORY_NOT_FOUND" } : { status: "missing", gap: "MEMORY_UNREADABLE" }; }
}

export function capture({ output, taskctl = DEFAULT_TASKCTL, workspaceRoot = process.cwd(), memoryMap: memoryMapRaw }) {
  const root = checkedRoot(workspaceRoot);
  const memoryMap = parseMemoryMap(memoryMapRaw, root);
  const outputDir = ensureDir(root, output);
  const target = assertSafeTarget(root, join(outputDir, "snapshot.json"));
  try { lstatSync(target); fail("OBS_SYNC_EXISTS"); } catch (error) { if (error?.code !== "ENOENT") throw error; }
  const errors = [];
  const capturedAt = new Date().toISOString();
  const partial = (code, context) => { errors.push({ code, context }); };
  let projects = [];
  try { projects = items(runJson(taskctl, ["project", "list"])); } catch (error) { partial(safeCode(error), "project-list"); }
  const records = [];
  for (const project of projects) {
    const projectId = safeProjectId(project);
    if (!projectId) { partial("OBS_SYNC_SNAPSHOT", "invalid-project-id"); continue; }
    let readme = null, listed = [];
    try { readme = runJson(taskctl, ["project", "readme", "get", projectId]); } catch (error) { partial(safeCode(error), `project-readme:${projectId}`); }
    try { listed = items(runJson(taskctl, ["issue", "list", "--project", projectId, "--archived", "all"])); } catch (error) { partial(safeCode(error), `issue-list:${projectId}`); }
    for (const listedIssue of listed) {
      const issueId = idOf(listedIssue);
      if (typeof issueId !== "string" || !UUID.test(issueId)) { partial("OBS_SYNC_SNAPSHOT", `invalid-issue-id:${projectId}`); continue; }
      let issue = listedIssue, comments = [], issueAttachments = [], commentAttachments = {};
      try { const detail = runJson(taskctl, ["issue", "get", issueId]); issue = detail?.task ?? object(detail); } catch (error) { partial(safeCode(error), `issue-get:${issueId}`); }
      try { comments = items(runJson(taskctl, ["comment", "list", issueId])); } catch (error) { partial(safeCode(error), `comment-list:${issueId}`); }
      try { issueAttachments = items(runJson(taskctl, ["attachment", "list", "--task", issueId])); } catch (error) { partial(safeCode(error), `attachment-list:${issueId}`); }
      for (const comment of comments) {
        const commentId = idOf(comment);
        if (typeof commentId !== "string" || !UUID.test(commentId)) { partial("OBS_SYNC_SNAPSHOT", `invalid-comment-id:${issueId}`); continue; }
        try { commentAttachments[commentId] = items(runJson(taskctl, ["attachment", "list", "--comment", commentId])); }
        catch (error) { partial(safeCode(error), `attachment-list:${commentId}`); }
      }
      records.push({ projectId, capturedAt, project: redact(project), projectReadme: redact(readme), ...compactIssue(issue, comments, issueAttachments, commentAttachments, readMemory(memoryMap, projectId, issue)) });
    }
  }
  const snapshot = { schemaVersion: 1, kind: "taskboard-obsidian-offline-snapshot", capturedAt, source: { taskctl: "configured", mode: "read-only", status: errors.length ? "partial" : "complete" }, projects: redact(projects), records, errors };
  writeFileSync(target, `${JSON.stringify(snapshot, null, 2)}\n`, { encoding: "utf8", flag: "wx", mode: 0o600 });
  return { status: snapshot.source.status, snapshot: target, projects: projects.length, issues: records.length, errors: errors.length };
}

function markdown(text) { return String(text ?? "").replace(/\r\n/g, "\n"); }
function titleOf(issue) { return markdown(`${issue?.identifier ? issue.identifier + ' · ' : ''}${issue?.title ?? issue?.id ?? 'Untitled'}`).replace(/[\[\]\r\n|]/g, " "); }
function statusOf(issue) { return markdown(issue?.status ?? "unknown"); }
function reportStatus(issue) { return `${statusOf(issue)}${(issue?.archivedAt || issue?.archived) ? "（已归档）" : ""}`; }
function foldedCallout(title, content) { return `> [!note]- ${title}\n${markdown(content).split("\n").map((line) => `> ${line}`).join("\n")}`; }
function candidate(comments) {
  const candidates = comments.filter((comment) => {
    const body = String(comment?.body ?? "");
    const authorType = String(comment?.authorType ?? comment?.author?.type ?? "");
    const author = String(comment?.author?.name ?? comment?.authorName ?? comment?.author ?? "");
    const agent = authorType ? /agent|codex/i.test(authorType) : /codex|agent/i.test(author);
    return agent && comment.authorId !== 'project-serial-dispatch' && body.trim() && !/TASKBOARD_MEMORY_CHECKPOINT_V1|派发回执|串行派发已确认|dispatch receipt|自动认领/i.test(body);
  });
  const latest = candidates.sort((a, b) => String(b.updatedAt ?? b.createdAt ?? "").localeCompare(String(a.updatedAt ?? a.createdAt ?? "")))[0];
  return latest ? markdown(latest.body) : null;
}
function attachmentLines(attachments) { return attachments.length ? foldedCallout(`附件索引（${attachments.length}；文件未复制）`, '```json\n' + JSON.stringify(attachments,null,2) + '\n```') : '- 无'; }
function issuePage(record) {
  const { issue, comments, attachments, memory, projectId } = record;
  const issueId = idOf(issue);
  const conclusion = candidate(comments);
  const allAttachments = [...(attachments?.issue ?? []), ...Object.values(attachments?.comments ?? {}).flat()];
  return `---\ntitle: ${JSON.stringify(titleOf(issue))}\nproject_id: ${JSON.stringify(projectId)}\nissue_id: ${JSON.stringify(issueId)}\nstatus: ${JSON.stringify(reportStatus(issue))}\nsource_of_truth: Taskboard\nprojection: read-only\ncaptured_at: ${JSON.stringify(record.capturedAt)}\n---\n\n# ${titleOf(issue)}\n\n> [!warning] 只读投影\n> Taskboard 是议题状态与绑定的权威来源；本页不用于执行、回写或替代正式项目事实。\n\n- 项目：${projectId}\n- 议题：${issueId}\n- 状态：${reportStatus(issue)}\n\n## 短摘要\n\n${markdown(issue?.description ?? "无议题正文。").slice(0, 800)}\n\n## 最新 Agent 结果候选\n\n${conclusion ? `${conclusion.slice(0, 300)}\n\n*候选内容，待人工审核；未重新进行业务分析。*` : "无可用候选。"}\n\n## 附件元数据\n\n${attachmentLines(allAttachments)}\n\n## 议题记忆\n\n${memory?.status === "present" ? foldedCallout("memory.md（投影副本）", memory.content) : `缺口：${memory?.gap ?? "UNKNOWN"}`}\n\n## 规则来源\n\n[[70-AI事项/工作流规则/索引|规则来源]]\n\n${foldedCallout("完整议题正文", issue?.description ?? "")}\n\n${foldedCallout(`全部评论（${comments.length}）`, comments.map((comment) => `### ${markdown(comment.author?.name ?? comment.authorName ?? "unknown")} · ${markdown(comment.updatedAt ?? comment.createdAt ?? "unknown")}\n\n${markdown(comment.body ?? "")}`).join("\n\n") || "无评论。")}\n`;
}
function vaultPrefix(prefix) {
  if (!prefix) return "";
  const parts = prefix.split("/");
  if (parts.some((part) => !part || part === "." || part === ".." || part.includes("\\") || part.includes("\0"))) fail("OBS_SYNC_ARGS");
  return `${parts.join("/")}/`;
}
export function render({ snapshot: snapshotPath, output, workspaceRoot = process.cwd(), vaultPrefix: prefix = "" }) {
  const root = checkedRoot(workspaceRoot);
  const input = assertSafeTarget(root, snapshotPath, false);
  let snapshot;
  try { snapshot = JSON.parse(readFileSync(input, "utf8")); } catch { fail("OBS_SYNC_SNAPSHOT"); }
  if (snapshot?.schemaVersion !== 1 || !Array.isArray(snapshot.records)) fail("OBS_SYNC_SNAPSHOT");
  const outputDir = ensureDir(root, output);
  const wikilinkPrefix = vaultPrefix(prefix);
  const indexTarget = assertSafeTarget(root, join(outputDir, "索引.md"));
  try { lstatSync(indexTarget); fail("OBS_SYNC_EXISTS"); } catch (error) { if (error?.code !== "ENOENT") throw error; }
  const totals = new Map();
  for (const record of snapshot.records) { const key = `${record.projectId}|${reportStatus(record.issue)}`; totals.set(key, (totals.get(key) ?? 0) + 1); }
  const rows = [...totals].sort().map(([key, count]) => { const [projectId, status] = key.split("|"); return `| ${projectId} | ${status} | ${count} |`; }).join("\n") || "| 无 | 无 | 0 |";
  const index = `---\ntitle: AI 专项索引\nprojection: read-only\nsource_of_truth: Taskboard\ncaptured_at: ${JSON.stringify(snapshot.capturedAt)}\n---\n\n# AI 专项索引\n\n> [!warning] 只读镜像\n> 此索引仅便于检索和复盘。Taskboard 仍是议题状态与完整绑定的唯一权威来源；项目事实和稳定规则仍以其正式来源为准。\n\n抓取状态：${snapshot.source?.status ?? "unknown"}；项目数：${snapshot.projects?.length ?? 0}；已投影议题数：${snapshot.records.length}。\n\n## 客观计数\n\n| 项目 | 状态 | 议题数 |\n| --- | --- | ---: |\n${rows}\n\n## 规则入口\n\n[[70-AI事项/工作流规则/索引|规则来源]]\n\n## 议题\n\n${snapshot.records.map((record) => `- [[${wikilinkPrefix}议题/${record.projectId}/${idOf(record.issue)}|${titleOf(record.issue)}]] · ${reportStatus(record.issue)}`).join("\n") || "- 无"}\n`;
  writeFileSync(indexTarget, index, { encoding: "utf8", flag: "wx", mode: 0o600 });
  for (const record of snapshot.records) {
    const issueId = idOf(record.issue);
    if (!COMPONENT.test(record.projectId) || !UUID.test(issueId)) fail("OBS_SYNC_SNAPSHOT");
    const dir = ensureDir(root, join(outputDir, "议题", record.projectId));
    const page = assertSafeTarget(root, join(dir, `${issueId}.md`));
    try { writeFileSync(page, issuePage(record), { encoding: "utf8", flag: "wx", mode: 0o600 }); } catch (error) { if (error?.code === "EEXIST") fail("OBS_SYNC_EXISTS"); throw error; }
  }
  return { status: "complete", output: outputDir, issues: snapshot.records.length };
}
function main() {
  try {
    const { command, options } = parseArgs(process.argv.slice(2));
    const result = command === "capture" ? capture({ output: options.output, taskctl: options.taskctl, memoryMap: options["memory-map"] }) : render({ snapshot: options.snapshot, output: options.output, vaultPrefix: options["vault-prefix"] });
    process.stdout.write(`${JSON.stringify(result)}\n`);
    if (result.status === "partial") { process.stderr.write("OBS_SYNC_PARTIAL\n"); process.exitCode = 1; }
  } catch (error) { process.stderr.write(`${safeCode(error)}\n`); process.exitCode = 1; }
}
if (process.argv[1] && fileURLToPath(import.meta.url) === resolve(process.argv[1])) main();
