import assert from "node:assert/strict";
import test from "node:test";
import { mkdtemp, rm, writeFile, mkdir } from "node:fs/promises";
import { createHash } from "node:crypto";
import { tmpdir } from "node:os";
import path from "node:path";
import { verifyCompat } from "./verify-compat.mjs";

test("unknown official updates fail before running any compatibility code", async () => {
  await assert.rejects(verifyCompat(process.env.TASKBOARD_COMPAT_SOURCE, { installedVersion: "1.1.23" }), /has not passed/);
});

test("manifest checks all runtime bytes and rejects changed queue code", async () => {
  const directory = await mkdtemp(path.join(tmpdir(), "taskboard-gate-"));
  try {
    await mkdir(path.join(directory, "server"));
    const files = {};
    for (const name of ["project-serial-dispatch", "issue-memory", "model-routing-pilot"]) {
      const file = `server/${name}.mjs`;
      await writeFile(path.join(directory, file), "fixture");
      files[file] = createHash("sha256").update("fixture").digest("hex");
    }
    await writeFile(path.join(directory, "compat-manifest.json"), JSON.stringify({ officialVersion: "1.1.22", sourceCommit: "bd264e7ff3402785f1e8b0bb789106358352707b", files }));
    await verifyCompat(directory, { installedVersion: "1.1.22" });
    await writeFile(path.join(directory, "server/project-serial-dispatch.mjs"), "changed");
    await assert.rejects(verifyCompat(directory, { installedVersion: "1.1.22" }), /file changed/);
  } finally { await rm(directory, { recursive: true, force: true }); }
});
