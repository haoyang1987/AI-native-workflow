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

function normalizeUrl(raw) {
  const u = new URL(String(raw).trim());
  u.hash = "";
  // strip common tracking params
  ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term", "share_token"].forEach((k) =>
    u.searchParams.delete(k)
  );
  let href = u.toString();
  if (href.endsWith("/") && u.pathname !== "/") href = href.slice(0, -1);
  return href;
}

function guessPlatform(url, platform) {
  if (platform && String(platform).trim()) return String(platform).trim().toLowerCase();
  const host = new URL(url).hostname.replace(/^www\./, "");
  if (host.includes("xiaohongshu") || host === "xhslink.com") return "xiaohongshu";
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
    if (platform === "xiaohongshu") {
      const m = u.pathname.match(/\/explore\/([a-zA-Z0-9]+)/) || u.pathname.match(/\/discovery\/item\/([a-zA-Z0-9]+)/);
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

async function handleIntake(request, env) {
  const body = await readJson(request);
  if (!body || !body.url) return bad("url required");
  let canonical;
  try {
    canonical = normalizeUrl(body.url);
  } catch {
    return bad("invalid url");
  }
  const platform = guessPlatform(canonical, body.platform);
  const contentId = contentIdFromUrl(canonical, platform);
  const note = body.note ? String(body.note).slice(0, 2000) : null;
  const title = body.title ? String(body.title).slice(0, 500) : null;
  const authorKey = body.author_key ? String(body.author_key).slice(0, 200) : null;
  const ts = nowISO();

  const existing = await env.DB.prepare("SELECT id, verify_status, duplicate_of FROM clues WHERE canonical_url = ?")
    .bind(canonical)
    .first();
  if (existing) {
    await audit(env, "intake.duplicate", existing.id);
    return json({
      ok: true,
      clue_id: existing.id,
      duplicate: true,
      duplicate_of: existing.duplicate_of || existing.id,
      verify_status: existing.verify_status,
    });
  }

  const clueId = id("clue");
  const verifyStatus = "pending";
  await env.DB.prepare(
    `INSERT INTO clues (id, platform, url, canonical_url, content_id, author_key, title, note, verify_status, duplicate_of, created_at, updated_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, ?, ?)`
  )
    .bind(clueId, platform, String(body.url).trim(), canonical, contentId, authorKey, title, note, verifyStatus, ts, ts)
    .run();

  // Seed a topic shell so the feed can surface manual intakes without a pipeline yet.
  const topicId = id("topic");
  const topicTitle = title || `手动投喂 · ${platform}`;
  await env.DB.prepare(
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
    )
    .run();
  await env.DB.prepare(`INSERT INTO topic_clues (topic_id, clue_id, role) VALUES (?, ?, 'seed')`).bind(topicId, clueId).run();
  await env.DB.prepare(
    `INSERT INTO observations (id, topic_id, clue_id, observed_at, author_key, is_original, interaction_delta, window_tag, meta_json)
     VALUES (?, ?, ?, ?, ?, 1, NULL, 'raw', ?)`
  )
    .bind(id("obs"), topicId, clueId, ts, authorKey, JSON.stringify({ source: "intake" }))
    .run();

  await audit(env, "intake.create", `${clueId} -> ${topicId}`);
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

function windowStart(hours) {
  return new Date(Date.now() - hours * 3600 * 1000).toISOString();
}

async function handleTrends(url, env) {
  const window = url.searchParams.get("window") === "7d" ? "7d" : "48h";
  const hours = window === "7d" ? 24 * 7 : 48;
  const halfHours = hours / 2;
  const start = windowStart(hours);
  const mid = windowStart(halfHours);

  // Rank by distinct original authors in window, then by authors first seen in second half.
  const rows = await env.DB.prepare(
    `SELECT t.id, t.title, t.reader_question, t.angle, t.summary, t.gaps, t.updated_at,
      COUNT(DISTINCT CASE WHEN o.is_original = 1 AND o.author_key IS NOT NULL AND o.observed_at >= ? THEN o.author_key END) AS authors_full,
      COUNT(DISTINCT CASE WHEN o.is_original = 1 AND o.author_key IS NOT NULL AND o.observed_at >= ? THEN o.author_key END) AS authors_half,
      MAX(o.observed_at) AS latest_obs,
      SUM(CASE WHEN o.interaction_delta IS NOT NULL THEN o.interaction_delta ELSE 0 END) AS interaction_sum,
      SUM(CASE WHEN o.interaction_delta IS NULL THEN 1 ELSE 0 END) AS missing_interaction
    FROM topics t
    LEFT JOIN observations o ON o.topic_id = t.id
    GROUP BY t.id
    HAVING authors_full > 0 OR latest_obs IS NOT NULL
    ORDER BY authors_full DESC, authors_half DESC, interaction_sum DESC, latest_obs DESC
    LIMIT 50`
  )
    .bind(start, mid)
    .all();

  const items = (rows.results || [])
    .filter((r) => (r.authors_full || 0) > 0 || r.latest_obs)
    .map((r, idx) => ({
      rank: idx + 1,
      id: r.id,
      title: r.title,
      reader_question: r.reader_question,
      angle: r.angle,
      summary: r.summary,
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

export default {
  async fetch(request, env, ctx) {
    try {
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
