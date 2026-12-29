import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { stripTypeScriptTypes } from "node:module";
import { resolve, extname, sep } from "node:path";
import { fileURLToPath } from "node:url";

const root=resolve(fileURLToPath(new URL("../",import.meta.url)));
const port=Number(process.argv[2]??5173);
if (!Number.isInteger(port)||port<1024||port>65535) throw new Error("端口应在 1024 至 65535");
const types={
  ".html":"text/html; charset=utf-8",".ts":"text/javascript; charset=utf-8",".js":"text/javascript; charset=utf-8",
  ".mjs":"text/javascript; charset=utf-8",".wasm":"application/wasm",".json":"application/json",".jsonl":"application/x-ndjson",
  ".png":"image/png",".md":"text/markdown; charset=utf-8",
};
const allowed=/^(index\.html|TECH_PLAN\.md|FREEZE_TECH_PLAN\.md|CREATIVE_PLAN\.md|src\/.*\.ts|node_modules\/(three|@dimforge\/rapier3d-compat)\/.*|inputs\/CONFIG_APPROVED_SNAPSHOT\.json|evidence\/.*\.(json|jsonl|png))$/;
const server=createServer(async (req,res)=>{
  try {
    const pathname=decodeURIComponent(new URL(req.url??"/","http://127.0.0.1").pathname);
    const path=pathname==="/"?"index.html":pathname.slice(1);
    const file=resolve(root,path);
    if (req.method!=="GET"||!allowed.test(path)||!file.startsWith(root+sep)) {
      res.writeHead(404).end();
      return;
    }
    const extension=extname(file);
    const data=await readFile(file);
    let body=data;
    if (extension===".ts"&&req.headers["sec-fetch-dest"]==="script") {
      body=stripTypeScriptTypes(data.toString("utf8"),{mode:"strip"});
    }
    res.writeHead(200,{"Content-Type":types[extension]??"application/octet-stream","Cache-Control":"no-store"}).end(body);
  } catch (error) {
    res.writeHead(error.code==="ENOENT"?404:500,{"Content-Type":"text/plain; charset=utf-8"}).end(String(error.message));
  }
});
server.once("error",error=>{console.error("本地运行端口未启动。"+error.message);process.exitCode=1});
server.listen(port,"127.0.0.1",()=>console.log("裂巷救援 · http://127.0.0.1:"+port));
