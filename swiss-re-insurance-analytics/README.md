# Swiss Re-aligned Insurance Analytics Portfolio

Two independent insurance analytics case studies designed around the **Apprentice – Data Analyst / Casualty Data & Analytics** requirements: SQL, Python, Power BI/Tableau, data modelling, data quality, analytics pipelines and stakeholder communication.

> **Data disclaimer:** This is an independent portfolio project. All records are synthetic and generated locally with a fixed random seed. This is not Swiss Re data, real insurer data, or evidence of actual underwriting performance. Do not represent this work as work performed for Swiss Re.

## Case study 1 — Underwriting Portfolio Performance (Power BI)

**Business question:** Which product lines, regions, distribution channels and underwriting tiers contribute most to written premium, insured exposure and reported claims?

Skills: PostgreSQL, SQL joins/CTEs/window functions, Python/Pandas, data validation, Power BI relationships, DAX, KPI design and executive reporting.

## Case study 2 — Claims Severity & Geographic Risk (Tableau)

**Business question:** Where are claim frequency, claim severity, reporting delay and outstanding reserves concentrated, and what should underwriting/claims teams investigate?

Skills: SQL, Python, descriptive statistics, Tableau calculated fields, interactive dashboard design, business interpretation and communication.

## Quick start

Python 3.10+ and PostgreSQL 14+ recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/generate_synthetic_data.py
python src/run_analysis.py
pytest -q
```

The generator creates `data/customers.csv`, `data/policies.csv` and `data/claims.csv`. The analysis pipeline exports validated aggregate tables and `outputs/executive_kpis.json`. It runs without PostgreSQL; PostgreSQL is used for the SQL case studies.

## PostgreSQL

Run from this project directory after generating the CSV files:

```bash
createdb insurance_analytics
psql -d insurance_analytics -f sql/00_schema.sql
psql -d insurance_analytics -f sql/01_load_csvs.psql
psql -d insurance_analytics -f sql/02_underwriting_analysis.sql
psql -d insurance_analytics -f sql/03_claims_risk_analysis.sql
psql -d insurance_analytics -f sql/04_data_quality_checks.sql
```

## Dashboard build documents

- [Power BI measures and build guide](powerbi/README.md)
- [Tableau calculations and build guide](tableau/README.md)
- [Metric definitions and caveats](docs/metric_definitions.md)
- [Interview talk track](docs/interview_talk_track.md)

## Metrics and analytical safeguards

- GWP = sum of annual written premium in the selected policy population.
- Incurred claims = paid amount + outstanding reserve.
- Indicative incurred-to-written-premium ratio = incurred claims / GWP. This is **not** an actuarial earned loss ratio.
- Claims per 100 policies = claim count / policy count × 100; this may exceed 100 if policies have multiple claims.
- Average claim severity = incurred claims / claim count.
- Aggregate claims by policy before joining policy premium; otherwise premium can be duplicated for policies with multiple claims.
- Risk scores are simulated and unvalidated. A review flag is not a fraud determination.
- Findings are descriptive, not causal. Never use this synthetic dataset for pricing, reserving or real underwriting decisions.

## Author

**Parag Tiwari** · [GitHub](https://github.com/PARAG-TIWARI)
