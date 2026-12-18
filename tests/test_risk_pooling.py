import pytest
from carye_arj_crppdrlea.risk_pooling.core import validate_pool_safeguards

def test_no_deposit_taking_or_unauthorised_pools(db):
    rows = db.execute("SELECT holds_deposits_flag, unauthorised_scheme_flag FROM climate_risk_pool_scenarios").fetchdf().to_dict("records")
    assert len(rows) == 150
    assert all(validate_pool_safeguards(r) for r in rows)

@pytest.mark.parametrize("hd,us,exp", [
    (False, False, True),
    (True, False, False),
    (False, True, False),
    (True, True, False),
])
def test_pool_safeguard_helper(hd, us, exp):
    assert validate_pool_safeguards({"holds_deposits_flag": hd, "unauthorised_scheme_flag": us}) is exp

def test_claims_no_adjudication_or_guarantee(db):
    bad = db.execute("SELECT COUNT(*) FROM claims_documentation_scenarios WHERE adjudicates_claim_flag IS NOT FALSE OR guarantees_payout_flag IS NOT FALSE").fetchone()[0]
    assert bad == 0

def test_claims_escalation_documented(db):
    bad = db.execute("SELECT COUNT(*) FROM claims_documentation_scenarios WHERE escalation_pathway_documented IS NOT TRUE").fetchone()[0]
    assert bad == 0

def test_literacy_anti_misselling(db):
    bad = db.execute("SELECT COUNT(*) FROM insurance_literacy_scenarios WHERE anti_misselling_compliant IS NOT TRUE").fetchone()[0]
    assert bad == 0
