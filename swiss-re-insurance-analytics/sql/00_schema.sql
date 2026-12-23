CREATE TABLE IF NOT EXISTS customers (
 customer_id VARCHAR(12) PRIMARY KEY, age SMALLINT NOT NULL CHECK (age BETWEEN 18 AND 100),
 gender VARCHAR(30), occupation VARCHAR(80), region VARCHAR(30) NOT NULL,
 customer_segment VARCHAR(30) NOT NULL, tenure_years SMALLINT CHECK (tenure_years >= 0)
);
CREATE TABLE IF NOT EXISTS policies (
 policy_id VARCHAR(12) PRIMARY KEY, customer_id VARCHAR(12) NOT NULL REFERENCES customers(customer_id),
 product_line VARCHAR(40) NOT NULL, policy_start_date DATE NOT NULL, policy_end_date DATE NOT NULL,
 sum_insured NUMERIC(16,2) NOT NULL CHECK (sum_insured >= 0),
 annual_premium NUMERIC(14,2) NOT NULL CHECK (annual_premium >= 0),
 distribution_channel VARCHAR(40), underwriting_tier VARCHAR(20) NOT NULL,
 risk_score SMALLINT NOT NULL CHECK (risk_score BETWEEN 0 AND 100),
 region VARCHAR(30) NOT NULL, policy_status VARCHAR(20) NOT NULL,
 CHECK (policy_end_date > policy_start_date)
);
CREATE TABLE IF NOT EXISTS claims (
 claim_id VARCHAR(14) PRIMARY KEY, policy_id VARCHAR(12) NOT NULL REFERENCES policies(policy_id),
 claim_date DATE NOT NULL, reported_date DATE NOT NULL, claim_type VARCHAR(60) NOT NULL,
 claim_status VARCHAR(30) NOT NULL, incurred_amount NUMERIC(16,2) NOT NULL CHECK (incurred_amount >= 0),
 paid_amount NUMERIC(16,2) NOT NULL CHECK (paid_amount >= 0),
 outstanding_reserve NUMERIC(16,2) NOT NULL CHECK (outstanding_reserve >= 0),
 severity_band VARCHAR(20) NOT NULL, review_flag VARCHAR(5) NOT NULL,
 CHECK (reported_date >= claim_date),
 CHECK (ABS(incurred_amount - paid_amount - outstanding_reserve) < 0.03)
);
CREATE INDEX IF NOT EXISTS idx_policies_customer ON policies(customer_id);
CREATE INDEX IF NOT EXISTS idx_policies_product_region ON policies(product_line, region);
CREATE INDEX IF NOT EXISTS idx_claims_policy ON claims(policy_id);
CREATE INDEX IF NOT EXISTS idx_claims_month_status ON claims(claim_date, claim_status);
