import { execFileSync } from "node:child_process";
import { readFile } from "node:fs/promises";
import { createHash } from "node:crypto";
import path from "node:path";

export async function verifyCompat(root, { installedVersion } = {}) {
  const manifest = JSON.parse(await readFile(path.join(root, "compat-manifest.json"), "utf8"));
  const installed = installedVersion ?? execFileSync("/usr/libexec/PlistBuddy", ["-c", "Print :CFBundleShortVersionString", "/Applications/Codex Taskboard.app/Contents/Info.plist"], { encoding: "utf8" }).trim();
  if (manifest.officialVersion !== "1.1.22" || installed !== manifest.officialVersion) throw new Error(`Taskboard ${installed} has not passed the personal compatibility gate; keep existing service unchanged and request adaptation.`);
  if (manifest.sourceCommit !== "bd264e7ff3402785f1e8b0bb789106358352707b" || !manifest.files?.["server/project-serial-dispatch.mjs"] || !manifest.files?.["server/issue-memory.mjs"] || !manifest.files?.["server/model-routing-pilot.mjs"]) throw new Error("Incomplete compatibility manifest");
  for (const [relative, expected] of Object.entries(manifest.files)) {
    if (path.isAbsolute(relative) || relative.split("/").includes("..")) throw new Error("Invalid manifest path");
    if (createHash("sha256").update(await readFile(path.join(root, relative))).digest("hex") !== expected) throw new Error(`Compatibility file changed: ${relative}`);
  }
  return manifest;
}
