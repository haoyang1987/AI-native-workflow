import assert from "node:assert/strict";
import test from "node:test";
import { mkdtemp, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import { pathToFileURL } from "node:url";

const source = process.env.TASKBOARD_COMPAT_SOURCE;
if (!source || !path.isAbsolute(source)) throw new Error("Set TASKBOARD_COMPAT_SOURCE to an isolated source checkout");
const { createTaskboardServer } = await import(pathToFileURL(path.join(source, "server/app.mjs")));

test("an upgraded runtime must enqueue a drag-to-processing request instead of merely changing the card", async () => {
  const directory = await mkdtemp(path.join(tmpdir(), "ai16-upgrade-fixture-"));
  const app = createTaskboardServer({ dataDirectory: directory, serialDispatch: true });
  try {
    const address = await app.listen({ port: 0 });
    const base = `http://127.0.0.1:${address.port}`;
    const created = await fetch(base + "/api/tasks", {
      method: "POST", headers: { "content-type": "application/json" },
      body: JSON.stringify({ projectId: "local", title: "isolated upgrade fixture", status: "backlog" }),
    }).then(r => r.json());
    assert.ok(created.task?.id);
    const response = await fetch(base + `/api/tasks/${created.task.id}/move`, {
      method: "POST", headers: { "content-type": "application/json" },
      body: JSON.stringify({ version: created.task.version, status: "in_progress" }),
    });
    assert.equal(response.ok, true);
    const moved = await response.json();
    assert.equal(moved.task.status, "todo", "processing drag must enter the project queue before any claim");
    const queue = await fetch(base + "/api/serial-dispatch").then(r => r.json());
    assert.equal(queue.enabled, true);
    assert.deepEqual(queue.queue.map(row => row.id), [created.task.id]);
    assert.equal(queue.leases.length, 0, "unbound fixture must never contact a real Codex thread");
  } finally {
    await app.close();
    await rm(directory, { recursive: true, force: true });
  }
});
