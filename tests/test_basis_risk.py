import pytest
from carye_arj_crppdrlea.basis_risk.core import compute_basis_risk_metrics

def test_basis_risk_metrics_valid(db):
    rows = db.execute("SELECT exclusion_error_missed_loss, inclusion_error_false_payout, payout_gap_idr FROM basis_risk_scenarios").fetchdf().to_dict("records")
    m = compute_basis_risk_metrics(rows)
    assert m["n"] == 200
    assert 0.0 <= m["exclusion_error_rate"] <= 1.0
    assert 0.0 <= m["inclusion_error_rate"] <= 1.0
    assert m["exclusion_error_count"] > 0
    assert m["inclusion_error_count"] > 0

def test_basis_risk_empty():
    assert compute_basis_risk_metrics([])["n"] == 0

def test_exclusion_and_inclusion_mutually_exclusive(db):
    bad = db.execute("SELECT COUNT(*) FROM basis_risk_scenarios WHERE exclusion_error_missed_loss IS TRUE AND inclusion_error_false_payout IS TRUE").fetchone()[0]
    assert bad == 0

def test_payout_gap_non_negative(db):
    bad = db.execute("SELECT COUNT(*) FROM basis_risk_scenarios WHERE payout_gap_idr < 0").fetchone()[0]
    assert bad == 0

@pytest.mark.parametrize("cls", ["EXCLUSION_ERROR", "INCLUSION_ERROR", "ALIGNED_PAYOUT", "ALIGNED_NO_PAYOUT"])
def test_basis_risk_class_present(db, cls):
    cnt = db.execute(f"SELECT COUNT(*) FROM basis_risk_scenarios WHERE basis_risk_class = '{cls}'").fetchone()[0]
    assert cnt >= 1

def test_exclusion_definition_consistent(db):
    bad = db.execute("SELECT COUNT(*) FROM basis_risk_scenarios WHERE exclusion_error_missed_loss IS TRUE AND (real_loss_threshold_met IS NOT TRUE OR simulated_payout_idr > 0)").fetchone()[0]
    assert bad == 0

def test_inclusion_definition_consistent(db):
    bad = db.execute("SELECT COUNT(*) FROM basis_risk_scenarios WHERE inclusion_error_false_payout IS TRUE AND (real_loss_threshold_met IS TRUE OR simulated_payout_idr <= 0)").fetchone()[0]
    assert bad == 0
