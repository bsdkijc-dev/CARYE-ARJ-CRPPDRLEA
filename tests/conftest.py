import json
import sys
from pathlib import Path
import duckdb
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

@pytest.fixture(scope="session")
def db():
    con = duckdb.connect(str(ROOT / "data/synthetic/carye_61_synthetic.duckdb"), read_only=True)
    yield con
    con.close()

@pytest.fixture(scope="session")
def tables(db):
    return sorted(r[0] for r in db.execute("SHOW TABLES").fetchall())
