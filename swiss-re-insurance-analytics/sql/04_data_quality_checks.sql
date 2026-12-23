-- Expect no result rows for duplicate/orphan/invalid-record checks.
SELECT customer_id,COUNT(*) FROM customers GROUP BY customer_id HAVING COUNT(*)>1;
SELECT policy_id,COUNT(*) FROM policies GROUP BY policy_id HAVING COUNT(*)>1;
SELECT claim_id,COUNT(*) FROM claims GROUP BY claim_id HAVING COUNT(*)>1;
SELECT p.policy_id FROM policies p LEFT JOIN customers c USING(customer_id) WHERE c.customer_id IS NULL;
SELECT c.claim_id FROM claims c LEFT JOIN policies p USING(policy_id) WHERE p.policy_id IS NULL;
SELECT * FROM policies WHERE sum_insured<0 OR annual_premium<0 OR policy_end_date<=policy_start_date;
SELECT * FROM claims WHERE incurred_amount<0 OR paid_amount<0 OR outstanding_reserve<0
 OR reported_date<claim_date OR ABS(incurred_amount-paid_amount-outstanding_reserve)>=0.03;
