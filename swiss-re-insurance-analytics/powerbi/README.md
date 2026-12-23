# Power BI — Underwriting Portfolio Performance

## Model relationships
- Customers[customer_id] (1) → Policies[customer_id] (*)
- Policies[policy_id] (1) → Claims[policy_id] (*)
Use single-direction filters from dimensions to facts. IDs = Text; dates = Date; amounts = Decimal Number.

## Core DAX measures

```DAX
Policy Count = DISTINCTCOUNT(Policies[policy_id])
Customer Count = DISTINCTCOUNT(Customers[customer_id])
Claim Count = DISTINCTCOUNT(Claims[claim_id])
Gross Written Premium = SUM(Policies[annual_premium])
Insured Exposure = SUM(Policies[sum_insured])
Incurred Claims = SUM(Claims[incurred_amount])
Paid Claims = SUM(Claims[paid_amount])
Outstanding Reserve = SUM(Claims[outstanding_reserve])
Indicative Incurred-to-Written Premium Ratio =
    DIVIDE([Incurred Claims], [Gross Written Premium], 0)
Claims per 100 Policies = 100 * DIVIDE([Claim Count], [Policy Count], 0)
Average Claim Severity = DIVIDE([Incurred Claims], [Claim Count], 0)
Open or Review Claims =
    CALCULATE([Claim Count], Claims[claim_status] <> "Closed")
High Risk Policy Count =
    CALCULATE([Policy Count], Policies[underwriting_tier] = "High")
High Risk Policy Share =
    DIVIDE([High Risk Policy Count], [Policy Count], 0)
```

## Page 1 — Executive overview
Cards: policy count, customer count, GWP, incurred claims, indicative ratio, outstanding reserves. Charts: GWP by product, incurred by product, claims trend, policy mix by tier, product × region matrix. Slicers: inception year, product, region, channel.

## Page 2 — Underwriting exposure
Show insured exposure by tier; risk score vs sum insured scatter; GWP by channel; customer segment matrix; high-exposure policy detail.

## Page 3 — Claims monitoring
Show claim count, severity, open/review claims and reserves; claim status by type; regional/product heatmap; monthly incurred/reserve trend; review queue.

**Controls:** Reconcile report totals to Python/SQL. Never sum policy premium at raw claim grain. State ratio denominators. Show a synthetic-data disclaimer. The indicative ratio is not an earned loss ratio.
