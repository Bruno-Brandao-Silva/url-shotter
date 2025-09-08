-- SQLite schema for a simple URL shortener

CREATE TABLE urls (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    short_code TEXT UNIQUE NOT NULL,
    original_url TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    visit_count INTEGER DEFAULT 0
);

-- Optional: index for faster lookup by short_code
CREATE INDEX idx_short_code ON urls(short_code);