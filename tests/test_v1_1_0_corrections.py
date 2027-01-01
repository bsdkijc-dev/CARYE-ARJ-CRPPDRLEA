"""Checks for the corrections of version 1.1.0 and for equal values in all four formats."""
import sqlite3
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
TABLES = sorted(p.stem for p in (ROOT / "data/synthetic/csv").glob("*.csv"))


def count(db, sql):
    return db.execute(f"SELECT COUNT(*) FROM {sql}").fetchone()[0]


@pytest.mark.parametrize("table", TABLES)
def test_same_values_in_all_formats(db, table):
    csv = pd.read_csv(ROOT / f"data/synthetic/csv/{table}.csv", keep_default_na=False)
    con = sqlite3.connect(ROOT / "data/synthetic/carye_61_synthetic.db")
    sq = pd.read_sql(f"SELECT * FROM {table}", con)
    con.close()
    others = [pd.read_parquet(ROOT / f"data/synthetic/parquet/{table}.parquet"), sq, db.execute(f"SELECT * FROM {table}").fetchdf()]
    for other in others:
        assert list(other.columns) == list(csv.columns)
        for col in csv.columns:
            kind = csv[col].dtype if csv[col].dtype != object else str
            assert other[col].astype(kind).tolist() == csv[col].tolist(), col


@pytest.mark.parametrize("ref", ["REG-004", "REG-005"])
def test_corrected_effective_dates(db, ref):
    assert count(db, f"regulatory_instruments WHERE instrument_id = '{ref}' AND effective_date = '2024-10-29'") == 1


def test_hazards_belong_to_the_same_community(db):
    assert count(db, "agricultural_exposure_scenarios e JOIN aggregate_producer_segments p USING (producer_segment_id) JOIN climate_hazard_scenarios h USING (hazard_id) WHERE p.community_id <> h.community_id") == 0
    assert count(db, "seasonal_risk_scenarios s JOIN climate_hazard_scenarios h USING (hazard_id) WHERE s.community_id <> h.community_id") == 0


def test_trigger_and_loss_share_the_hazard(db):
    assert count(db, "basis_risk_scenarios b JOIN parametric_trigger_scenarios t USING (trigger_id) JOIN agricultural_exposure_scenarios e USING (exposure_id) WHERE t.hazard_id <> e.hazard_id") == 0


def test_payout_stays_within_the_product_limit(db):
    assert count(db, "parametric_trigger_scenarios t JOIN insurance_product_profiles p USING (product_id) WHERE t.max_payout_idr_sim > p.coverage_limit_idr_sim") == 0


def test_no_subsidy_on_products_marked_as_not_eligible(db):
    assert count(db, "insurance_affordability_scenarios a JOIN insurance_product_profiles p USING (product_id) WHERE a.subsidy_rate_sim > 0 AND NOT p.subsidy_eligible_model") == 0


def test_no_evidence_labelled_as_verified(db):
    assert count(db, "evidence_records WHERE evidence_tier = 'verified_official'") == 0


@pytest.mark.parametrize("name,low,high", [("rainfall_mm_day", 0, 150), ("temp_max_c", 22, 38), ("humidity_pct", 45, 100), ("wind_kmh", 0, 60), ("dry_spell_days", 1, 60)])
def test_climate_values_in_range(db, name, low, high):
    assert count(db, f"climate_data_records WHERE variable_name = '{name}' AND (value_sim < {low} OR value_sim > {high})") == 0


def test_manifest_matches_the_files():
    import hashlib
    import json

    files = json.loads((ROOT / "data/manifests/sha256_manifest.json").read_text(encoding="utf-8"))["files"]
    wrong = [f for f, v in files.items() if hashlib.sha256((ROOT / f).read_bytes()).hexdigest() != v["sha256"]]
    assert wrong == []
