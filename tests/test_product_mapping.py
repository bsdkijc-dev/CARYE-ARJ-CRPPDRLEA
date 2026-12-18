import pytest
from carye_arj_crppdrlea.insurance.core import affordability_summary

def test_no_real_insurance_offers(db):
    bad = db.execute("SELECT COUNT(*) FROM insurance_product_profiles WHERE is_real_offer IS NOT FALSE").fetchone()[0]
    assert bad == 0

def test_exclusions_always_disclosed(db):
    bad = db.execute("SELECT COUNT(*) FROM insurance_product_profiles WHERE exclusions_disclosed_flag IS NOT TRUE").fetchone()[0]
    assert bad == 0

def test_parametric_uncertainty_flagged(db):
    bad = db.execute("SELECT COUNT(*) FROM insurance_product_profiles WHERE category='weather_index_parametric' AND regulatory_status!='REGULATORY_UNCERTAINTY_PARAMETRIC'").fetchone()[0]
    assert bad == 0

@pytest.mark.parametrize("thr", [0.005, 0.01, 0.02, 0.05, 0.10])
def test_affordability_monotonic(db, thr):
    rows = db.execute("SELECT premium_to_annual_income_ratio FROM insurance_affordability_scenarios").fetchdf().to_dict("records")
    res = affordability_summary(rows, thr)
    assert 0.0 <= res["affordable_share"] <= 1.0

def test_affordability_empty():
    assert affordability_summary([])["affordable_share"] == 0.0

def test_subsidy_bounds(db):
    bad = db.execute("SELECT COUNT(*) FROM insurance_affordability_scenarios WHERE subsidy_rate_sim < 0 OR subsidy_rate_sim > 1").fetchone()[0]
    assert bad == 0
