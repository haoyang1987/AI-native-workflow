#!/usr/bin/env node
// Build a version-pinned external runtime. Never edits the signed App or user data.
import { execFileSync } from "node:child_process";
import { readFile, mkdir, symlink, unlink, cp, writeFile, readdir } from "node:fs/promises";
import { createHash } from "node:crypto";
import { fileURLToPath } from "node:url";
import path from "node:path";

const here = path.dirname(fileURLToPath(import.meta.url));
const sourceRepo = "/Users/zhaohaoyang/.local/share/codex-taskboard";
const app = "/Applications/Codex Taskboard.app";
const expectedVersion = "1.1.22";
const commit = "bd264e7ff3402785f1e8b0bb789106358352707b";
const destination = process.argv[2];
if (!destination || !path.isAbsolute(destination)) throw new Error("Provide a new absolute destination directory");
const installed = execFileSync("/usr/libexec/PlistBuddy", ["-c", "Print :CFBundleShortVersionString", `${app}/Contents/Info.plist`], { encoding: "utf8" }).trim();
if (installed !== expectedVersion) throw new Error(`Installed ${installed} is not validated; expected ${expectedVersion}. No build started.`);
const hash = bytes => createHash("sha256").update(bytes).digest("hex");
if (hash(await readFile(`${app}/Contents/Resources/app/server/app.mjs`)) !== "6b7b9efd678d959eb3cd2d063182126294d923600c14019810325df435e2bb2b") throw new Error("Official runtime source changed; compatibility review required");
await mkdir(destination); // Refuse to overwrite any existing directory.
const archive = execFileSync("git", ["-C", sourceRepo, "archive", commit], { maxBuffer: 40 * 1024 * 1024 });
execFileSync("tar", ["-x", "-C", destination], { input: archive });
const patchFile = path.join(here, "compat-1.1.22.patch");
execFileSync("git", ["apply", "--check", patchFile], { cwd: destination });
execFileSync("git", ["apply", patchFile], { cwd: destination });
const modules = path.join(destination, "node_modules");
await symlink(path.join(sourceRepo, "node_modules"), modules);
try {
  execFileSync(process.execPath, ["node_modules/typescript/bin/tsc", "-p", "web/tsconfig.json", "--noEmit"], { cwd: destination, stdio: "inherit" });
  execFileSync(process.execPath, ["node_modules/vite/bin/vite.js", "build", "--config", "web/vite.config.ts", "--configLoader", "runner"], { cwd: destination, stdio: "inherit" });
} finally {
  await unlink(modules); // Only the build-local symlink created immediately above.
}
// Pin the tiny production dependencies rather than depend on future App updates.
await cp(`${app}/Contents/Resources/app/node_modules`, modules, { recursive: true, errorOnExist: true });
const files = {};
async function inventory(dir) {
  for (const entry of await readdir(path.join(destination, dir), { withFileTypes: true })) {
    const relative = path.posix.join(dir, entry.name);
    if (entry.isDirectory()) await inventory(relative);
    else if (entry.isFile()) files[relative] = hash(await readFile(path.join(destination, relative)));
    else throw new Error(`Unexpected non-file runtime entry: ${relative}`);
  }
}
for (const dir of ["server", "shared", "scripts", "inject", "dist/web", "node_modules"]) await inventory(dir);
await writeFile(path.join(destination, "compat-manifest.json"), JSON.stringify({ schemaVersion: 1, officialVersion: expectedVersion, runtimeVersion: `${expectedVersion}+personal-compat.1`, sourceCommit: commit, patchSha256: hash(await readFile(patchFile)), builtAt: new Date().toISOString(), files }, null, 2) + "\n");
console.log(JSON.stringify({ built: destination, version: expectedVersion, sourceCommit: commit, runtimeFiles: Object.keys(files).length }));
