import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from metrics import safe_divide, indicative_loss_ratio, claims_per_100_policies, average_claim_severity

def test_safe_divide_zero_denominator():
    assert safe_divide(7, 0) == 0.0

def test_indicative_ratio():
    assert indicative_loss_ratio(25, 100) == 0.25

def test_claims_per_100_policies_can_exceed_100():
    assert claims_per_100_policies(120, 100) == 120.0

def test_average_claim_severity():
    assert average_claim_severity(900, 3) == 300.0
