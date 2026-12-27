-- SYNAPSE 4 database schema (SQLite)
-- চালাতে:  sqlite3 synapse4.db < database.sql
-- একাধিকবার চালালেও আগের ডেটা মুছবে না।

-- Admin অ্যাকাউন্ট (python main.py --create-admin)
CREATE TABLE IF NOT EXISTS admins (
    email        TEXT PRIMARY KEY,   -- INSERT OR REPLACE এর জন্য unique হওয়া দরকার
    pw_hash      TEXT NOT NULL,
    totp_secret  TEXT NOT NULL
);

-- প্রতিটি brain-এর নিয়ম
CREATE TABLE IF NOT EXISTS memories (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    brain  TEXT NOT NULL CHECK (brain IN ('jarvis', 'cognitive', 'executor', 'empathy')),
    rule   TEXT NOT NULL CHECK (length(rule) <= 300)
);
CREATE INDEX IF NOT EXISTS idx_memories_brain ON memories (brain, id);

-- ঝুঁকিপূর্ণ কাজের অনুমোদন তালিকা
CREATE TABLE IF NOT EXISTS approvals (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    action  TEXT NOT NULL,
    status  TEXT NOT NULL DEFAULT 'pending'
            CHECK (status IN ('pending', 'approved', 'rejected'))
);

-- Admin-এর কাজের লগ; at = Unix সময় (সেকেন্ড)
CREATE TABLE IF NOT EXISTS audit (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    at     INTEGER NOT NULL DEFAULT (CAST(strftime('%s', 'now') AS INTEGER)),
    event  TEXT NOT NULL
);
