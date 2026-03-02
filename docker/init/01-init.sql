CREATE TABLE IF NOT EXISTS hosts (
    hostid VARCHAR(32) PRIMARY KEY,
    host VARCHAR(255) NOT NULL,
    last_sent_value INTEGER,
    status VARCHAR(16) NOT NULL CHECK (status IN ('enabled','disabled')),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_hosts_status ON hosts(status);

CREATE TABLE IF NOT EXISTS sync_control (
    id SERIAL PRIMARY KEY,
    last_success TIMESTAMP,
    consecutive_failures INTEGER DEFAULT 0,
    updated_at TIMESTAMP DEFAULT NOW()
);