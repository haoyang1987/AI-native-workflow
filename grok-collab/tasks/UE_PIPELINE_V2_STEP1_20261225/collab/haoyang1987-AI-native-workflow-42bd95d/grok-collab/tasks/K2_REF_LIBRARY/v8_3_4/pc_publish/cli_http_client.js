import { CliError } from "./errors.js";
import { allowsInsecureHttpHost } from "./network.js";
import { VERSION } from "./version.js";

const DEFAULT_TIMEOUT_MS = 30_000;
const MAX_JSON_BYTES = 16 * 1024 * 1024;
const FEISHU_OPEN_ID_PATTERN = /^ou_[A-Za-z0-9_-]{5,61}$/;
const FEISHU_UNION_ID_PATTERN = /^on_[A-Za-z0-9_-]{5,61}$/;

function adclawClientHeaders() {
  return {
    "X-AdClaw-Client": "adclaw-cli",
    "X-AdClaw-Client-Version": VERSION,
  };
}

export async function fetchBootstrapConfig(configUrl) {
  const source = parseHttpUrl(configUrl, "config URL");
  const fragment = new URLSearchParams(source.hash.replace(/^#/, ""));
  const code = fragment.get("b") || source.searchParams.get("b");
  if (!code || !/^[A-Za-z0-9_-]{32,256}$/.test(code)) {
    throw new CliError("INVALID_CONFIG_LINK", "config URL does not contain a valid one-time code");
  }
  if (source.pathname !== "/api/v1/adclaw/cli/config") {
    throw new CliError("INVALID_CONFIG_LINK", "config URL path is not recognized");
  }
  const endpoint = new URL(source.pathname, source.origin);
  return requestUrl(endpoint, {
    method: "POST",
    headers: {
      Accept: "application/json",
      "Content-Type": "application/json",
      ...adclawClientHeaders(),
    },
    body: JSON.stringify({ code }),
    redirect: "error",
    timeoutMs: 15_000,
    maxBytes: 64 * 1024,
  });
}

export async function requestAdclaw(profile, path, options = {}) {
  return requestAuthenticated(profile, path, "AdClaw", options);
}

export async function requestAdclawBinary(profile, path, options = {}) {
  const base = parseHttpUrl(profile.base_url, "AdClaw base URL");
  const url = new URL(path, `${base.toString().replace(/\/$/, "")}/`);
  if (url.origin !== base.origin) {
    throw new CliError("INVALID_API_PATH", "AdClaw request path escaped the configured origin");
  }
  return requestBinaryUrl(url, {
    headers: { Accept: "application/gzip", ...authenticationHeaders(profile) },
    timeoutMs: options.timeoutMs ?? DEFAULT_TIMEOUT_MS,
    maxBytes: options.maxBytes ?? 32 * 1024 * 1024,
  });
}

export function configOrigin(configUrl) {
  return parseHttpUrl(configUrl, "config URL").origin;
}

async function requestAuthenticated(profile, path, serviceLabel, options) {
  const base = parseHttpUrl(profile.base_url, `${serviceLabel} base URL`);
  const url = new URL(path, `${base.toString().replace(/\/$/, "")}/`);
  if (url.origin !== base.origin) {
    throw new CliError("INVALID_API_PATH", `${serviceLabel} request path escaped the configured origin`);
  }
  const headers = {
    Accept: "application/json",
    ...authenticationHeaders(profile),
  };
  let body;
  if (options.body !== undefined) {
    headers["Content-Type"] = "application/json";
    body = JSON.stringify(options.body);
  }
  return requestUrl(url, {
    method: options.method ?? "GET",
    headers,
    body,
    redirect: "error",
    timeoutMs: options.timeoutMs ?? DEFAULT_TIMEOUT_MS,
    maxBytes: options.maxBytes ?? MAX_JSON_BYTES,
  });
}

export function authenticationHeaders(profile) {
  const headers = {
    Authorization: `Bearer ${profile.token}`,
    ...adclawClientHeaders(),
  };
  if (profile.deployment !== "shared_runtime") {
    return headers;
  }
  const openID = process.env.FEISHU_OPEN_ID?.trim() ?? "";
  const unionID = process.env.FEISHU_UNION_ID?.trim() ?? "";
  if (!FEISHU_OPEN_ID_PATTERN.test(openID) || !FEISHU_UNION_ID_PATTERN.test(unionID)) {
    throw new CliError(
      "SHARED_RUNTIME_IDENTITY_REQUIRED",
      "shared AdClaw runtime requires the current Feishu open_id and union_id",
      { exitCode: 3 },
    );
  }
  headers["X-AdClaw-Client-Id"] = profile.client_id;
  headers["X-Feishu-Open-Id"] = openID;
  headers["X-Feishu-Union-Id"] = unionID;
  return headers;
}

async function requestUrl(url, options) {
  let response;
  try {
    response = await fetch(url, {
      method: options.method,
      headers: options.headers,
      body: options.body,
      redirect: options.redirect,
      signal: AbortSignal.timeout(options.timeoutMs),
    });
  } catch (error) {
    const code = error?.name === "TimeoutError" ? "REQUEST_TIMEOUT" : "NETWORK_ERROR";
    throw new CliError(code, `request to ${url.origin} failed`, { cause: error });
  }

  const length = Number(response.headers.get("content-length"));
  if (Number.isFinite(length) && length > options.maxBytes) {
    throw new CliError("RESPONSE_TOO_LARGE", "server response exceeds the CLI safety limit");
  }
  const text = await readBoundedText(response, options.maxBytes);
  let payload = {};
  if (text) {
    try {
      payload = JSON.parse(text);
    } catch (error) {
      throw new CliError("INVALID_SERVER_RESPONSE", "server returned non-JSON content", { cause: error });
    }
  }
  if (!response.ok) {
    const serverError = payload?.error;
    throw new CliError(
      typeof serverError?.code === "string" ? serverError.code : `HTTP_${response.status}`,
      typeof serverError?.message === "string" ? serverError.message : `server returned HTTP ${response.status}`,
      {
        details: {
          status: response.status,
          ...(serverError?.request_id ? { request_id: serverError.request_id } : {}),
        },
      },
    );
  }
  return payload;
}

async function requestBinaryUrl(url, options) {
  let response;
  try {
    response = await fetch(url, {
      method: "GET",
      headers: options.headers,
      redirect: "error",
      signal: AbortSignal.timeout(options.timeoutMs),
    });
  } catch (error) {
    const code = error?.name === "TimeoutError" ? "REQUEST_TIMEOUT" : "NETWORK_ERROR";
    throw new CliError(code, `request to ${url.origin} failed`, { cause: error });
  }

  const length = Number(response.headers.get("content-length"));
  if (Number.isFinite(length) && length > options.maxBytes) {
    throw new CliError("RESPONSE_TOO_LARGE", "server response exceeds the CLI safety limit");
  }
  if (!response.ok) {
    const text = await readBoundedText(response, 64 * 1024);
    let payload = {};
    try {
      payload = text ? JSON.parse(text) : {};
    } catch {
      payload = {};
    }
    const serverError = payload?.error;
    throw new CliError(
      typeof serverError?.code === "string" ? serverError.code : `HTTP_${response.status}`,
      typeof serverError?.message === "string" ? serverError.message : `server returned HTTP ${response.status}`,
      { details: { status: response.status } },
    );
  }
  const contentType = response.headers.get("content-type")?.split(";", 1)[0].trim().toLowerCase();
  if (contentType !== "application/gzip" && contentType !== "application/x-gzip") {
    throw new CliError("INVALID_SERVER_RESPONSE", "server returned an unexpected Skill archive type");
  }
  return readBoundedBuffer(response, options.maxBytes);
}

async function readBoundedText(response, maxBytes) {
  if (!response.body) {
    return "";
  }
  const chunks = [];
  let size = 0;
  for await (const chunk of response.body) {
    size += chunk.byteLength;
    if (size > maxBytes) {
      await response.body.cancel().catch(() => {});
      throw new CliError("RESPONSE_TOO_LARGE", "server response exceeds the CLI safety limit");
    }
    chunks.push(Buffer.from(chunk));
  }
  return Buffer.concat(chunks, size).toString("utf8");
}

async function readBoundedBuffer(response, maxBytes) {
  if (!response.body) {
    throw new CliError("INVALID_SERVER_RESPONSE", "server returned an empty Skill archive");
  }
  const chunks = [];
  let size = 0;
  for await (const chunk of response.body) {
    size += chunk.byteLength;
    if (size > maxBytes) {
      await response.body.cancel().catch(() => {});
      throw new CliError("RESPONSE_TOO_LARGE", "server response exceeds the CLI safety limit");
    }
    chunks.push(Buffer.from(chunk));
  }
  if (size === 0) {
    throw new CliError("INVALID_SERVER_RESPONSE", "server returned an empty Skill archive");
  }
  return Buffer.concat(chunks, size);
}

function parseHttpUrl(value, label) {
  let url;
  try {
    url = new URL(value);
  } catch (error) {
    throw new CliError("INVALID_URL", `${label} is invalid`, { cause: error });
  }
  const allowedInsecureHttp = url.protocol === "http:" && allowsInsecureHttpHost(url.hostname);
  if (
    (url.protocol !== "https:" && !allowedInsecureHttp) ||
    url.username ||
    url.password
  ) {
    throw new CliError(
      "INVALID_URL",
      `${label} must use HTTPS, except for loopback, private IPv4, or an approved internal service`,
    );
  }
  return url;
}
