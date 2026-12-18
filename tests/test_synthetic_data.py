import json
import sqlite3
import pandas as pd
import pytest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLES = sorted(p.stem for p in (ROOT / "data/synthetic/csv").glob("*.csv"))

def test_exact_28_tables_present(tables):
    assert len(tables) == 28

def test_total_rows_6102(db, tables):
    total = sum(db.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in tables)
    assert total == 6102

@pytest.mark.parametrize("table", TABLES)
def test_provenance_envelope_and_synthetic_flag(db, table):
    cols = {r[0] for r in db.execute(f"DESCRIBE {table}").fetchall()}
    req = {"record_id", "data_origin", "synthetic_flag", "created_at", "schema_version", "provenance_status"}
    assert req.issubset(cols)
    bad = db.execute(f"SELECT COUNT(*) FROM {table} WHERE synthetic_flag IS NOT TRUE OR provenance_status != 'SYNTHETIC_NON_OBSERVED'").fetchone()[0]
    assert bad == 0

@pytest.mark.parametrize("table", TABLES)
def test_sqlite_duckdb_csv_parquet_parity(db, table):
    dk_n = db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    csv_n = len(pd.read_csv(ROOT / f"data/synthetic/csv/{table}.csv"))
    pq_n = len(pd.read_parquet(ROOT / f"data/synthetic/parquet/{table}.parquet"))
    sq = sqlite3.connect(ROOT / "data/synthetic/carye_61_synthetic.db")
    sq_n = sq.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    sq.close()
    assert dk_n == csv_n == pq_n == sq_n
