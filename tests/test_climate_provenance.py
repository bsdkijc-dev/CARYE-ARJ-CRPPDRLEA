import pytest
from carye_arj_crppdrlea.climate.core import enforce_source_separation

def test_no_synthetic_mixed_with_bmkg(db):
    rows = db.execute("SELECT synthetic_flag, is_observed_bmkg FROM climate_data_records").fetchdf().to_dict("records")
    res = enforce_source_separation(rows)
    assert res["valid"] is True
    assert res["mixed_violations"] == 0
    assert res["observed_bmkg"] == 0

def test_separation_detects_mixed_record():
    res = enforce_source_separation([{"synthetic_flag": True, "is_observed_bmkg": True}])
    assert res["valid"] is False
    assert res["mixed_violations"] == 1

@pytest.mark.parametrize("field", ["community_id", "data_class", "source_institution_label", "variable_name", "value_sim", "unit", "quality_flag", "is_observed_bmkg"])
def test_climate_record_required_fields_non_null(db, field):
    nulls = db.execute(f"SELECT COUNT(*) FROM climate_data_records WHERE {field} IS NULL").fetchone()[0]
    assert nulls == 0
