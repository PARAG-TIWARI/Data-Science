"""Validate synthetic records and export BI-ready summaries."""
from pathlib import Path
import json
import pandas as pd
from metrics import indicative_loss_ratio, claims_per_100_policies, average_claim_severity

ROOT = Path(__file__).resolve().parents[1]

def run(data_dir: Path = ROOT / "data", output_dir: Path = ROOT / "outputs"):
    output_dir.mkdir(exist_ok=True)
    customers = pd.read_csv(data_dir / "customers.csv")
    policies = pd.read_csv(data_dir / "policies.csv", parse_dates=["policy_start_date", "policy_end_date"])
    claims = pd.read_csv(data_dir / "claims.csv", parse_dates=["claim_date", "reported_date"])

    checks = []
    def check(name, passed, observed, detail):
        checks.append({"check": name, "status": "PASS" if passed else "REVIEW",
                       "observed": int(observed), "detail": detail})
    check("unique customer IDs", customers.customer_id.is_unique,
          customers.customer_id.duplicated().sum(), "Duplicate customer keys")
    check("unique policy IDs", policies.policy_id.is_unique,
          policies.policy_id.duplicated().sum(), "Duplicate policy keys")
    check("unique claim IDs", claims.claim_id.is_unique,
          claims.claim_id.duplicated().sum(), "Duplicate claim keys")
    check("policy customer references", policies.customer_id.isin(customers.customer_id).all(),
          (~policies.customer_id.isin(customers.customer_id)).sum(), "Orphan policies")
    check("claim policy references", claims.policy_id.isin(policies.policy_id).all(),
          (~claims.policy_id.isin(policies.policy_id)).sum(), "Orphan claims")
    check("nonnegative policy financials",
          ((policies.sum_insured >= 0) & (policies.annual_premium >= 0)).all(),
          ((policies.sum_insured < 0) | (policies.annual_premium < 0)).sum(), "Negative policy values")
    check("nonnegative claim financials",
          ((claims.incurred_amount >= 0) & (claims.paid_amount >= 0) &
           (claims.outstanding_reserve >= 0)).all(),
          ((claims.incurred_amount < 0) | (claims.paid_amount < 0) |
           (claims.outstanding_reserve < 0)).sum(), "Negative claim values")
    reconciliation = (claims.incurred_amount - claims.paid_amount - claims.outstanding_reserve).abs()
    check("incurred reconciliation", (reconciliation < .03).all(),
          (reconciliation >= .03).sum(), "Incurred = paid + reserve within rounding tolerance")
    check("policy date order", (policies.policy_end_date > policies.policy_start_date).all(),
          (policies.policy_end_date <= policies.policy_start_date).sum(), "End date follows start date")
    check("claim report date order", (claims.reported_date >= claims.claim_date).all(),
          (claims.reported_date < claims.claim_date).sum(), "Reported date on/after claim date")
    quality = pd.DataFrame(checks)
    quality.to_csv(output_dir / "data_quality_report.csv", index=False)

    # Aggregate claims at policy grain before joining policy-level premium.
    claim_policy = claims.groupby("policy_id", as_index=False).agg(
        claim_count=("claim_id", "count"),
        incurred_claims=("incurred_amount", "sum"),
        paid_claims=("paid_amount", "sum"),
        outstanding_reserve=("outstanding_reserve", "sum"),
    )
    policy_claims = policies.merge(claim_policy, on="policy_id", how="left").fillna({
        "claim_count": 0, "incurred_claims": 0, "paid_claims": 0, "outstanding_reserve": 0
    })

    def segment(group):
        result = policy_claims.groupby(group, dropna=False).agg(
            policy_count=("policy_id", "count"), customer_count=("customer_id", "nunique"),
            gross_written_premium=("annual_premium", "sum"), insured_exposure=("sum_insured", "sum"),
            incurred_claims=("incurred_claims", "sum"), paid_claims=("paid_claims", "sum"),
            outstanding_reserve=("outstanding_reserve", "sum"), claim_count=("claim_count", "sum")
        ).reset_index()
        result["indicative_loss_ratio"] = result.apply(
            lambda r: indicative_loss_ratio(r.incurred_claims, r.gross_written_premium), axis=1)
        result["claims_per_100_policies"] = result.apply(
            lambda r: claims_per_100_policies(r.claim_count, r.policy_count), axis=1)
        result["average_claim_severity"] = result.apply(
            lambda r: average_claim_severity(r.incurred_claims, r.claim_count), axis=1)
        return result.sort_values("gross_written_premium", ascending=False)

    for field, filename in [
        ("product_line", "underwriting_by_product.csv"),
        ("region", "underwriting_by_region.csv"),
        ("underwriting_tier", "risk_tier_performance.csv"),
        ("distribution_channel", "distribution_channel_performance.csv"),
    ]:
        segment(field).to_csv(output_dir / filename, index=False)

    monthly = claims.assign(claim_month=claims.claim_date.dt.to_period("M").astype(str)).groupby(
        "claim_month", as_index=False).agg(
            claim_count=("claim_id", "count"), incurred_claims=("incurred_amount", "sum"),
            outstanding_reserve=("outstanding_reserve", "sum"),
            average_severity=("incurred_amount", "mean"))
    monthly.to_csv(output_dir / "claims_by_month.csv", index=False)
    claims.groupby("claim_type", as_index=False).agg(
        claim_count=("claim_id", "count"), incurred_claims=("incurred_amount", "sum"),
        average_severity=("incurred_amount", "mean"),
        outstanding_reserve=("outstanding_reserve", "sum")
    ).sort_values("incurred_claims", ascending=False).to_csv(output_dir / "claims_by_type.csv", index=False)

    gwp = float(policies.annual_premium.sum())
    incurred = float(claims.incurred_amount.sum())
    kpis = {
        "customer_count": int(customers.customer_id.nunique()),
        "policy_count": int(policies.policy_id.nunique()),
        "claim_count": int(claims.claim_id.nunique()),
        "gross_written_premium_synthetic_units": round(gwp, 2),
        "insured_exposure_synthetic_units": round(float(policies.sum_insured.sum()), 2),
        "incurred_claims_synthetic_units": round(incurred, 2),
        "indicative_incurred_to_written_premium_ratio": round(indicative_loss_ratio(incurred, gwp), 4),
        "claims_per_100_policies": round(claims_per_100_policies(len(claims), len(policies)), 2),
        "average_claim_severity_synthetic_units": round(average_claim_severity(incurred, len(claims)), 2),
        "outstanding_reserve_synthetic_units": round(float(claims.outstanding_reserve.sum()), 2),
        "quality_checks_passed": int((quality.status == "PASS").sum()),
        "quality_checks_review": int((quality.status != "PASS").sum()),
    }
    (output_dir / "executive_kpis.json").write_text(json.dumps(kpis, indent=2), encoding="utf-8")
    print(json.dumps(kpis, indent=2))
    if (quality.status != "PASS").any():
        raise SystemExit("A quality check needs review; inspect outputs/data_quality_report.csv")

if __name__ == "__main__":
    run()
