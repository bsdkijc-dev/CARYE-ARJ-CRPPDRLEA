import json
import pytest
from pathlib import Path
from carye_arj_crppdrlea.governance.core import scan_columns_for_pii

ROOT = Path(__file__).resolve().parent.parent
TABLES = sorted(p.stem for p in (ROOT / "data/synthetic/csv").glob("*.csv"))

@pytest.mark.parametrize("table", TABLES)
def test_zero_forbidden_pii_columns(db, table):
    cols = [r[0] for r in db.execute(f"DESCRIBE {table}").fetchall()]
    assert scan_columns_for_pii(cols) == []

@pytest.mark.parametrize("table", TABLES)
def test_json_schema_draft_2020_12_valid(table):
    s = json.loads((ROOT / f"data/schemas/{table}.schema.json").read_text(encoding="utf-8"))
    assert s["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert s["additionalProperties"] is False
    assert len(s["required"]) == len(s["properties"])

def test_fraud_privacy_table_pdp_compliant(db):
    bad = db.execute("SELECT COUNT(*) FROM fraud_privacy_scenarios WHERE pdp_compliant_flag IS NOT TRUE OR contains_pii_flag IS NOT FALSE").fetchone()[0]
    assert bad == 0

def test_reference_dir_strictly_separated():
    ref = ROOT / "data/reference/official_sources_metadata.csv"
    assert ref.exists()
    text = ref.read_text(encoding="utf-8")
    assert "OFFICIAL_REFERENCE_METADATA" in text
    assert "SYNTHETIC_NON_OBSERVED" not in text

def test_no_unwanted_pii_helper_detection():
    assert scan_columns_for_pii(["nik", "record_id", "full_name"]) == ["full_name", "nik"]

def test_manifest_exists_and_nonempty():
    m = json.loads((ROOT / "data/manifests/sha256_manifest.json").read_text(encoding="utf-8"))
    assert m["total_datasets"] == 28
    assert m["total_synthetic_rows"] == 6102
