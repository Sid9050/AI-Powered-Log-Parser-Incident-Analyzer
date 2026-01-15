CREATE TABLE incidents (
  id SERIAL PRIMARY KEY,
  fingerprint TEXT UNIQUE,
  error_count INT,
  severity TEXT,
  root_cause TEXT,
  security_risk BOOLEAN,
  ai_report JSONB,
  created_at TIMESTAMP DEFAULT NOW()
);