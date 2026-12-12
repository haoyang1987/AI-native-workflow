-- side-topics D1 schema (empty start)
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS clues (
  id TEXT PRIMARY KEY,
  platform TEXT NOT NULL,
  url TEXT NOT NULL,
  canonical_url TEXT NOT NULL,
  content_id TEXT,
  author_key TEXT,
  title TEXT,
  note TEXT,
  verify_status TEXT NOT NULL DEFAULT 'pending', -- pending|ok|unreadable|duplicate
  duplicate_of TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE UNIQUE INDEX IF NOT EXISTS idx_clues_canonical ON clues(canonical_url);
CREATE INDEX IF NOT EXISTS idx_clues_platform_created ON clues(platform, created_at);

CREATE TABLE IF NOT EXISTS topics (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  reader_question TEXT,
  angle TEXT,
  summary TEXT,
  track TEXT,
  platform_mix TEXT, -- JSON array
  featured INTEGER NOT NULL DEFAULT 0,
  gaps TEXT, -- JSON array of missing fields
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_topics_featured ON topics(featured, updated_at);

CREATE TABLE IF NOT EXISTS topic_clues (
  topic_id TEXT NOT NULL,
  clue_id TEXT NOT NULL,
  role TEXT NOT NULL DEFAULT 'evidence', -- evidence|repost|seed
  PRIMARY KEY (topic_id, clue_id),
  FOREIGN KEY (topic_id) REFERENCES topics(id) ON DELETE CASCADE,
  FOREIGN KEY (clue_id) REFERENCES clues(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS observations (
  id TEXT PRIMARY KEY,
  topic_id TEXT NOT NULL,
  clue_id TEXT,
  observed_at TEXT NOT NULL,
  author_key TEXT,
  is_original INTEGER NOT NULL DEFAULT 1,
  interaction_delta INTEGER,
  window_tag TEXT, -- e.g. 48h|7d|raw
  meta_json TEXT,
  FOREIGN KEY (topic_id) REFERENCES topics(id) ON DELETE CASCADE,
  FOREIGN KEY (clue_id) REFERENCES clues(id) ON DELETE SET NULL
);
CREATE INDEX IF NOT EXISTS idx_obs_topic_time ON observations(topic_id, observed_at);
CREATE INDEX IF NOT EXISTS idx_obs_window ON observations(window_tag, observed_at);

CREATE TABLE IF NOT EXISTS issue_versions (
  id TEXT PRIMARY KEY,
  issue_date TEXT NOT NULL, -- YYYY-MM-DD Asia/Shanghai
  version INTEGER NOT NULL,
  layout_json TEXT NOT NULL, -- frozen edition payload
  frozen_at TEXT NOT NULL,
  UNIQUE(issue_date, version)
);
CREATE INDEX IF NOT EXISTS idx_issues_date ON issue_versions(issue_date);

CREATE TABLE IF NOT EXISTS feedback (
  id TEXT PRIMARY KEY, -- topic_id or issue item id
  target_type TEXT NOT NULL DEFAULT 'topic', -- topic|issue_item
  choice TEXT NOT NULL, -- agree|disagree|pivot|used
  note TEXT,
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS saved (
  id TEXT PRIMARY KEY, -- topic_id
  saved INTEGER NOT NULL DEFAULT 1,
  note TEXT,
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS sources (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  platform TEXT,
  url TEXT,
  enabled INTEGER NOT NULL DEFAULT 1,
  config_json TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS audit_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  at TEXT NOT NULL,
  action TEXT NOT NULL,
  detail TEXT
);

CREATE TABLE IF NOT EXISTS cron_heartbeat (
  id INTEGER PRIMARY KEY CHECK (id = 1),
  last_run_at TEXT,
  last_status TEXT,
  note TEXT
);
INSERT OR IGNORE INTO cron_heartbeat (id, last_run_at, last_status, note)
VALUES (1, NULL, 'never', 'cron stub');
