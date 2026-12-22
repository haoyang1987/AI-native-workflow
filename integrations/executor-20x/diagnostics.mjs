// Retain bounded failure evidence only; never persist raw CLI streams.
export function sanitizeDiagnostic(value) {
  return String(value ?? '')
    .replace(/-----BEGIN [^-]*PRIVATE KEY-----[\s\S]*?(?:-----END [^-]*PRIVATE KEY-----|$)/g, '[REDACTED_KEY]')
    .replace(/\u001b\[[0-9;]*[A-Za-z]/g, '')
    .replace(/https?:\/\/[^\s<>"']+/gi, '[REDACTED_URL]')
    .replace(/\bBearer\s+[^\s,"'}]+/gi, 'Bearer [REDACTED]')
    .replace(/(["']?(?:[\w-]*(?:token|password|secret|api[_-]?key|authorization|cookie)[\w-]*)["']?\s*[:=]\s*)(?:"[^"\n]*"|'[^'\n]*'|[^\s,;}]+)/gi, '$1[REDACTED]')
    .replace(/\b(?:sk-[A-Za-z0-9_-]+|gh[pousr]_[A-Za-z0-9_]+|github_pat_[A-Za-z0-9_]+)\b/g, '[REDACTED_CREDENTIAL]')
    .replace(/\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)?\b/g, '[REDACTED_JWT]')
    .replace(/[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}/gi, '[REDACTED_EMAIL]')
    .replace(/\b[A-Za-z0-9_+\/-]{80,}={0,2}/g, '[REDACTED_LONG_VALUE]')
    .slice(0, 2400);
}

export function failureDiagnostic(event) {
  const message = sanitizeDiagnostic(event.message ?? event.error?.message ?? '');
  const code = event.error?.code ?? event.code;
  return {
    type: event.type === 'turn.failed' ? 'turn.failed' : 'error', message,
    errorCode: /^[a-z][a-z0-9_]{0,64}$/i.test(code ?? '') ? code : null,
    httpStatus: message.match(/\b(400|401|403|404|408|429|500|502|503|504)\b/)?.[1] ?? null,
    requestId: message.match(/\b(?:request[ _-]?id|req[ _-]?id)\s*[:=]\s*(req_[a-z0-9]{8,64}|[a-f0-9-]{16,40})\b/i)?.[1] ?? null,
  };
}
