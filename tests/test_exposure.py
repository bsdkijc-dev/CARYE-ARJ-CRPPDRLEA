import pytest
from carye_arj_crppdrlea.agricultural_exposure.core import summarize_exposure

def test_exposure_summary_runs(db):
    rows = db.execute("SELECT exposed_value_idr_sim, simulated_loss_ratio, simulated_loss_idr FROM agricultural_exposure_scenarios").fetchdf().to_dict("records")
    res = summarize_exposure(rows)
    assert res["count"] == 200
    assert res["total_exposed_idr"] > res["total_sim_loss_idr"] > 0

def test_exposure_empty():
    assert summarize_exposure([])["count"] == 0

@pytest.mark.parametrize("min_val,max_val", [(0.0, 1.0)])
def test_loss_ratio_bounds(db, min_val, max_val):
    bad = db.execute(f"SELECT COUNT(*) FROM agricultural_exposure_scenarios WHERE simulated_loss_ratio < {min_val} OR simulated_loss_ratio > {max_val}").fetchone()[0]
    assert bad == 0

@pytest.mark.parametrize("fk_col,ref_tbl,ref_col", [
    ("producer_segment_id", "aggregate_producer_segments", "producer_segment_id"),
    ("hazard_id", "climate_hazard_scenarios", "hazard_id"),
])
def test_exposure_foreign_keys_valid(db, fk_col, ref_tbl, ref_col):
    orph = db.execute(f"SELECT COUNT(*) FROM agricultural_exposure_scenarios e LEFT JOIN {ref_tbl} r ON e.{fk_col}=r.{ref_col} WHERE r.{ref_col} IS NULL").fetchone()[0]
    assert orph == 0

@pytest.mark.parametrize("col", ["exposed_value_idr_sim", "simulated_loss_idr", "baseline_recovery_days_sim"])
def test_exposure_positive_values(db, col):
    bad = db.execute(f"SELECT COUNT(*) FROM agricultural_exposure_scenarios WHERE {col} < 0").fetchone()[0]
    assert bad == 0

def test_livestock_aquaculture_no_vet_diagnosis(db):
    bad = db.execute("SELECT COUNT(*) FROM livestock_aquaculture_risk_scenarios WHERE provides_vet_diagnosis_flag IS NOT FALSE").fetchone()[0]
    assert bad == 0

def test_crop_calendar_extension_referral(db):
    bad = db.execute("SELECT COUNT(*) FROM crop_calendar_scenarios WHERE extension_officer_referral_flag IS NOT TRUE").fetchone()[0]
    assert bad == 0
