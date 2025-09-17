CREATE TABLE IF NOT EXISTS posts (
  id BIGSERIAL PRIMARY KEY,
  source VARCHAR(32) NOT NULL,
  url TEXT,
  author TEXT,
  title TEXT,
  content TEXT NOT NULL,
  lang VARCHAR(8) DEFAULT 'fa',
  published_at TIMESTAMP NULL,
  inserted_at TIMESTAMP DEFAULT NOW(),
  UNIQUE (source, url)
);

CREATE TABLE IF NOT EXISTS sentiments (
  id BIGSERIAL PRIMARY KEY,
  post_id BIGINT REFERENCES posts(id) ON DELETE CASCADE,
  score REAL NOT NULL,
  confidence REAL NOT NULL,
  model_name TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS signals (
  id BIGSERIAL PRIMARY KEY,
  topic TEXT NOT NULL,
  recommendation TEXT NOT NULL,
  strength REAL NOT NULL,
  reason JSONB,
  created_at TIMESTAMP DEFAULT NOW()
);
