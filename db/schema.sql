-- EZPZ English phase 2: Cloudflare D1 (SQLite) schema.
-- Apply: npx wrangler d1 execute ezpz --local --file db/schema.sql   (use --remote for the real database)
-- PDPA (REQUIREMENTS §8): store the minimum. A user is only a login identity (email OR LINE user id);
-- no names, phone numbers, addresses or card data. Card/PromptPay details stay with the payment provider.
-- Learning progress stays in the learner's browser (not stored here).

CREATE TABLE IF NOT EXISTS users (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  kind        TEXT NOT NULL CHECK (kind IN ('email', 'line', 'dev')),
  subject     TEXT NOT NULL,             -- lower-cased email, or LINE userId ("U..."), or a dev email
  created_at  INTEGER NOT NULL,          -- unix seconds
  UNIQUE (kind, subject)
);

-- Login sessions. The cookie holds a random id + HMAC; only the SHA-256 of the id is stored.
CREATE TABLE IF NOT EXISTS sessions (
  id_hash     TEXT PRIMARY KEY,
  user_id     INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  created_at  INTEGER NOT NULL,
  expires_at  INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS sessions_user ON sessions(user_id);

-- One-time email magic-link tokens (deleted when used; rows older than expires_at can be purged).
CREATE TABLE IF NOT EXISTS login_tokens (
  token_hash  TEXT PRIMARY KEY,
  email       TEXT NOT NULL,
  expires_at  INTEGER NOT NULL
);

-- What a user may open. course_id = id in config/catalog.json ('all' = every course, e.g. a future bundle pass).
CREATE TABLE IF NOT EXISTS entitlements (
  user_id     INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  course_id   TEXT NOT NULL,
  source      TEXT NOT NULL,             -- 'payment' | 'manual'
  payment_id  TEXT,
  granted_at  INTEGER NOT NULL,
  expires_at  INTEGER,                   -- NULL = lifetime (catalog access_days null)
  PRIMARY KEY (user_id, course_id)
);

-- One row per checkout attempt. amount is in satang (THB x 100).
CREATE TABLE IF NOT EXISTS payments (
  id           TEXT PRIMARY KEY,         -- our random id, sent to the provider as metadata
  user_id      INTEGER NOT NULL REFERENCES users(id),
  course_id    TEXT NOT NULL,
  provider     TEXT NOT NULL,            -- 'dev' | 'omise' | 'stripe'
  provider_ref TEXT,                     -- charge / checkout-session id at the provider
  amount       INTEGER NOT NULL,
  currency     TEXT NOT NULL,
  status       TEXT NOT NULL CHECK (status IN ('pending', 'paid', 'failed', 'refunded')),
  created_at   INTEGER NOT NULL,
  updated_at   INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS payments_user ON payments(user_id);

-- Webhook de-duplication (providers retry). No payload is kept.
CREATE TABLE IF NOT EXISTS webhook_events (
  provider    TEXT NOT NULL,
  event_id    TEXT NOT NULL,
  received_at INTEGER NOT NULL,
  PRIMARY KEY (provider, event_id)
);
