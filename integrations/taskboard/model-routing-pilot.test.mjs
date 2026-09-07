import assert from "node:assert/strict";
import test from "node:test";
import { mkdtemp, writeFile, rm, readFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createHash } from "node:crypto";
import { modelPilotForDispatch, modelPilotStatus, assertPilotModelAvailable } from "./model-routing-pilot.mjs";

const root = process.env.TASKBOARD_TRIAL_SOURCE || "/Users/zhaohaoyang/.local/share/taskboard-trial-1.1.20";
const { ProjectSerialDispatch } = await import(pathToFileURL(path.join(root, "server/project-serial-dispatch.mjs")));
const { TaskboardDatabase } = await import(pathToFileURL(path.join(root, "server/database.mjs")));
const actor = { type: "user", id: "fixture", name: "Fixture", avatarUrl: null };
const binding = { threadId: "thread-1", codexProjectId: "project-1", codexProjectKind: "local", codexHostId: "local", workspacePath: "/fixture" };
const productionConfig = fileURLToPath(new URL("./model-routing-pilot.json", import.meta.url));

async function fixture({ configPath = productionConfig, modelAvailable = true, projectId = "k1", lostAck = false } = {}) {
  const db = new TaskboardDatabase(":memory:");
  if (projectId !== "local") db.createProject({ id: projectId, name: projectId, workspacePath: "/fixture" });
  const calls = [], active = new Set();
  const client = { async close() {}, async request(method, params) {
    calls.push({ method, params });
    await Promise.resolve();
    if (method === "model/list") return { data: modelAvailable ? [{ model: "gpt-6-astra" }] : [], nextCursor: null };
    if (method === "turn/start") {
      active.add(params.threadId);
      if (lostAck) throw new Error("lost acknowledgement");
      return { turn: { id: `turn-${calls.length}` } };
    }
    if (method === "turn/steer") return { turnId: params.expectedTurnId };
    return { thread: { id: params.threadId, cwd: "/fixture", status: { type: active.has(params.threadId) ? "active" : "idle" } } };
  } };
  const queue = new ProjectSerialDispatch({ database: db, clientForHost: () => client, modelPilotPath: configPath });
  const create = title => db.createTask({ projectId, title, description: title, status: "todo", priority: "medium", labels: [], actor, assignee: actor, startDate: null, dueDate: null, threadBinding: binding });
  const comment = (task, body, type = "user") => db.createComment(task.id, { body, actor: { ...actor, type } });
  const move = (task, status) => { const current = db.getTask(task.id); db.moveTask(task.id, current.version, status, undefined, binding.threadId, binding, actor); };
  return { db, queue, calls, active, create, comment, move, close: async () => { await queue.close(); db.close(); } };
}

test("verified policy applies only to the four local projects", () => {
  for (const projectId of ["ai-workbench", "k1", "k2", "neo"]) {
    const policy = modelPilotForDispatch(productionConfig, { projectId }, binding);
    assert.equal(policy.orchestrator, "gpt-6-astra");
    assert.equal(policy.sha256, createHash("sha256").update(policy.policy).digest("hex"));
  }
  for (const projectId of ["local", "tourism", "k1-other"]) assert.equal(modelPilotForDispatch("/missing", { projectId }, binding), null);
  assert.equal(modelPilotForDispatch("/missing", { projectId: "k1" }, { ...binding, codexHostId: "remote" }), null);
});

test("disabled policy rolls back on the next read; tampering stops only scoped dispatch", async () => {
  const dir = await mkdtemp("/private/tmp/model-policy-test-");
  try {
    const config = path.join(dir, "pilot.json");
    await writeFile(config, JSON.stringify({ enabled: false }));
    assert.equal(modelPilotForDispatch(config, { projectId: "k1" }, binding), null);
    assert.deepEqual(modelPilotStatus(config), { enabled: false });
    const original = JSON.parse(await readFile(productionConfig, "utf8"));
    await writeFile(path.join(dir, "policy.md"), "unexpected changes");
    await writeFile(config, JSON.stringify({ ...original, policyFile: "policy.md" }));
    assert.throws(() => modelPilotForDispatch(config, { projectId: "k1" }, binding), { code: "MODEL_POLICY_UNAVAILABLE" });
    const f = await fixture({ configPath: config });
    try {
      const a = f.create("A"); await f.queue.tick();
      assert.equal(f.db.getTask(a.id).status, "todo");
      assert.equal(f.queue.snapshot().leases.length, 0);
      assert.equal(f.queue.snapshot().waiting[0].reason, "MODEL_POLICY_UNAVAILABLE");
    } finally { await f.close(); }
  } finally { await rm(dir, { recursive: true, force: true }); }
});

test("model catalogue pagination is supported; missing model does not create a lease", async () => {
  const policy = modelPilotForDispatch(productionConfig, { projectId: "k1" }, binding);
  const pages = [];
  await assertPilotModelAvailable({ async request(method, params) {
    pages.push(params);
    return params.cursor ? { data: [{ model: "gpt-6-astra" }] } : { data: [], nextCursor: "page2" };
  } }, policy);
  assert.equal(pages.length, 2);
  assert.equal(pages[0].includeHidden, false);
  await assert.rejects(assertPilotModelAvailable({ async request() {
    return { data: [{ model: "gpt-6-astra", hidden: true }], nextCursor: null };
  } }, policy), { code: "MODEL_PILOT_UNAVAILABLE" });
  const f = await fixture({ modelAvailable: false });
  try {
    const a = f.create("A"); await f.queue.tick();
    assert.equal(f.db.getTask(a.id).status, "todo");
    assert.deepEqual(f.db.getTask(a.id).threadBinding, binding);
    assert.equal(f.queue.snapshot().leases.length, 0);
    assert.equal(f.queue.snapshot().waiting[0].reason, "MODEL_PILOT_UNAVAILABLE");
    assert.equal(f.calls.some(c => c.method === "turn/start"), false);
  } finally { await f.close(); }
});

test("pilot pins Astra without overriding effort or permissions, retaining FIFO and exact binding", async () => {
  const f = await fixture();
  try {
    const a = f.create("A"), b = f.create("B");
    await Promise.all([f.queue.tick(), f.queue.tick()]);
    const starts = () => f.calls.filter(c => c.method === "turn/start");
    assert.equal(starts().length, 1);
    assert.equal(starts()[0].params.model, "gpt-6-astra");
    assert.deepEqual(Object.keys(starts()[0].params).sort(), ["input", "model", "threadId"]);
    assert.match(starts()[0].params.input[0].text, /policy_id=astra-terra-luna-v1/);
    assert.match(starts()[0].params.input[0].text, /gpt-5.6-terra/);
    assert.match(starts()[0].params.input[0].text, /gpt-5.6-luna/);
    assert.deepEqual(f.db.getTask(a.id).threadBinding, binding);
    assert.equal(f.db.getTask(b.id).status, "todo");
    f.comment(a, "A result", "agent"); f.move(a, "in_review");
    await f.queue.tick(); assert.equal(starts().length, 1);
    f.active.clear(); await f.queue.tick();
    assert.equal(starts().length, 2);
    assert.equal(f.db.getTask(a.id).status, "in_review");
    assert.equal(f.db.getTask(b.id).status, "in_progress");
  } finally { await f.close(); }
});

test("current comments steer the same turn without switching models or injecting queued work", async () => {
  const f = await fixture();
  try {
    const a = f.create("A"), b = f.create("B"); await f.queue.tick();
    f.comment(a, "A correction"); f.comment(b, "B correction");
    const startCount = f.calls.filter(c => c.method === "turn/start").length;
    await f.queue.tick();
    const steer = f.calls.filter(c => c.method === "turn/steer");
    assert.equal(steer.length, 1);
    assert.equal(steer[0].params.expectedTurnId, f.queue.snapshot().leases[0].turnId);
    assert.equal("model" in steer[0].params, false);
    assert.match(steer[0].params.input[0].text, /A correction/);
    assert.doesNotMatch(steer[0].params.input[0].text, /B correction/);
    assert.equal(f.calls.filter(c => c.method === "turn/start").length, startCount);
  } finally { await f.close(); }
});

test("busy threads remain untouched; non-pilot projects inherit their original model", async () => {
  for (const projectId of ["k1", "local"]) {
    const f = await fixture({ projectId });
    try {
      const a = f.create("A"); f.active.add(binding.threadId); await f.queue.tick();
      assert.equal(f.calls.some(c => ["model/list", "thread/resume", "turn/start"].includes(c.method)), false);
      f.active.clear(); await f.queue.tick();
      const start = f.calls.find(c => c.method === "turn/start");
      assert.equal(start.params.model, projectId === "k1" ? "gpt-6-astra" : undefined);
      assert.equal(f.db.getTask(a.id).status, "in_progress");
    } finally { await f.close(); }
  }
});

test("lost pilot start acknowledgement never causes a retry", async () => {
  const f = await fixture({ lostAck: true });
  try {
    const a = f.create("A"), b = f.create("B"); await f.queue.tick();
    f.active.clear(); await f.queue.tick();
    assert.equal(f.db.getTask(a.id).status, "blocked");
    assert.equal(f.db.getTask(b.id).status, "todo");
    assert.equal(f.calls.filter(c => c.method === "turn/start").length, 1);
    assert.equal(f.queue.snapshot().leases[0].phase, "uncertain");
  } finally { await f.close(); }
});
