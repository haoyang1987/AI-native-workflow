import fs from "fs";
import crypto from "crypto";
import { reportRequest } from "file:///C:/Users/Administrator/AppData/Roaming/npm/node_modules/@funplus/adclaw-cli/src/report/client.js";

const dir = "C:/Users/Administrator/k2_ref_library/v8_2_2_20261120";
const meta = JSON.parse(fs.readFileSync(dir + "/upload_meta.json", "utf8"));
const buf = fs.readFileSync(dir + "/k2_ref_library_v8_2_2.html");
const sha = crypto.createHash("sha256").update(buf).digest("hex");
if (buf.length !== meta.bytes || sha !== meta.expectSha) {
  throw new Error("html sha/bytes mismatch: bytes=" + buf.length + " sha=" + sha);
}
const html = buf.toString("utf8");
const id = "c7ff5ea9-1201-4c52-b8e1-de30127ee996";

const started = new Date().toISOString();
const out = {
  ok: false,
  start: started,
  end: null,
  data: null,
  error: null,
};
try {
  const result = await reportRequest("/api/v1/ext/html-reports/" + id, {
    method: "PATCH",
    body: {
      if_version: 1,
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
  fs.writeFileSync(dir + "/update_library_longwait.json", text, "utf8");
  console.log(text);
  if (!out.ok) process.exit(1);
}
