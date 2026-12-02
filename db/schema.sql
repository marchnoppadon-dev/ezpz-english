-- EZPZ English phase 2: Cloudflare D1 (SQLite) schema.
-- Apply: npx wrangler d1 execute ezpz --local --file db/schema.sql   (use --remote for the real database)
-- PDPA (REQUIREMENTS §8): store the minimum. A user is only a login identity (email OR LINE user id);
-- no names, phone numbers, addresses or card data. Card/PromptPay details stay with the payment provider.
-- Learning progress stays in the learner's browser, except for company members (phase 3 tables at the end).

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
  source      TEXT NOT NULL,             -- 'payment' | 'manual' | 'code'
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

-- ===================== PHASE 3: EZPZ for companies (REQUIREMENTS §12) =====================
-- A company buys seats (payment is arranged by the owner for now: invoice + bank transfer; no checkout code yet).
-- The owner creates the org with POST /api/admin/org (ADMIN_TOKEN). Employees join with the org's join code and
-- consent to what the company sees: level, skill scores, lesson progress, achievements, test dates, tab-leave count.
-- The company never sees answers per question or practice scores.

CREATE TABLE IF NOT EXISTS orgs (
  id                TEXT PRIMARY KEY,         -- random
  name              TEXT NOT NULL,
  seats             INTEGER NOT NULL,
  courses           TEXT NOT NULL DEFAULT '["all"]',  -- JSON list of catalog course ids members may open
  join_code         TEXT NOT NULL UNIQUE,     -- shown to the company admin; rotate with /api/org/settings
  target            TEXT,                     -- company-wide CEFR goal (A2 / B1 / B2 / C1) or NULL
  dept_targets      TEXT NOT NULL DEFAULT '{}',  -- JSON { "Sales": "B2" } overrides per department
  target_due        INTEGER,                  -- unix seconds or NULL
  assess_every_days INTEGER NOT NULL DEFAULT 90,  -- one placement assessment per member per this many days
  created_at        INTEGER NOT NULL,
  expires_at        INTEGER                   -- NULL = open-ended (owner decides with the contract)
);

CREATE TABLE IF NOT EXISTS org_members (
  org_id        TEXT NOT NULL REFERENCES orgs(id) ON DELETE CASCADE,
  user_id       INTEGER NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,  -- one company per login
  role          TEXT NOT NULL CHECK (role IN ('admin', 'member')),
  label         TEXT NOT NULL DEFAULT '',     -- name / employee code the member or HR types (shown to the company)
  department    TEXT NOT NULL DEFAULT '',
  consent_at    INTEGER,                      -- when the member accepted what the company sees (NULL for admins added by the owner)
  retake        INTEGER NOT NULL DEFAULT 0,   -- 1 = HR allowed one extra assessment before the interval ends
  joined_at     INTEGER NOT NULL,
  PRIMARY KEY (org_id, user_id)
);

-- Placement assessments. form = the served items (id + option order); answers stay server-side (never shown to HR).
CREATE TABLE IF NOT EXISTS assessments (
  id            TEXT PRIMARY KEY,
  user_id       INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  org_id        TEXT,
  form          TEXT NOT NULL,
  started_at    INTEGER NOT NULL,
  deadline_at   INTEGER NOT NULL,
  submitted_at  INTEGER,
  status        TEXT NOT NULL CHECK (status IN ('open', 'done', 'expired')),
  leaves        INTEGER NOT NULL DEFAULT 0,   -- times the page lost focus / was hidden during the test
  answers       TEXT,
  result        TEXT                          -- JSON { level, cefr, toeic, skills: { listening: {level, cefr, correct, total}, ... } }
);
CREATE INDEX IF NOT EXISTS assessments_user ON assessments(user_id, started_at);

-- Lesson progress reported by the course page (steps done per lesson). Used for the company dashboard + achievements.
CREATE TABLE IF NOT EXISTS progress (
  user_id     INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  course_id   TEXT NOT NULL,
  lesson_id   TEXT NOT NULL,
  steps       TEXT NOT NULL DEFAULT '{}',
  complete    INTEGER NOT NULL DEFAULT 0,
  updated_at  INTEGER NOT NULL,
  PRIMARY KEY (user_id, course_id, lesson_id)
);

CREATE TABLE IF NOT EXISTS activity_days (
  user_id  INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  day      TEXT NOT NULL,                     -- YYYY-MM-DD, Bangkok time
  PRIMARY KEY (user_id, day)
);

CREATE TABLE IF NOT EXISTS achievements (
  user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  code       TEXT NOT NULL,
  earned_at  INTEGER NOT NULL,
  PRIMARY KEY (user_id, code)
);

-- ===================== Manual sales before a payment provider (owner's choice, 1 Dec 2026) =====================
-- The customer buys through the LINE OA chat; the admin creates a one-time code (POST /api/admin/codes) and sends it;
-- the customer logs in and types it (POST /api/redeem). Only the SHA-256 of a code is stored.
CREATE TABLE IF NOT EXISTS redeem_codes (
  code_hash    TEXT PRIMARY KEY,
  course_id    TEXT NOT NULL,             -- catalog course id or 'all'
  days         INTEGER,                   -- access length once redeemed (NULL = catalog access_days)
  note         TEXT NOT NULL DEFAULT '',  -- e.g. order / chat reference (no personal data)
  created_at   INTEGER NOT NULL,
  expires_at   INTEGER,                   -- code must be used before this (NULL = no limit)
  redeemed_by  INTEGER REFERENCES users(id),
  redeemed_at  INTEGER
);
-- Wrong codes per user (slows guessing: 10 per hour).
CREATE TABLE IF NOT EXISTS redeem_fails (
  user_id  INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  at       INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS redeem_fails_user ON redeem_fails(user_id, at);

-- ===================== Sign-up profile (owner's choice, 1 Dec 2026: Gmail login + short profile) =====================
-- Asked once after the first login. Used to recommend courses and, ONLY with marketing_consent = 1, for marketing
-- (e.g. a Google Ads Customer Match list exported with GET /api/admin/marketing). No name, phone or birth date.
CREATE TABLE IF NOT EXISTS profiles (
  user_id            INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
  goal               TEXT NOT NULL,            -- toeic | uni | gov | kru | abroad | job | speak | basics
  level              TEXT NOT NULL DEFAULT '', -- self-rated: beginner | basic | middle | good | ''
  exam_month         TEXT NOT NULL DEFAULT '', -- YYYY-MM of the target exam, or ''
  heard_from         TEXT NOT NULL DEFAULT '', -- google | facebook | tiktok | line | friend | other | ''
  marketing_consent  INTEGER NOT NULL DEFAULT 0,
  consent_at         INTEGER,                  -- when marketing_consent was last set to 1
  updated_at         INTEGER NOT NULL
);

-- ===================== Orders through the LINE OA chat (owner's choice, 2 Dec 2026) =====================
-- No online payment yet: the member presses "สั่งซื้อทาง LINE" -> an order with a short number is made and LINE opens
-- with that number prefilled; the buyer pays the admin in the chat; the admin approves the order on /admin/
-- (POST /api/admin/orders) and the course opens for that login.
CREATE TABLE IF NOT EXISTS orders (
  ref          TEXT PRIMARY KEY,          -- short number shown to the buyer and the admin, e.g. "K7Q2M9"
  user_id      INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  course_id    TEXT NOT NULL,
  status       TEXT NOT NULL CHECK (status IN ('pending', 'approved', 'cancelled')),
  created_at   INTEGER NOT NULL,
  decided_at   INTEGER,
  days         INTEGER,                   -- access days the admin chose (NULL = catalog access_days)
  note         TEXT NOT NULL DEFAULT ''   -- admin note, e.g. amount / slip time (no personal data)
);
CREATE INDEX IF NOT EXISTS orders_status ON orders(status, created_at);
CREATE INDEX IF NOT EXISTS orders_user ON orders(user_id, status);
