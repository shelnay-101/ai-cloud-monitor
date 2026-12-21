CREATE TABLE IF NOT EXISTS incidents (
    id BIGSERIAL PRIMARY KEY,
    severity VARCHAR(20) NOT NULL,
    anomalies JSONB NOT NULL,
    analysis TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_incidents_created_at
ON incidents(created_at);