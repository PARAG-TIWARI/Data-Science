-- Underwriting portfolio performance. Pre-aggregate claim rows to prevent GWP double counting.
WITH claim_policy AS (
 SELECT policy_id, COUNT(*) claim_count, SUM(incurred_amount) incurred_claims,
        SUM(outstanding_reserve) reserves
 FROM claims GROUP BY policy_id
)
SELECT p.product_line, p.region, p.underwriting_tier,
       COUNT(*) policy_count, SUM(p.annual_premium) gross_written_premium,
       SUM(COALESCE(c.incurred_claims,0)) incurred_claims,
       ROUND(SUM(COALESCE(c.incurred_claims,0))/NULLIF(SUM(p.annual_premium),0),4) indicative_ratio,
       SUM(COALESCE(c.claim_count,0)) claim_count
FROM policies p LEFT JOIN claim_policy c USING(policy_id)
GROUP BY p.product_line,p.region,p.underwriting_tier
ORDER BY gross_written_premium DESC;

-- Channel performance.
WITH claim_policy AS (
 SELECT policy_id,SUM(incurred_amount) incurred_claims FROM claims GROUP BY policy_id
)
SELECT p.distribution_channel,COUNT(*) policy_count,SUM(p.annual_premium) gwp,
       SUM(COALESCE(c.incurred_claims,0)) incurred_claims
FROM policies p LEFT JOIN claim_policy c USING(policy_id)
GROUP BY p.distribution_channel ORDER BY gwp DESC;

-- Exposure tiers and their portfolio share.
SELECT underwriting_tier,COUNT(*) policy_count,SUM(sum_insured) insured_exposure,
       SUM(annual_premium) gwp,
       DENSE_RANK() OVER (ORDER BY SUM(sum_insured) DESC) exposure_rank
FROM policies GROUP BY underwriting_tier ORDER BY exposure_rank;

-- Monthly new business.
SELECT DATE_TRUNC('month',policy_start_date)::date inception_month,
       COUNT(*) policies,SUM(annual_premium) new_business_gwp
FROM policies GROUP BY 1 ORDER BY 1;

-- Rank product lines within each region using a window function.
WITH x AS (SELECT region,product_line,SUM(annual_premium) gwp
           FROM policies GROUP BY region,product_line)
SELECT region,product_line,gwp,
       DENSE_RANK() OVER(PARTITION BY region ORDER BY gwp DESC) product_rank
FROM x ORDER BY region,product_rank;
