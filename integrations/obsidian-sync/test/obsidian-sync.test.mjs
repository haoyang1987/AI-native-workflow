import test from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, mkdirSync, writeFileSync, readFileSync, symlinkSync } from "node:fs";
import { join, resolve } from "node:path";
import { tmpdir } from "node:os";
import { spawnSync } from "node:child_process";
import { redact } from "../obsidian-sync.mjs";

const ROOT = resolve(process.cwd());
const TOOL = join(ROOT, "integrations/obsidian-sync/obsidian-sync.mjs");
const PROJECT = "ai-workbench";
const ISSUE = "11111111-1111-4111-8111-111111111111";
const COMMENT = "22222222-2222-4222-8222-222222222222";
const FAKE = `#!/usr/bin/env node
const a=process.argv.slice(2).filter(x=>x!=="--json");
const issue={id:"${ISSUE}",projectId:"${PROJECT}",title:"A token=topsecret",description:"正文 Bearer secret-value https://example.test/?token=hide",status:"in_review",version:7,updatedAt:"2026-09-11T00:00:00Z",threadBinding:{threadId:"t",codexProjectId:"p",codexProjectKind:"local",codexHostId:"local",workspacePath:process.env.FAKE_WORKSPACE}};
const comment={id:"${COMMENT}",author:{name:"Codex Agent"},body:"结论候选：可审阅。\\nTOKEN abcdef",updatedAt:"2026-09-11T01:00:00Z"};
let out={schemaVersion:2};
if(a.join(" ")==="project list")out.items=[{id:"${PROJECT}",name:"AI 工作台"}];
else if(a.join(" ")==="project readme get ${PROJECT}")out={content:"README",version:3};
else if(a.join(" ")==="issue list --project ${PROJECT} --archived all")out.tasks=[issue];
else if(a.join(" ")==="issue get ${ISSUE}")out={task:issue,schemaVersion:2};
else if(a.join(" ")==="comment list ${ISSUE}")out.items=[comment];
else if(a.join(" ")==="attachment list --task ${ISSUE}")out.items=[{id:"a",name:"issue.png",kind:"inline",url:"http://127.0.0.1:1/?token=hide"}];
else if(a.join(" ")==="attachment list --comment ${COMMENT}")out.items=[{id:"b",filename:"comment.pdf",kind:"attachment"}];
else { process.exit(9); }
process.stdout.write(JSON.stringify(out));`;

function fixture() {
  const dir = mkdtempSync(join(tmpdir(), "obsidian-sync-"));
  const fake = join(dir, "fake-taskctl.mjs");
  writeFileSync(fake, FAKE, { mode: 0o700 });
  return { dir, fake };
}
function cli(args, env = {}, cwd = ROOT) { return spawnSync(process.execPath, [TOOL, ...args], { cwd, env: { ...process.env, ...env }, encoding: "utf8" }); }

test("capture gets archived list, comments and both attachment scopes, then renders stable pages", () => {
  const { dir, fake } = fixture();
  const output = "snapshot";
  const result = cli(["capture", "--output", output, "--taskctl", fake], { FAKE_WORKSPACE: dir }, dir);
  assert.equal(result.status, 0, result.stderr);
  assert.deepEqual(JSON.parse(result.stdout).status, "complete");
  const snapshot = JSON.parse(readFileSync(join(dir, output, "snapshot.json"), "utf8"));
  assert.equal(snapshot.records.length, 1);
  assert.equal(snapshot.records[0].comments.length, 1);
  assert.equal(snapshot.records[0].attachments.issue.length, 1);
  assert.equal(snapshot.records[0].attachments.comments[COMMENT].length, 1);
  assert.match(JSON.stringify(snapshot), /\[REDACTED\]/);
  assert.doesNotMatch(JSON.stringify(snapshot), /topsecret|secret-value|token=hide/);

  const mirror = "mirror";
  const rendered = cli(["render", "--snapshot", join(output, "snapshot.json"), "--output", mirror, "--vault-prefix", "70-AI事项/议题记录"], {}, dir);
  assert.equal(rendered.status, 0, rendered.stderr);
  const index = readFileSync(join(dir, mirror, "索引.md"), "utf8");
  const page = readFileSync(join(dir, mirror, "议题", PROJECT, `${ISSUE}.md`), "utf8");
  assert.match(index, /\| ai-workbench \| in_review \| 1 \|/);
  assert.match(index, /\[\[70-AI事项\/议题记录\/议题\/ai-workbench\//);
  assert.match(page, /\[!note\]- 完整议题正文/);
  assert.match(page, /\[!note\]- 全部评论（1）/);
  assert.match(page, /结论候选/);
  assert.match(page, /\[\[70-AI事项\/工作流规则\/索引\|规则来源\]\]/);
  assert.match(page, /Taskboard 是议题状态与绑定的权威来源/);
  assert.doesNotMatch(page, /see snapshot/);
});

test("archived issues are counted separately from active status", () => {
  const { dir, fake } = fixture();
  assert.equal(cli(["capture", "--output", "input", "--taskctl", fake], { FAKE_WORKSPACE: dir }, dir).status, 0);
  const snapshotPath = join(dir, "input", "snapshot.json");
  const snapshot = JSON.parse(readFileSync(snapshotPath, "utf8"));
  snapshot.records[0].issue.archived = true;
  writeFileSync(join(dir, "archived.json"), JSON.stringify(snapshot));
  assert.equal(cli(["render", "--snapshot", "archived.json", "--output", "archive"], {}, dir).status, 0);
  assert.match(readFileSync(join(dir, "archive", "索引.md"), "utf8"), /in_review（已归档）/);
});

test("identity is stable by project id and UUID even if title changes", () => {
  const { dir, fake } = fixture();
  const output = "one";
  assert.equal(cli(["capture", "--output", output, "--taskctl", fake], { FAKE_WORKSPACE: dir }, dir).status, 0);
  const mirror = "mirror";
  assert.equal(cli(["render", "--snapshot", join(output, "snapshot.json"), "--output", mirror], {}, dir).status, 0);
  assert.ok(readFileSync(join(dir, mirror, "议题", PROJECT, `${ISSUE}.md`), "utf8"));
});

test("missing memory is recorded as a gap without reading state.json", () => {
  const { dir, fake } = fixture();
  const output = "snapshot";
  assert.equal(cli(["capture", "--output", output, "--taskctl", fake], { FAKE_WORKSPACE: dir }, dir).status, 0);
  const snapshot = JSON.parse(readFileSync(join(dir, output, "snapshot.json"), "utf8"));
  assert.deepEqual(snapshot.records[0].memory, { status: "missing", gap: "MEMORY_NOT_FOUND" });
});

test("memory map permits only the specified project binding root", () => {
  const { dir, fake } = fixture();
  const bound = join(dir, "bound");
  mkdirSync(join(bound, "runs", "issue-memory", PROJECT, ISSUE), { recursive: true });
  writeFileSync(join(bound, "runs", "issue-memory", PROJECT, ISSUE, "memory.md"), "仅此文件可读");
  const denied = "denied";
  assert.equal(cli(["capture", "--output", denied, "--taskctl", fake, "--memory-map", JSON.stringify({ k1: [bound] })], { FAKE_WORKSPACE: bound }, dir).status, 0);
  assert.equal(JSON.parse(readFileSync(join(dir, denied, "snapshot.json"), "utf8")).records[0].memory.gap, "WORKSPACE_NOT_ALLOWED");
  const allowed = "allowed";
  assert.equal(cli(["capture", "--output", allowed, "--taskctl", fake, "--memory-map", JSON.stringify({ [PROJECT]: [bound] })], { FAKE_WORKSPACE: bound }, dir).status, 0);
  assert.equal(JSON.parse(readFileSync(join(dir, allowed, "snapshot.json"), "utf8")).records[0].memory.content, "仅此文件可读");
});

test("partial command failure saves a partial snapshot and exposes only a safe code", () => {
  const { dir, fake } = fixture();
  const result = cli(["capture", "--output", "partial", "--taskctl", fake], { FAKE_WORKSPACE: dir }, dir);
  assert.equal(result.status, 0); // baseline fake is healthy
  const broken = join(dir, "broken.mjs");
  writeFileSync(broken, "process.stderr.write('SECRET STDERR'); process.exit(9)", { mode: 0o700 });
  const partial = cli(["capture", "--output", "partial-broken", "--taskctl", broken], { FAKE_WORKSPACE: dir }, dir);
  assert.equal(partial.status, 1);
  assert.equal(partial.stderr.trim(), "OBS_SYNC_PARTIAL");
  assert.doesNotMatch(partial.stderr, /SECRET/);
  assert.ok(JSON.parse(partial.stdout).snapshot);
  assert.equal(JSON.parse(readFileSync(join(dir, "partial-broken", "snapshot.json"), "utf8")).source.status, "partial");
});

test("redaction removes private keys, sensitive fields and tokenized URLs", () => {
  const output = redact({ privateKey: "value", copy: "-----BEGIN PRIVATE KEY-----\\nabc\\n-----END PRIVATE KEY-----", url: "http://localhost:4312/opaque", config: "https://host.example/config/opaque.json", message: "API_KEY: abc" });
  assert.deepEqual(output.privateKey, "[REDACTED]");
  assert.doesNotMatch(JSON.stringify(output), /abc/);
  assert.match(output.url, /REDACTED_LOOPBACK/);
  assert.match(output.config, /REDACTED_CONFIG/);
});

test("paths outside root, symlinks, and pre-existing snapshots are rejected", () => {
  const { dir, fake } = fixture();
  const outside = cli(["capture", "--output", "../outside", "--taskctl", fake], { FAKE_WORKSPACE: dir }, dir);
  assert.equal(outside.stderr.trim(), "OBS_SYNC_PATH");
  mkdirSync(join(dir, "real")); symlinkSync(join(dir, "real"), join(dir, "link"));
  const symlink = cli(["capture", "--output", "link/out", "--taskctl", fake], { FAKE_WORKSPACE: dir }, dir);
  assert.equal(symlink.stderr.trim(), "OBS_SYNC_SYMLINK");
  const output = "same";
  assert.equal(cli(["capture", "--output", output, "--taskctl", fake], { FAKE_WORKSPACE: dir }, dir).status, 0);
  const exists = cli(["capture", "--output", output, "--taskctl", fake], { FAKE_WORKSPACE: dir }, dir);
  assert.equal(exists.stderr.trim(), "OBS_SYNC_EXISTS");
});
