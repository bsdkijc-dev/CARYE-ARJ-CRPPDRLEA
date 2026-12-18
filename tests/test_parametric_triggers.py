import pytest
from carye_arj_crppdrlea.parametric.core import evaluate_trigger

@pytest.mark.parametrize("obs,thr,maxp,exp_trig", [
    (0.0, 50.0, 10_000_000, False),
    (49.9, 50.0, 10_000_000, False),
    (50.0, 50.0, 10_000_000, True),
    (62.5, 50.0, 10_000_000, True),
    (120.0, 50.0, 10_000_000, True),
    (200.0, 100.0, 5_000_000, True),
])
def test_trigger_evaluation(obs, thr, maxp, exp_trig):
    r = evaluate_trigger(obs, thr, maxp)
    assert r["triggered"] is exp_trig
    assert r["is_binding_policy"] is False
    assert 0 <= r["simulated_payout_idr"] <= maxp

def test_db_payout_never_exceeds_max(db):
    bad = db.execute("SELECT COUNT(*) FROM parametric_trigger_scenarios WHERE simulated_payout_idr > max_payout_idr_sim OR simulated_payout_idr < 0").fetchone()[0]
    assert bad == 0

@pytest.mark.parametrize("col", ["index_variable", "observation_window_days", "trigger_threshold_sim", "data_quality_score_sim", "spatial_mismatch_km_sim"])
def test_trigger_fields_non_null(db, col):
    nulls = db.execute(f"SELECT COUNT(*) FROM parametric_trigger_scenarios WHERE {col} IS NULL").fetchone()[0]
    assert nulls == 0
