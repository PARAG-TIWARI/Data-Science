-- Claims severity, frequency, geography and operational monitoring.
SELECT DATE_TRUNC('month',claim_date)::date claim_month,claim_status,
       COUNT(*) claim_count,SUM(incurred_amount) incurred,
       AVG(incurred_amount) average_severity,SUM(outstanding_reserve) reserves
FROM claims GROUP BY 1,2 ORDER BY 1,2;

SELECT p.region,p.product_line,COUNT(c.claim_id) claim_count,
       SUM(c.incurred_amount) incurred,AVG(c.incurred_amount) average_severity,
       MAX(c.incurred_amount) largest_claim
FROM claims c JOIN policies p USING(policy_id)
GROUP BY p.region,p.product_line ORDER BY incurred DESC;

-- Claim count per 100 policies; not a probability and may exceed 100.
WITH pc AS (SELECT region,COUNT(*) policy_count FROM policies GROUP BY region),
cc AS (SELECT p.region,COUNT(*) claim_count FROM claims c JOIN policies p USING(policy_id) GROUP BY p.region)
SELECT pc.region,pc.policy_count,COALESCE(cc.claim_count,0) claim_count,
       ROUND(100.0*COALESCE(cc.claim_count,0)/NULLIF(pc.policy_count,0),2) claims_per_100_policies
FROM pc LEFT JOIN cc USING(region) ORDER BY claims_per_100_policies DESC;

SELECT claim_type,claim_status,COUNT(*) claim_count,SUM(outstanding_reserve) open_reserves
FROM claims WHERE claim_status <> 'Closed'
GROUP BY claim_type,claim_status ORDER BY open_reserves DESC;

SELECT claim_id,policy_id,claim_date,reported_date,
       reported_date-claim_date reporting_delay_days,claim_status,incurred_amount
FROM claims ORDER BY reporting_delay_days DESC,incurred_amount DESC LIMIT 50;

-- Rolling 3-month incurred claim average.
WITH m AS (
 SELECT DATE_TRUNC('month',claim_date)::date claim_month,SUM(incurred_amount) incurred
 FROM claims GROUP BY 1
)
SELECT claim_month,incurred,
       ROUND(AVG(incurred) OVER(ORDER BY claim_month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW),2) rolling_3m_average
FROM m ORDER BY claim_month;

-- Review flags route records for human investigation; they are not fraud labels.
SELECT review_flag,claim_status,COUNT(*) claim_count,
       SUM(incurred_amount) incurred,SUM(outstanding_reserve) reserves
FROM claims GROUP BY review_flag,claim_status ORDER BY review_flag,claim_status;
