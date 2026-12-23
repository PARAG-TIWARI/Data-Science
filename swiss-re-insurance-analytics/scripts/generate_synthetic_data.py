"""Generate deterministic, fictional insurance analytics data."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
rng = np.random.default_rng(20261224)

n_customers, n_policies, n_claims = 1200, 3200, 2100
regions = ["North", "South", "East", "West", "Central", "Northeast"]
occupations = ["Manufacturing", "Retail", "Professional Services", "Logistics",
               "Construction", "Technology", "Agriculture", "Healthcare"]
products = ["Motor", "Property", "Casualty", "Liability", "Marine"]
base = {"Motor": 900_000, "Property": 6_500_000, "Casualty": 10_000_000,
        "Liability": 12_000_000, "Marine": 8_000_000}
rate = {"Motor": .025, "Property": .008, "Casualty": .010,
        "Liability": .0065, "Marine": .014}

customers = pd.DataFrame({
    "customer_id": [f"C{i:05d}" for i in range(1, n_customers + 1)],
    "age": rng.integers(21, 76, n_customers),
    "gender": rng.choice(["Female", "Male", "Prefer not to say"], n_customers),
    "occupation": rng.choice(occupations, n_customers),
    "region": rng.choice(regions, n_customers),
    "customer_segment": rng.choice(["Individual", "SME", "Corporate"], n_customers),
    "tenure_years": rng.integers(1, 21, n_customers),
})
customers.to_csv(DATA / "customers.csv", index=False)

customer_idx = rng.integers(0, n_customers, n_policies)
product = rng.choice(products, n_policies)
risk = rng.integers(20, 100, n_policies)
start = pd.to_datetime({
    "year": rng.integers(2023, 2026, n_policies),
    "month": rng.integers(1, 13, n_policies),
    "day": rng.integers(1, 29, n_policies),
})
exposure = np.array([base[p] for p in product]) * rng.uniform(.5, 3.0, n_policies)
premium = np.array([rate[p] for p in product]) * exposure * (.65 + risk / 100)
policies = pd.DataFrame({
    "policy_id": [f"P{i:06d}" for i in range(1, n_policies + 1)],
    "customer_id": customers.iloc[customer_idx]["customer_id"].to_numpy(),
    "product_line": product,
    "policy_start_date": start,
    "policy_end_date": start + pd.to_timedelta(365, unit="D"),
    "sum_insured": np.round(exposure, 2),
    "annual_premium": np.round(premium, 2),
    "distribution_channel": rng.choice(["Broker", "Direct", "Bancassurance", "Partner"], n_policies),
    "underwriting_tier": np.where(risk >= 70, "High", np.where(risk >= 45, "Medium", "Low")),
    "risk_score": risk,
    "region": customers.iloc[customer_idx]["region"].to_numpy(),
    "policy_status": rng.choice(["Active", "Expired", "Cancelled"], n_policies, p=[.72, .18, .10]),
})
policies.to_csv(DATA / "policies.csv", index=False)

policy_idx = rng.integers(0, n_policies, n_claims)
selected = policies.iloc[policy_idx].reset_index(drop=True)
claim_date = pd.to_datetime(selected["policy_start_date"]) + pd.to_timedelta(
    rng.integers(0, 365, n_claims), unit="D")
reported_date = claim_date + pd.to_timedelta(rng.integers(0, 22, n_claims), unit="D")
severity_raw = selected["sum_insured"].to_numpy() * rng.uniform(.002, .102, n_claims) * (
    .7 + selected["risk_score"].to_numpy() / 100)
incurred = np.round(np.maximum(2500, np.minimum(
    selected["sum_insured"].to_numpy() * .35, severity_raw)), 2)
status = rng.choice(["Closed", "Open", "Under Review"], n_claims, p=[.58, .28, .14])
reserve_rate = np.where(status == "Closed", 0, rng.uniform(.05, .40, n_claims))
reserve = np.round(incurred * reserve_rate, 2)
paid = np.round(incurred - reserve, 2)
claims = pd.DataFrame({
    "claim_id": [f"CL{i:06d}" for i in range(1, n_claims + 1)],
    "policy_id": selected["policy_id"],
    "claim_date": claim_date,
    "reported_date": reported_date,
    "claim_type": rng.choice(["Property Damage", "Bodily Injury", "Collision", "Theft",
                              "Business Interruption", "Liability"], n_claims),
    "claim_status": status,
    "incurred_amount": incurred,
    "paid_amount": paid,
    "outstanding_reserve": reserve,
    "severity_band": np.where(incurred < 100_000, "Low",
                              np.where(incurred < 1_000_000, "Medium", "High")),
    "review_flag": np.where((selected["risk_score"].to_numpy() >= 85) |
                            (rng.random(n_claims) < .06), "Yes", "No"),
})
claims.to_csv(DATA / "claims.csv", index=False)
print(f"Generated {len(customers):,} customers, {len(policies):,} policies and {len(claims):,} claims.")
print(f"Files written to {DATA}")
