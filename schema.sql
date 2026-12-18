CREATE TABLE IF NOT EXISTS http_logs (
    log_id BIGSERIAL PRIMARY KEY,
    ip_address INET NOT NULL,
    timestamp TIMESTAMPTZ NOT NULL,
    method VARCHAR(10),
    url TEXT,
    status_code INTEGER,
    user_agent TEXT,
    response_time_ms INTEGER
);

CREATE INDEX IF NOT EXISTS idx_logs_ip
ON http_logs(ip_address);

CREATE INDEX IF NOT EXISTS idx_logs_timestamp
ON http_logs(timestamp);

CREATE INDEX IF NOT EXISTS idx_logs_status
ON http_logs(status_code);
