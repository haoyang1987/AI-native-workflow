import { createHash } from "node:crypto";
import { createServer } from "node:http";
import { readFile, readdir } from "node:fs/promises";
import { join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { stripTypeScriptTypes } from "node:module";

const root = fileURLToPath(new URL("../", import.meta.url));
const rapierPath = "node_modules/@dimforge/rapier3d-compat/rapier.mjs";
const configPath = "inputs/CONFIG_APPROVED_SNAPSHOT.json";

const sha256 = bytes => createHash("sha256").update(bytes).digest("hex");

async function sourceFiles(path) {
  const entries = await readdir(join(root, path), { withFileTypes: true });
  const paths = await Promise.all(entries.map(entry => {
    const child = path + "/" + entry.name;
    return entry.isDirectory() ? sourceFiles(child) : [child];
  }));
  return paths.flat().sort();
}

export async function servedBytes(path) {
  const bytes = await readFile(join(root, path));
  if (path.endsWith(".ts")) return Buffer.from(stripTypeScriptTypes(bytes.toString("utf8")), "utf8");
  return bytes;
}

async function buildIdentity() {
  const paths = ["src/main.ts", "src/boot.ts", "src/audit.ts",
    ...await sourceFiles("src/data"), ...await sourceFiles("src/sim")].sort();
  const files = await Promise.all(paths.map(async path => ({
    path, sha256: sha256(await servedBytes(path))
  })));
  const rapier = await readFile(join(root, rapierPath), "utf8");
  const embedded = [...rapier.matchAll(/\bAGFzbQE[A-Za-z0-9+/]+={0,2}/g)];
  if (embedded.length !== 1) {
    throw new Error("Rapier WASM payload: expected one embedded binary, found " + embedded.length);
  }
  return {
    build_sha: sha256(JSON.stringify(files)),
    build_files: files,
    rapier_wasm_sha: sha256(Buffer.from(embedded[0][0], "base64")),
    rapier_module_sha: sha256(rapier)
  };
}

function isServedPath(path) {
  return path === "index.html" || path === configPath || path === rapierPath || path === "tools/trajectory.mjs"
    || /^src\/(?:[a-zA-Z][a-zA-Z0-9]*\/)*[a-zA-Z][a-zA-Z0-9]*\.ts$/.test(path)
    || /^node_modules\/three\/build\/three\.(?:module|core)\.js$/.test(path)
    || /^node_modules\/three\/examples\/jsm\/(?:loaders\/GLTFLoader|utils\/(?:SkeletonUtils|BufferGeometryUtils))\.js$/.test(path)
    || /^assets\/k2\/(?:hero|survivor)\.glb$/.test(path);
}

export async function startServer(port = 0) {
  const identity = await buildIdentity();
  const server = createServer(async (request, response) => {
    response.setHeader("Cache-Control", "no-store");
    try {
      const path = new URL(request.url, "http://127.0.0.1").pathname.slice(1) || "index.html";
      if (path === "audit/build") {
        response.setHeader("Content-Type", "application/json; charset=UTF-8");
        response.end(JSON.stringify(identity));
        return;
      }
      if (!isServedPath(path) || !["GET", "HEAD"].includes(request.method)) {
        response.writeHead(404).end("Not found");
        return;
      }
      const bytes = await servedBytes(path);
      const type = path.endsWith(".json") ? "application/json"
        : path.endsWith(".html") ? "text/html" : path.endsWith(".glb") ? "model/gltf-binary" : "text/javascript";
      response.setHeader("Content-Type", path.endsWith(".glb") ? type : type + "; charset=UTF-8");
      if (request.method === "HEAD") {
        response.end();
        return;
      }
      response.end(bytes);
    } catch (error) {
      response.writeHead(500, { "Content-Type": "text/plain; charset=UTF-8" });
      response.end(error.message);
    }
  });
  await new Promise((ready, reject) => {
    server.once("error", reject);
    server.listen(port, "127.0.0.1", ready);
  });
  return { server, url: "http://127.0.0.1:" + server.address().port };
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const port = process.argv[2] ? Number(process.argv[2]) : 8066;
  const { url } = await startServer(port);
  console.log(url);
}
