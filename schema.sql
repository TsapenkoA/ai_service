CREATE TABLE leads (
    id SERIAL PRIMARY KEY,
    source VARCHAR(20) NOT NULL,
    stage_cold VARCHAR(20) DEFAULT 'new',
    stage_sales VARCHAR(20),
    business_domain VARCHAR(20),
    activity INT DEFAULT 0,
    ai_score FLOAT,
    ai_recommendation VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE sales (
    id SERIAL PRIMARY KEY,
    lead_id INT NOT NULL REFERENCES leads(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
