# Tableau — Claims Severity & Geographic Risk

## Data model
Create relationships between Customers and Policies on customer_id and Policies and Claims on policy_id. Avoid an unchecked physical join that repeats policy-level premium for every claim.

## Calculated fields

```text
[Policy Count] = COUNTD([Policy ID])
[Claim Count] = COUNTD([Claim ID])
[Gross Written Premium] = SUM([Annual Premium])
[Incurred Claims] = SUM([Incurred Amount])
[Outstanding Reserve] = SUM([Outstanding Reserve])

[Indicative Incurred-to-Written Premium Ratio] =
IF SUM([Annual Premium]) = 0 THEN 0
ELSE SUM([Incurred Amount]) / SUM([Annual Premium])
END

[Claims per 100 Policies] =
IF COUNTD([Policy ID]) = 0 THEN 0
ELSE 100 * COUNTD([Claim ID]) / COUNTD([Policy ID])
END

[Average Claim Severity] =
IF COUNTD([Claim ID]) = 0 THEN 0
ELSE SUM([Incurred Amount]) / COUNTD([Claim ID])
END

[Reporting Delay Days] = DATEDIFF('day',[Claim Date],[Reported Date])
```

For policy-level premium alongside claim detail, consider a FIXED LOD such as `{ FIXED [Policy ID] : MIN([Annual Premium]) }` and validate totals before summing. Do not total a repeated policy premium at claim grain.

## Dashboard A — Claims overview
KPI tiles: claim count, incurred claims, average severity and outstanding reserve. Add monthly incurred trend, claim count by type, status/severity mix. Filters: month, claim type, status, region and product.

## Dashboard B — Geographic and underwriting risk
Region map/bar chart; product × tier heatmap; severity distribution by product; risk score vs incurred scatter; largest-claim detail.

## Dashboard C — Claims operations
Reporting-delay distribution; open reserves by claim type; review workload by region/status; monthly claim intake by status.

Tell the story by separating claim count, frequency, severity, incurred amount and reserve. Review flags are not fraud findings. Data is synthetic and descriptive only.
