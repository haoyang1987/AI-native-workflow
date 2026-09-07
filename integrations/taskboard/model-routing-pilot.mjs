import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import path from "node:path";

const projects = new Set(["ai-workbench", "k1", "k2", "neo"]);
const unavailable = () => Object.assign(new Error("Model routing policy unavailable"), { code: "MODEL_POLICY_UNAVAILABLE" });

function loadPolicy(configPath) {
  try {
    const config = JSON.parse(readFileSync(configPath, "utf8"));
    if (config.enabled === false) return null;
    if (config.enabled !== true || config.schemaVersion !== 1 || config.policyId !== "astra-terra-luna-v1"
      || config.orchestrator !== "gpt-6-astra" || !Array.isArray(config.projects) || !config.projects.length
      || config.projects.some(id => !projects.has(id)) || typeof config.policyFile !== "string"
      || !/^[a-f0-9]{64}$/.test(config.policySha256)) throw unavailable();
    const policy = readFileSync(path.resolve(path.dirname(configPath), config.policyFile), "utf8");
    const sha256 = createHash("sha256").update(policy).digest("hex");
    if (sha256 !== config.policySha256 || Buffer.byteLength(policy) > 24_000) throw unavailable();
    return Object.freeze({ ...config, policy, sha256 });
  } catch { throw unavailable(); } // Never disclose config content or filesystem error payloads.
}

export function modelPilotForDispatch(configPath, task, binding) {
  if (!configPath || !projects.has(task.projectId) || binding.codexHostId !== "local" || binding.codexProjectKind !== "local") return null;
  const policy = loadPolicy(configPath);
  return policy?.projects.includes(task.projectId) ? policy : null;
}

export function modelPilotStatus(configPath) {
  if (!configPath) return { enabled: false };
  try {
    const policy = loadPolicy(configPath);
    return policy ? { enabled: true, policyId: policy.policyId, sha256: policy.sha256, model: policy.orchestrator, projects: policy.projects }
      : { enabled: false };
  } catch { return { enabled: false, errorCode: "MODEL_POLICY_UNAVAILABLE" }; }
}

export async function assertPilotModelAvailable(client, policy) {
  if (!policy) return;
  try {
    const seen = new Set();
    let cursor;
    do {
      const result = await client.request("model/list", { limit: 100, includeHidden: false, ...(cursor ? { cursor } : {}) });
      if (result?.data?.some(item => item.model === policy.orchestrator && item.hidden !== true)) return;
      cursor = result?.nextCursor;
      if (!cursor || seen.has(cursor)) break;
      seen.add(cursor);
    } while (seen.size < 10);
  } catch { /* An unavailable catalogue does not authorize silently changing the model. */ }
  throw Object.assign(new Error("Pilot orchestrator unavailable"), { code: "MODEL_PILOT_UNAVAILABLE" });
}

export function modelPilotInstructions(policy) {
  return `共享调度试用已获用户批准。policy_id=${policy.policyId}；policy_sha256=${policy.sha256}。以下为本次执行冻结的共享规则快照；当前用户明确修正仍优先。保存快照后按其中规则执行，不读取其他项目记忆。\n\n${policy.policy}`;
}
