import { loadAdclawCredentials } from "../config.js";
import { materialRequest } from "../material/client.js";

export async function reportRequest(path, options = {}) {
  const profile = await loadAdclawCredentials();
  const capabilityPath = path.replace(/^\/api\/v1\/ext/, "/api/v1/adclaw/report");
  return materialRequest(capabilityPath, {
    ...options,
    directPath: true,
    profile,
    serviceLabel: "report",
    serviceCodePrefix: "REPORT_API",
  });
}
