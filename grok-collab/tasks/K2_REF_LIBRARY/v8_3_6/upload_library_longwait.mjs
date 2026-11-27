import fs from "fs";
import crypto from "crypto";
import { reportRequest } from "file:///C:/Users/Administrator/AppData/Roaming/npm/node_modules/@funplus/adclaw-cli/src/report/client.js";

const dir = "C:/Users/Administrator/k2_ref_library/v8_3_6_20261127";
const receiptPath = dir + "/report_upload_v836_longwait.json";
const meta = JSON.parse(fs.readFileSync(dir + "/upload_meta.json", "utf8"));
const buf = fs.readFileSync(dir + "/k2_ref_library_v8_3_6.html");
const sha = crypto.createHash("sha256").update(buf).digest("hex");
if (buf.length !== meta.bytes || sha !== meta.expectSha) {
  throw new Error("html sha/bytes mismatch: bytes=" + buf.length + " sha=" + sha);
}
const html = buf.toString("utf8");

if (fs.existsSync(receiptPath)) {
  const existing = fs.readFileSync(receiptPath, "utf8");
  console.log(JSON.stringify({
    ok: false,
    skipped: true,
    reason: "receipt already exists; refusing to upload again",
    receiptPath,
    existing,
  }, null, 2));
  process.exit(2);
}

const started = new Date().toISOString();
const out = {
  ok: false,
  start: started,
  end: null,
  command: "reportRequest POST /api/v1/ext/html-reports/upload timeoutMs=180000 (same module as official adclaw-cli report upload)",
  title: meta.title,
  summary: meta.summary,
  sha256: sha,
  bytes: buf.length,
  data: null,
  error: null,
};
try {
  const result = await reportRequest("/api/v1/ext/html-reports/upload", {
    method: "POST",
    body: {
      title: meta.title,
      summary: meta.summary,
      html,
    },
    timeoutMs: 180000,
  });
  out.ok = true;
  out.data = result;
} catch (error) {
  out.error = {
    name: error?.name,
    code: error?.code,
    message: error?.message,
    details: error?.details ?? null,
  };
} finally {
  out.end = new Date().toISOString();
  const text = JSON.stringify(out, null, 2);
  fs.writeFileSync(receiptPath, text, "utf8");
  console.log(text);
  if (!out.ok) process.exit(1);
}
