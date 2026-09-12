#!/usr/bin/env node
// Personal, local-only trial switch. Never edits the signed App or copies auth files.
import { execFileSync, spawn } from "node:child_process";
import { mkdir, writeFile, chmod, access } from "node:fs/promises";
import { createHash } from "node:crypto";
import path from "node:path";

const userRoot = "/Users/zhaohaoyang";
const appRoot = "/Applications/Codex Taskboard.app";
const node = `${appRoot}/Contents/MacOS/node`;
const officialRoot = `${appRoot}/Contents/Resources/app`;
const launcher = `${appRoot}/Contents/MacOS/codex-taskboard-launcher`;
const trialRoot = `${userRoot}/.local/share/taskboard-trial-1.1.20`;
const dataDirectory = `${userRoot}/Library/Application Support/Codex Taskboard`;
const controlDirectory = `${userRoot}/.local/state/taskboard-trial`;
const taskctl = `${appRoot}/Contents/Resources/bin/taskctl`;
const mode = process.argv[2];
if (!["start", "restart", "recover", "rollback"].includes(mode)) throw new Error("Usage: trial-runtime.mjs start|restart|recover|rollback");

const pause = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
function processes() {
  return execFileSync("/bin/ps", ["-axo", "pid=,ppid=,comm="], { encoding: "utf8" })
    .split("\n").flatMap((line) => {
      const match = line.trim().match(/^(\d+)\s+(\d+)\s+(.+)$/);
      return match ? [{ pid: Number(match[1]), ppid: Number(match[2]), executable: match[3] }] : [];
    });
}
function args(pid) {
  return execFileSync("/bin/ps", ["-ww", "-p", String(pid), "-o", "args="], { encoding: "utf8" });
}
function fingerprint() {
  let result;
  try { result = JSON.parse(execFileSync(taskctl, ["project", "list", "--json"], { encoding: "utf8", timeout: 4000, stdio: ["ignore", "pipe", "ignore"] })); }
  catch { throw new Error("Taskboard project snapshot unavailable; endpoint details suppressed."); }
  const projects = result.projects.map(({ id, workspacePath, issueCount }) => ({ id, workspacePath, issueCount })).sort((a, b) => a.id.localeCompare(b.id));
  return { count: projects.length, hash: createHash("sha256").update(JSON.stringify(projects)).digest("hex") };
}
function signal(record, value, allowOrphan = false) {
  const current = processes().find((candidate) => candidate.pid === record.pid);
  if (!current) return;
  if (current.executable !== record.executable || (current.ppid !== record.ppid && !(allowOrphan && current.ppid === 1))) throw new Error("Process identity changed; switch stopped.");
  process.kill(record.pid, value);
}
async function waitExit(record) {
  const deadline = Date.now() + 45_000;
  while (Date.now() < deadline) {
    if (!processes().some((candidate) => candidate.pid === record.pid)) return;
    let state;
    try { state = execFileSync("/bin/ps", ["-p", String(record.pid), "-o", "stat="], { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim(); }
    catch (error) { if (!processes().some((candidate) => candidate.pid === record.pid)) return; throw error; }
    if (state.startsWith("Z")) return;
    await pause(100);
  }
  throw new Error(`Taskboard process ${record.pid} has not exited; inspect before retrying.`);
}
async function stopPanelRuntime(root, all) {
  const watchers = all.filter((record) => record.executable === node && args(record.pid).includes(`${root}/scripts/codex-injector.mjs`));
  if (watchers.length > 1) throw new Error("Multiple matching panel runtimes; switch stopped.");
  if (!watchers.length) return;
  const watcher = watchers[0];
  const servers = all.filter((record) => record.ppid === watcher.pid && record.executable === node && args(record.pid).includes(`${root}/server/index.mjs`));
  if (servers.length !== 1) throw new Error("Cannot identify the exact panel server; switch stopped.");
  const parent = all.find((record) => record.pid === watcher.ppid && record.executable === launcher);
  // The upstream watcher's SIGTERM cleanup also closes its managed Codex App.
  // Pause its supervisor, close SQLite/server normally, then stop only this
  // watcher without running that App-closing cleanup. Codex itself is untouched.
  signal(watcher, "SIGSTOP");
  try {
    signal(servers[0], "SIGTERM");
    await waitExit(servers[0]);
    if (parent) { signal(parent, "SIGTERM"); await waitExit(parent); }
    signal(watcher, "SIGKILL", true);
    await waitExit(watcher);
  } catch (error) {
    const current = processes().find((record) => record.pid === watcher.pid);
    if (current?.executable === watcher.executable) process.kill(watcher.pid, "SIGCONT");
    throw error;
  }
}

const initial = processes();
const codex = initial.filter((record) => record.executable === "/Applications/ChatGPT.app/Contents/MacOS/ChatGPT")
  .map((record) => ({ ...record, port: Number(args(record.pid).match(/--remote-debugging-port(?:=|\s+)(\d+)/)?.[1]) }))
  .filter((record) => Number.isInteger(record.port) && record.port > 0);
if (codex.length !== 1) throw new Error("Expected one existing Taskboard-enabled Codex; no process changed.");
const before = fingerprint();
await mkdir(controlDirectory, { recursive: true, mode: 0o700 });
if (mode === "rollback") {
  await stopPanelRuntime(trialRoot, initial);
  // Keep the live database, including work performed during the trial.
  execFileSync("/usr/bin/open", ["-a", appRoot]);
  console.log("Official launcher requested. Existing database retained; no snapshot restored.");
} else {
  await access(path.join(trialRoot, "dist/web/index.html"));
  const trialRuntimes = initial.filter((record) => record.executable === node && args(record.pid).includes(`${trialRoot}/scripts/codex-injector.mjs`));
  const officialRuntimes = initial.filter((record) => record.executable === node && args(record.pid).includes(`${officialRoot}/scripts/codex-injector.mjs`));
  if (mode === "recover" && (trialRuntimes.length !== 1 || officialRuntimes.length !== 1)) throw new Error("Recover requires one verified official runtime and one trial runtime; no process changed.");
  if (mode === "restart" && trialRuntimes.length !== 1) throw new Error("Restart requires exactly one existing trial runtime; no process changed.");
  if (mode === "start" && trialRuntimes.length) {
    console.log("Trial already running; no duplicate launcher started.");
    process.exit(0);
  }
  const stamp = new Date().toISOString().replace(/[:.]/g, "-");
  const backupDirectory = path.join(controlDirectory, "backups", stamp);
  await mkdir(backupDirectory, { recursive: true, mode: 0o700 });
  const backup = path.join(backupDirectory, "taskboard.sqlite");
  execFileSync("/usr/bin/sqlite3", ["-cmd", ".timeout 5000", path.join(dataDirectory, "taskboard.sqlite"), `.backup '${backup}'`], { stdio: "ignore" });
  await chmod(backup, 0o600);
  const integrity = execFileSync("/usr/bin/sqlite3", [backup, "PRAGMA integrity_check;"], { encoding: "utf8" }).trim();
  if (integrity !== "ok") throw new Error("Backup integrity check failed; no process changed.");
  if (mode === "recover") {
    // An App update can launch the official service while the personal trial
    // still owns the same database. Close both writers, then attach only the
    // trial to the existing Codex process. Never downgrade the signed App.
    await stopPanelRuntime(officialRoot, initial);
    await stopPanelRuntime(trialRoot, processes());
  } else {
    await stopPanelRuntime(mode === "restart" ? trialRoot : officialRoot, initial);
  }
  const env = { ...process.env };
  for (const key of Object.keys(env)) if (key.startsWith("CODEX_TASKBOARD_")) delete env[key];
  delete env.CODEX_API_KEY;
  Object.assign(env, {
    CODEX_TASKBOARD_DATA_DIR: dataDirectory,
    CODEX_TASKBOARD_RUNTIME_FILE: path.join(dataDirectory, "launcher-runtime.json"),
    CODEX_TASKBOARD_HOST: "127.0.0.1",
    CODEX_TASKBOARD_PORT: "47823",
    CODEX_TASKBOARD_VERSION: "1.1.20+model-routing-pilot",
    CODEX_TASKBOARD_SERIAL_DISPATCH: "1",
    CODEX_TASKBOARD_MODEL_PILOT_PATH: `${userRoot}/Documents/ChatGPT/AI 工作台/integrations/taskboard/model-routing-pilot.json`,
    CODEX_TASKBOARD_ISSUE_MEMORY_WORKSPACES: JSON.stringify({
      "ai-workbench": `${userRoot}/Documents/ChatGPT/AI 工作台`,
      k1: [
        `${userRoot}/.codex/worktrees/bff3/AI 工作台`,
        `${userRoot}/.codex/worktrees/1727/AI 工作台`,
        `${userRoot}/.codex/worktrees/de7d/AI 工作台`,
      ],
      k2: `${userRoot}/.codex/worktrees/dc87/AI 工作台`,
      neo: `${userRoot}/.codex/worktrees/10b5/AI 工作台`,
      "temp-fc4c971c-4e66-4e8d-b892-ae90f643cbca": `${userRoot}/Documents/ChatGPT/旅游攻略`,
    }),
    CODEX_TASKBOARD_SKILL_PATH: `${userRoot}/.agents/skills/manage-taskboard/SKILL.md`,
    CODEX_TASKBOARD_CODEX_PROFILE: path.join(dataDirectory, "codex-profile"),
  });
  // No profile import, credential copy, URL logging or permission overrides.
  // Only future allowlisted issue turns use the approved model pilot; active turns are untouched.
  const child = spawn(node, [path.join(trialRoot, "scripts/codex-injector.mjs"), "--launch", "--watch", "--attach-existing", "--open", "--port", String(codex[0].port)], {
    cwd: trialRoot, env, detached: true, stdio: "ignore",
  });
  await new Promise((resolve, reject) => { child.once("spawn", resolve); child.once("error", reject); });
  child.unref();
  await writeFile(path.join(controlDirectory, "trial-process.json"), JSON.stringify({ pid: child.pid, source: trialRoot, backup, startedAt: stamp }) + "\n", { mode: 0o600 });
  let after;
  for (let attempt = 0; attempt < 30; attempt++) {
    await pause(300);
    try { after = fingerprint(); break; } catch { /* service startup only */ }
  }
  if (!after) throw new Error("Trial service has not become ready. Run rollback to restore the official launcher.");
  if (after.hash !== before.hash) throw new Error("Project/count snapshot changed; inspect before continuing.");
  if (!processes().some((record) => record.pid === codex[0].pid && record.executable === codex[0].executable)) throw new Error("Original Codex process changed; inspect before continuing.");
  console.log(JSON.stringify({ mode: "trial", version: env.CODEX_TASKBOARD_VERSION, pid: child.pid, codexRestarted: false, projectCount: after.count, projectSnapshotUnchanged: true, backup }, null, 2));
}
