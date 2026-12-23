"""Metric helpers shared by reports and tests."""
def safe_divide(numerator: float, denominator: float) -> float:
    return float(numerator) / float(denominator) if denominator else 0.0

def indicative_loss_ratio(incurred_claims: float, gross_written_premium: float) -> float:
    """Descriptive incurred-to-written-premium ratio; not an earned loss ratio."""
    return safe_divide(incurred_claims, gross_written_premium)

def claims_per_100_policies(claim_count: float, policy_count: float) -> float:
    """May exceed 100 when policies have multiple claims."""
    return 100.0 * safe_divide(claim_count, policy_count)

def average_claim_severity(incurred_claims: float, claim_count: float) -> float:
    return safe_divide(incurred_claims, claim_count)
