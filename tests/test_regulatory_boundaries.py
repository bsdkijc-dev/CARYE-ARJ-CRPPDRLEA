import pytest
from carye_arj_crppdrlea.regulatory.core import check_activity_boundary

PROHIBITED = ["underwrite", "issue_policy", "price_real_premium", "collect_deposits", "adjudicate_claim", "guarantee_payout", "unlicensed_distribution"]
PERMITTED = ["civic_education", "claims_checklist_support", "basis_risk_simulation", "neutral_referral", "weather_provenance_check"]

@pytest.mark.parametrize("act", PROHIBITED)
def test_prohibited_activities_blocked(act):
    res = check_activity_boundary(act)
    assert res["status"] == "PROHIBITED"
    assert res["requires_ojk_licence"] is True

@pytest.mark.parametrize("act", PERMITTED)
def test_permitted_activities_allowed(act):
    res = check_activity_boundary(act)
    assert res["status"] == "PERMITTED_NON_REGULATED_SUPPORT"
    assert res["requires_ojk_licence"] is False

def test_permentan_30_2023_verified_and_40_2015_revoked(db):
    st_30 = db.execute("SELECT legal_status FROM regulatory_instruments WHERE instrument_id='REG-007'").fetchone()[0]
    st_40 = db.execute("SELECT legal_status FROM regulatory_instruments WHERE instrument_id='REG-011'").fetchone()[0]
    assert "ACTIVE" in st_30
    assert "REVOKED" in st_40

def test_synthetic_regulation_placeholders_never_marked_verified(db):
    bad = db.execute("SELECT COUNT(*) FROM regulatory_instruments WHERE is_synthetic_placeholder IS TRUE AND verification_status = 'VERIFIED_OFFICIAL'").fetchone()[0]
    assert bad == 0
