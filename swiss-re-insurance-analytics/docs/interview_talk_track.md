# Five-minute stakeholder presentation / interview talk track

**Opening:** "I built an insurance analytics portfolio to demonstrate how customer, policy and claims records can support underwriting and claims reporting. It has two case studies: portfolio performance in Power BI and claims severity/geographic risk in Tableau."

**Data and quality:** "The model has three related entities. One customer can hold multiple policies, and one policy can have multiple claims. I check unique IDs, foreign-key integrity, date ordering, non-negative amounts and incurred-to-paid-plus-reserve reconciliation."

**SQL and Python:** "SQL is used for joins, CTEs, aggregations, window functions and rolling trends. In Python I aggregate claims to policy level before joining to policy premium, avoiding duplicated premium when a policy has several claims. The pipeline exports BI-ready tables and an executive KPI file."

**Dashboards:** "Power BI is used for portfolio premium, exposure and tier monitoring. Tableau focuses on claim severity, reserves, geography, claim type and reporting delay. Metric definitions make the difference between claim count, frequency and severity clear."

**Limitations:** "The dataset is synthetic, and the incurred-to-written-premium ratio is not an actuarial earned loss ratio. In a real environment I would confirm earned premium, exposure periods, claim development, business definitions, data lineage and access controls with underwriting and actuarial stakeholders."

## Practise these questions
1. Why aggregate claims by policy before joining policy premium?
2. What is claim frequency versus claim severity?
3. Why is incurred-to-written-premium not necessarily an earned loss ratio?
4. How do you find orphan policy and claim records?
5. How would you explain an unusual claims trend to a non-technical manager?
6. What would you monitor in a production data pipeline?
7. How would you validate a risk score before operational use?
