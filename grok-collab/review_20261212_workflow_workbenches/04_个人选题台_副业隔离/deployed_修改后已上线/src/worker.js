/**
 * side-topics Worker: static assets + personal topic desk APIs over D1.
 */
const JSON_HEADERS = {
  "content-type": "application/json; charset=utf-8",
  "cache-control": "no-store",
};

function json(data, status = 200, extra = {}) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { ...JSON_HEADERS, ...extra },
  });
}

function bad(message, status = 400, extra = {}) {
  return json({ ok: false, error: message, ...extra }, status);
}

function nowISO() {
  return new Date().toISOString();
}

function shanghaiDate(d = new Date()) {
  return new Intl.DateTimeFormat("en-CA", {
    timeZone: "Asia/Shanghai",
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
  }).format(d);
}

function id(prefix) {
  const rand = crypto.randomUUID().replace(/-/g, "").slice(0, 16);
  return `${prefix}_${rand}`;
}

const XHS_SHARE_PARAMS = new Set([
  "xsec_token", "xsec_source", "xhsshare", "appuid", "apptime", "share_id",
  "share_from_user_hidden", "share_channel", "app_platform", "app_version",
  "shareredid", "share_source", "author_share", "share_user_id",
]);

function isXhsHost(host) {
  return ["xiaohongshu.com", "rednote.com", "xhslink.com"].some(
    (domain) => host === domain || host.endsWith("." + domain)
  );
}

function normalizeUrl(raw) {
  const u = new URL(String(raw).trim());
  if (u.protocol !== "https:" && u.protocol !== "http:") throw new Error("unsupported URL protocol");
  u.hash = "";
  const xhs = isXhsHost(u.hostname);
  for (const key of [...u.searchParams.keys()]) {
    const lower = key.toLowerCase();
    if (lower.startsWith("utm_") || lower === "share_token" || (xhs && XHS_SHARE_PARAMS.has(lower))) {
      u.searchParams.delete(key);
    }
  }
  if (u.pathname !== "/" && u.pathname.endsWith("/") && (xhs || !u.search)) {
    u.pathname = u.pathname.slice(0, -1);
  }
  if (xhs) u.searchParams.sort();
  else u.search = u.searchParams.toString(); // Preserve the original URLSearchParams encoding for existing keys.
  return u.href;
}

function guessPlatform(url, platform) {
  if (platform && String(platform).trim()) return String(platform).trim().toLowerCase();
  const host = new URL(url).hostname.replace(/^www\./, "");
  if (isXhsHost(host)) return "xiaohongshu";
  if (host.includes("bilibili") || host === "b23.tv") return "bilibili";
  if (host.includes("youtube") || host === "youtu.be") return "youtube";
  if (host.includes("douyin") || host.includes("tiktok")) return "douyin";
  if (host.includes("weibo")) return "weibo";
  if (host.includes("zhihu")) return "zhihu";
  return host.split(".")[0] || "web";
}

function contentIdFromUrl(url, platform) {
  try {
    const u = new URL(url);
    if (platform === "xiaohongshu" && ["http:", "https:"].includes(u.protocol) &&
        isXhsHost(u.hostname) && !/(^|\.)xhslink\.com$/.test(u.hostname)) {
      const m = u.pathname.match(/^\/(?:explore|discovery\/item)\/([a-zA-Z0-9]+)\/?$/);
      return m ? m[1] : null;
    }
    if (platform === "youtube") {
      return u.searchParams.get("v") || (u.hostname === "youtu.be" ? u.pathname.slice(1) : null);
    }
  } catch {
    /* ignore */
  }
  return null;
}

async function readJson(request) {
  try {
    return await request.json();
  } catch {
    return null;
  }
}

async function audit(env, action, detail) {
  await env.DB.prepare("INSERT INTO audit_log (at, action, detail) VALUES (?, ?, ?)").bind(nowISO(), action, detail || null).run();
}

async function findExistingClue(db, canonical, contentId) {
  const fields = "id, verify_status, duplicate_of, canonical_url";
  const direct = await db.prepare(`SELECT ${fields} FROM clues WHERE canonical_url = ?`).bind(canonical).first();
  const url = new URL(canonical);
  if (direct || !isXhsHost(url.hostname)) return direct;

  // Older rows can retain share parameters. Use the exact path to find candidates,
  // then normalize each candidate so different short-link codes and search pages stay distinct.
  url.search = "";
  const path = url.href;
  const legacy = await db.prepare(
    `SELECT ${fields} FROM clues
     WHERE (platform = 'xiaohongshu' AND content_id = ?)
        OR instr(canonical_url, ?) = 1 OR instr(canonical_url, ?) = 1`
  ).bind(contentId, path + "?", path + "/?").all();
  return legacy.results.find((row) => {
    if (contentId && contentIdFromUrl(row.canonical_url, "xiaohongshu") === contentId) return true;
    if (!row.canonical_url.startsWith(path + "?") && !row.canonical_url.startsWith(path + "/?")) return false;
    const oldUrl = normalizeUrl(row.canonical_url);
    return oldUrl === canonical;
  });
}

async function duplicateIntake(env, existing) {
  await audit(env, "intake.duplicate", existing.id);
  return json({
    ok: true,
    clue_id: existing.id,
    duplicate: true,
    duplicate_of: existing.duplicate_of || existing.id,
    verify_status: existing.verify_status,
  });
}

async function handleIntake(request, env) {
  const body = await readJson(request);
  if (!body || !body.url) return bad("url required");
  let canonical;
  try {
    canonical = normalizeUrl(body.url);
  } catch {
    return bad("请输入完整的 http 或 https 链接");
  }
  const platform = guessPlatform(canonical, body.platform);
  const contentId = contentIdFromUrl(canonical, platform);
  const note = body.note ? String(body.note).slice(0, 2000) : null;
  const title = body.title ? String(body.title).slice(0, 500) : null;
  const authorKey = body.author_key ? String(body.author_key).slice(0, 200) : null;
  const ts = nowISO();

  const existing = await findExistingClue(env.DB, canonical, contentId);
  if (existing) return duplicateIntake(env, existing);

  // A note can have both /explore/ and /discovery/item/ links. The primary key
  // also serializes simultaneous imports of those aliases, without a schema change.
  const clueId = platform === "xiaohongshu" && contentId ? "clue_xhs_" + contentId : id("clue");
  const verifyStatus = "pending";
  const clue = env.DB.prepare(
    `INSERT INTO clues (id, platform, url, canonical_url, content_id, author_key, title, note, verify_status, duplicate_of, created_at, updated_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, ?, ?)`
  )
    .bind(clueId, platform, String(body.url).trim(), canonical, contentId, authorKey, title, note, verifyStatus, ts, ts);

  // Seed a topic shell so the feed can surface manual intakes without a pipeline yet.
  const topicId = id("topic");
  const topicTitle = title || `手动投喂 · ${platform}`;
  const topic = env.DB.prepare(
    `INSERT INTO topics (id, title, reader_question, angle, summary, track, platform_mix, featured, gaps, created_at, updated_at)
     VALUES (?, ?, ?, NULL, ?, NULL, ?, 0, ?, ?, ?)`
  )
    .bind(
      topicId,
      topicTitle,
      note || null,
      note ? `来自手动投喂：${note}` : "手动投喂线索，待核验与归组。",
      JSON.stringify([platform]),
      JSON.stringify(["pending_verify", "single_clue"]),
      ts,
      ts
    );
  const relation = env.DB.prepare(`INSERT INTO topic_clues (topic_id, clue_id, role) VALUES (?, ?, 'seed')`).bind(topicId, clueId);
  const observation = env.DB.prepare(
    `INSERT INTO observations (id, topic_id, clue_id, observed_at, author_key, is_original, interaction_delta, window_tag, meta_json)
     VALUES (?, ?, ?, ?, ?, 1, NULL, 'raw', ?)`
  )
    .bind(id("obs"), topicId, clueId, ts, authorKey, JSON.stringify({ source: "intake" }));

  const entry = env.DB.prepare("INSERT INTO audit_log (at, action, detail) VALUES (?, 'intake.create', ?)")
    .bind(ts, `${clueId} -> ${topicId}`);
  try {
    await env.DB.batch([clue, topic, relation, observation, entry]);
  } catch (error) {
    // A concurrent intake may already have committed the same URL or note ID.
    const duplicate = await findExistingClue(env.DB, canonical, contentId);
    if (duplicate) return duplicateIntake(env, duplicate);
    throw error;
  }
  return json({
    ok: true,
    clue_id: clueId,
    topic_id: topicId,
    duplicate: false,
    duplicate_of: null,
    verify_status: verifyStatus,
  }, 201);
}

async function handleFeed(url, env) {
  const featured = url.searchParams.get("featured");
  const track = url.searchParams.get("track");
  const platform = url.searchParams.get("platform");
  const cursor = url.searchParams.get("cursor");
  const limit = Math.min(Number(url.searchParams.get("limit") || 30), 100);

  let sql = `SELECT t.*,
      (SELECT COUNT(DISTINCT o.author_key) FROM observations o WHERE o.topic_id = t.id AND o.is_original = 1 AND o.author_key IS NOT NULL) AS author_count,
      (SELECT c.platform FROM topic_clues tc JOIN clues c ON c.id = tc.clue_id WHERE tc.topic_id = t.id ORDER BY c.created_at LIMIT 1) AS primary_platform,
      (SELECT c.url FROM topic_clues tc JOIN clues c ON c.id = tc.clue_id WHERE tc.topic_id = t.id ORDER BY c.created_at LIMIT 1) AS primary_url,
      (SELECT f.choice FROM feedback f WHERE f.id = t.id) AS feedback_choice,
      (SELECT s.saved FROM saved s WHERE s.id = t.id) AS saved_flag
    FROM topics t WHERE 1=1`;
  const binds = [];
  if (featured === "1") {
    sql += " AND t.featured = 1";
  } else if (featured === "prefer") {
    sql += " AND (t.featured = 1 OR NOT EXISTS (SELECT 1 FROM topics WHERE featured = 1))";
  }
  if (track) {
    sql += " AND t.track = ?";
    binds.push(track);
  }
  if (url.searchParams.get("saved") === "1") {
    sql += " AND EXISTS (SELECT 1 FROM saved s WHERE s.id = t.id AND s.saved = 1)";
  }
  if (platform) {
    sql += " AND t.platform_mix LIKE ?";
    binds.push(`%${platform}%`);
  }
  if (cursor) {
    sql += " AND t.updated_at < ?";
    binds.push(cursor);
  }
  sql += " ORDER BY t.updated_at DESC LIMIT ?";
  binds.push(limit);

  const rows = await env.DB.prepare(sql).bind(...binds).all();
  const items = (rows.results || []).map((r) => ({
    id: r.id,
    title: r.title,
    reader_question: r.reader_question,
    angle: r.angle,
    summary: r.summary,
    track: r.track,
    platform_mix: safeParse(r.platform_mix, []),
    featured: !!r.featured,
    gaps: safeParse(r.gaps, []),
    author_count: r.author_count || 0,
    primary_platform: r.primary_platform,
    primary_url: r.primary_url,
    feedback: r.feedback_choice || null,
    saved: !!r.saved_flag,
    created_at: r.created_at,
    updated_at: r.updated_at,
  }));
  const next = items.length === limit ? items[items.length - 1].updated_at : null;
  return json({ ok: true, items, next_cursor: next });
}

async function handleTopic(idParam, env) {
  const t = await env.DB.prepare("SELECT * FROM topics WHERE id = ?").bind(idParam).first();
  if (!t) return bad("topic not found", 404);
  const clues = await env.DB.prepare(
    `SELECT c.*, tc.role FROM topic_clues tc JOIN clues c ON c.id = tc.clue_id WHERE tc.topic_id = ? ORDER BY c.created_at`
  )
    .bind(idParam)
    .all();
  const obs = await env.DB.prepare(`SELECT * FROM observations WHERE topic_id = ? ORDER BY observed_at DESC LIMIT 100`)
    .bind(idParam)
    .all();
  const fb = await env.DB.prepare("SELECT * FROM feedback WHERE id = ?").bind(idParam).first();
  const saved = await env.DB.prepare("SELECT * FROM saved WHERE id = ?").bind(idParam).first();
  return json({
    ok: true,
    topic: {
      id: t.id,
      title: t.title,
      reader_question: t.reader_question,
      angle: t.angle,
      summary: t.summary,
      track: t.track,
      platform_mix: safeParse(t.platform_mix, []),
      featured: !!t.featured,
      gaps: safeParse(t.gaps, []),
      created_at: t.created_at,
      updated_at: t.updated_at,
      feedback: fb ? fb.choice : null,
      saved: saved ? !!saved.saved : false,
      clues: clues.results || [],
      observations: obs.results || [],
    },
  });
}

function safeParse(s, fallback) {
  if (!s) return fallback;
  try {
    return JSON.parse(s);
  } catch {
    return fallback;
  }
}

async function handleTrends(url, env) {
  const window = url.searchParams.get("window") === "7d" ? "7d" : "48h";
  const hours = window === "7d" ? 24 * 7 : 48;
  const endMs = Date.now();
  const spanMs = hours * 3600 * 1000;
  const start = new Date(endMs - spanMs).toISOString();
  const mid = new Date(endMs - spanMs / 2).toISOString();
  const end = new Date(endMs).toISOString();
  const track = url.searchParams.get("track") || null;

  // Normalize offset timestamps to UTC before applying the half-open window.
  const rows = await env.DB.prepare(
    `WITH observations_utc AS (
      SELECT topic_id, NULLIF(TRIM(author_key), '') AS author_key,
             is_original, interaction_delta,
             strftime('%Y-%m-%dT%H:%M:%fZ', observed_at) AS observed_utc
      FROM observations
    ), in_window AS (
      SELECT *, MIN(CASE WHEN is_original = 1 THEN observed_utc END)
                OVER (PARTITION BY topic_id, author_key) AS first_original
      FROM observations_utc
      WHERE observed_utc >= ? AND observed_utc < ?
    )
    SELECT t.id, t.title, t.reader_question, t.angle, t.summary, t.track, t.gaps, t.updated_at,
      COUNT(DISTINCT CASE WHEN o.first_original IS NOT NULL THEN o.author_key END) AS authors_full,
      COUNT(DISTINCT CASE WHEN o.first_original >= ? THEN o.author_key END) AS authors_half,
      MAX(o.observed_utc) AS latest_obs,
      COALESCE(SUM(o.interaction_delta), 0) AS interaction_sum,
      MAX(o.interaction_delta IS NULL) AS missing_interaction
    FROM in_window o JOIN topics t ON t.id = o.topic_id
    WHERE (? IS NULL OR t.track = ?)
    GROUP BY t.id
    ORDER BY authors_full DESC, authors_half DESC, interaction_sum DESC, latest_obs DESC, t.id
    LIMIT 50`
  )
    .bind(start, end, mid, track, track)
    .all();

  const items = (rows.results || [])
    .map((r, idx) => ({
      rank: idx + 1,
      id: r.id,
      title: r.title,
      reader_question: r.reader_question,
      angle: r.angle,
      summary: r.summary,
      track: r.track,
      gaps: safeParse(r.gaps, []),
      window,
      authors_full: r.authors_full || 0,
      authors_half: r.authors_half || 0,
      interaction_sum: r.interaction_sum || 0,
      missing_interaction: (r.missing_interaction || 0) > 0,
      latest_obs: r.latest_obs,
      updated_at: r.updated_at,
    }));

  return json({ ok: true, window, sort: ["authors_full", "authors_half", "interaction_sum", "latest_obs"], items });
}

async function handleIssue(date, env) {
  const d = date || shanghaiDate();
  if (!/^\d{4}-\d{2}-\d{2}$/.test(d)) return bad("date must be YYYY-MM-DD");
  const row = await env.DB.prepare(
    `SELECT * FROM issue_versions WHERE issue_date = ? ORDER BY version DESC LIMIT 1`
  )
    .bind(d)
    .first();
  if (!row) {
    return json({ ok: true, issue_date: d, empty: true, version: null, layout: null });
  }
  return json({
    ok: true,
    issue_date: d,
    empty: false,
    version: row.version,
    version_id: row.id,
    frozen_at: row.frozen_at,
    layout: safeParse(row.layout_json, null),
  });
}

const FEEDBACK_CHOICES = {
  "理解一致": "agree",
  "不一致": "disagree",
  "换方向": "pivot",
  "已用过": "used",
  agree: "agree",
  disagree: "disagree",
  pivot: "pivot",
  used: "used",
};

async function handleFeedback(idParam, request, env) {
  const body = await readJson(request);
  if (!body || body.choice == null) return bad("choice required");
  const choice = FEEDBACK_CHOICES[String(body.choice)];
  if (!choice) return bad("choice must be 理解一致/不一致/换方向/已用过");
  const ts = nowISO();
  await env.DB.prepare(
    `INSERT INTO feedback (id, target_type, choice, note, updated_at)
     VALUES (?, ?, ?, ?, ?)
     ON CONFLICT(id) DO UPDATE SET choice = excluded.choice, note = excluded.note, updated_at = excluded.updated_at`
  )
    .bind(idParam, body.target_type || "topic", choice, body.note ? String(body.note).slice(0, 1000) : null, ts)
    .run();
  await audit(env, "feedback.set", `${idParam}=${choice}`);
  return json({ ok: true, id: idParam, choice });
}

async function handleSaved(idParam, request, env) {
  const body = await readJson(request);
  const saved = body && "saved" in body ? (body.saved ? 1 : 0) : 1;
  const ts = nowISO();
  await env.DB.prepare(
    `INSERT INTO saved (id, saved, note, updated_at) VALUES (?, ?, ?, ?)
     ON CONFLICT(id) DO UPDATE SET saved = excluded.saved, note = excluded.note, updated_at = excluded.updated_at`
  )
    .bind(idParam, saved, body && body.note ? String(body.note).slice(0, 1000) : null, ts)
    .run();
  await audit(env, "saved.set", `${idParam}=${saved}`);
  return json({ ok: true, id: idParam, saved: !!saved });
}

async function handleSources(env) {
  const rows = await env.DB.prepare("SELECT * FROM sources ORDER BY updated_at DESC").all();
  const hb = await env.DB.prepare("SELECT * FROM cron_heartbeat WHERE id = 1").first();
  return json({ ok: true, sources: rows.results || [], cron: hb || null });
}

async function handleHealth(env) {
  let dbOk = false;
  let clueCount = 0;
  try {
    const row = await env.DB.prepare("SELECT COUNT(*) AS n FROM clues").first();
    clueCount = row?.n || 0;
    dbOk = true;
  } catch (e) {
    return json({ ok: false, service: "side-topics", db: false, error: String(e) }, 503);
  }
  return json({ ok: true, service: "side-topics", db: dbOk, clues: clueCount, time: nowISO(), shanghai_date: shanghaiDate() });
}

async function handleCron(env) {
  const ts = nowISO();
  await env.DB.prepare(
    `UPDATE cron_heartbeat SET last_run_at = ?, last_status = ?, note = ? WHERE id = 1`
  )
    .bind(ts, "ok", "heartbeat only; no external scrape in v1")
    .run();
  await audit(env, "cron.heartbeat", ts);
  return { ok: true, at: ts };
}

async function route(request, env, ctx) {
  const url = new URL(request.url);
  const path = url.pathname.replace(/\/+$/, "") || "/";
  const method = request.method.toUpperCase();

  if (!env.DB) return bad("D1 binding missing", 503);

  if (method === "GET" && path === "/api/health") return handleHealth(env);
  if (method === "POST" && path === "/intake") return handleIntake(request, env);
  if (method === "POST" && path === "/api/intake") return handleIntake(request, env);
  if (method === "GET" && path === "/feed") return handleFeed(url, env);
  if (method === "GET" && path === "/api/feed") return handleFeed(url, env);
  if (method === "GET" && path.startsWith("/topics/")) return handleTopic(path.slice("/topics/".length), env);
  if (method === "GET" && path.startsWith("/api/topics/")) return handleTopic(path.slice("/api/topics/".length), env);
  if (method === "GET" && path === "/trends") return handleTrends(url, env);
  if (method === "GET" && path === "/api/trends") return handleTrends(url, env);
  if (method === "GET" && path.startsWith("/issues/")) return handleIssue(path.slice("/issues/".length), env);
  if (method === "GET" && path.startsWith("/api/issues/")) return handleIssue(path.slice("/api/issues/".length), env);
  if (method === "PUT" && path.startsWith("/feedback/")) return handleFeedback(path.slice("/feedback/".length), request, env);
  if (method === "PUT" && path.startsWith("/api/feedback/")) return handleFeedback(path.slice("/api/feedback/".length), request, env);
  if (method === "PUT" && path.startsWith("/saved/")) return handleSaved(path.slice("/saved/".length), request, env);
  if (method === "PUT" && path.startsWith("/api/saved/")) return handleSaved(path.slice("/api/saved/".length), request, env);
  if (method === "GET" && (path === "/sources" || path === "/api/sources")) return handleSources(env);

  // Static assets via Assets binding when present
  if (env.ASSETS) {
    return env.ASSETS.fetch(request);
  }
  return bad("not found", 404);
}

// Trust only the issuer and app audience obtained by the deployment preflight.
// The request never selects the public-key endpoint.
let accessKeySet;
async function accessKey(issuer, kid) {
  const age = accessKeySet?.issuer === issuer ? Date.now() - accessKeySet.loaded : Infinity;
  let key = accessKeySet?.keys.find((k) => k.kid === kid);
  if (age >= 300_000 || (!key && age >= 30_000)) {
    const response = await fetch(issuer + "/cdn-cgi/access/certs", { redirect: "error" });
    if (!response.ok) throw new Error("Access signing keys unavailable");
    const { keys } = await response.json();
    if (!Array.isArray(keys)) throw new Error("Invalid Access signing keys");
    accessKeySet = { issuer, loaded: Date.now(), keys };
    key = keys.find((k) => k.kid === kid);
  }
  if (!key || key.kty !== "RSA" || (key.use && key.use !== "sig") || (key.alg && key.alg !== "RS256")) return null;
  return crypto.subtle.importKey("jwk", key, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
}

function jwtPart(value) {
  if (!/^[A-Za-z0-9_-]+$/.test(value)) throw new Error("Invalid token encoding");
  return Uint8Array.from(atob(value.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
}

async function requireAccess(request, env) {
  const team = String(env.CF_ACCESS_TEAM_DOMAIN || "").replace(/^https:\/\//, "").replace(/\/$/, "");
  const email = env.CF_ACCESS_EMAIL?.trim().toLowerCase();
  if (!/^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.cloudflareaccess\.com$/.test(team) || !env.CF_ACCESS_AUD || !email) {
    return bad("登录校验配置不完整", 503);
  }
  const issuer = "https://" + team;
  const token = request.headers.get("Cf-Access-Jwt-Assertion");
  const denied = () => bad("需要有效的个人登录凭证", 401);
  if (!token || token.length > 16384) return denied();
  let header, payload, signature, signed;
  try {
    const parts = token.split(".");
    if (parts.length !== 3) return denied();
    const decoder = new TextDecoder("utf-8", { fatal: true });
    header = JSON.parse(decoder.decode(jwtPart(parts[0])));
    payload = JSON.parse(decoder.decode(jwtPart(parts[1])));
    signature = jwtPart(parts[2]);
    signed = new TextEncoder().encode(parts[0] + "." + parts[1]);
  } catch {
    return denied();
  }
  const now = Date.now() / 1000;
  const aud = payload?.aud;
  if (header?.alg !== "RS256" || typeof header.kid !== "string" || !header.kid ||
      payload?.iss !== issuer || !(Array.isArray(aud) ? aud.includes(env.CF_ACCESS_AUD) : aud === env.CF_ACCESS_AUD) ||
      typeof payload.email !== "string" || payload.email.toLowerCase() !== email ||
      !Number.isFinite(payload.exp) || payload.exp <= now ||
      (payload.nbf !== undefined && (!Number.isFinite(payload.nbf) || payload.nbf > now))) return denied();

  let key;
  try {
    key = await accessKey(issuer, header.kid);
  } catch {
    return bad("登录验签服务暂不可用", 503);
  }
  if (!key || !await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, signature, signed)) return denied();
  return null;
}

export default {
  async fetch(request, env, ctx) {
    try {
      const rejection = await requireAccess(request, env);
      if (rejection) return rejection;
      if (request.method === "OPTIONS") {
        return new Response(null, {
          status: 204,
          headers: {
            "access-control-allow-methods": "GET,POST,PUT,OPTIONS",
            "access-control-allow-headers": "content-type",
            "access-control-max-age": "86400",
          },
        });
      }
      return await route(request, env, ctx);
    } catch (e) {
      return json({ ok: false, error: String(e && e.message ? e.message : e) }, 500);
    }
  },
  async scheduled(event, env, ctx) {
    ctx.waitUntil(handleCron(env));
  },
};
