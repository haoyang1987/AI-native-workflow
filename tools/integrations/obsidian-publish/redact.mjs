export function redact(value, key = "") {
  if (Array.isArray(value)) return value.map((item) => redact(item));
  if (value && typeof value === "object") return Object.fromEntries(Object.entries(value).map(([k, v]) => [k, redact(v, k)]));
  if (typeof value !== "string") return value;
  if (/(private.?key|authorization|bearer|token|api.?key|secret|password)/i.test(key)) return "[REDACTED]";
  let text = value
    .replace(/-----BEGIN(?: [A-Z0-9]+)? PRIVATE KEY-----[\s\S]*?-----END(?: [A-Z0-9]+)? PRIVATE KEY-----/gi, "[REDACTED_PRIVATE_KEY]")
    .replace(/\b(Bearer|Token)\s+[A-Za-z0-9._~+/=-]+/gi, "$1 [REDACTED]")
    .replace(/["']?\b(api[_-]?key|access[_-]?token|refresh[_-]?token|token|secret|password)["']?\s*[:=]\s*["']?[^\s,;"']+["']?/gi, "$1=[REDACTED]");
  text = text.replace(/https?:\/\/[^\s)\]}]+/gi, (url) => {
    try {
      const parsed = new URL(url);
      if (parsed.username || parsed.password) return "[REDACTED_AUTH_URL]";
      if (/^(localhost|127\.0\.0\.1|\[::1\])$/i.test(parsed.hostname)) return "[REDACTED_LOOPBACK_URL]";
      if (/(^|\/)config(?:\/|$)/i.test(parsed.pathname)) return "[REDACTED_CONFIG_URL]";
      const sensitive = [...parsed.searchParams.keys()].some((name) => /token|key|secret|signature|auth|code|config|password/i.test(name));
      if (!sensitive) return url;
      for (const name of [...parsed.searchParams.keys()]) if (/token|key|secret|signature|auth|code|config|password/i.test(name)) parsed.searchParams.set(name, "REDACTED");
      return parsed.toString();
    } catch { return "[REDACTED_URL]"; }
  });
  return text;
}
