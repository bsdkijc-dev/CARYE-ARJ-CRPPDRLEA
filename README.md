# CARYE-ARJ-CRPPDRLEA v1.1.0 (Micro-Agent 61)

[![DOI](https://img.shields.io/badge/DOI-10.34740%2Fkaggle%2Fdsv%2F25589484-blue)](https://doi.org/10.34740/kaggle/dsv/25589484)

Community Affordable Rural Youth Agricultural Risk Justice, Climate Risk Pooling, Parametric Protection & Disaster-Resilient Livelihood Employment Agent.

> **Non-Regulated Boundary:** Research, civic-information, and administrative-support prototype only. Not an insurer, broker, underwriter, claims adjudicator, or lender. All pilot datasets are `SYNTHETIC_NON_OBSERVED` (seed `20261218`).

- **Normalised datasets:** 28 (`6,102` rows across CSV, Parquet, SQLite, DuckDB). Only 12 rows describe something real: the Indonesian laws and regulations REG-001 to REG-012.
- **Modules:** 20 interoperable modules across 12 Python packages
- **Notebooks:** 9 (`nbformat 4.5`)
- **Dataset on Kaggle:** [CARYE-61 Agricultural Risk Justice Synthetic Pilot](https://www.kaggle.com/datasets/judicialcollege/carye-61-ag-risk-justice-synthetic-pilot), with a [data check notebook](https://www.kaggle.com/code/judicialcollege/carye-61-ag-risk-justice-data-check). The 28 CSV files here equal Kaggle version 1.1.0.

## Version 1.1.0

Please use this version, not 1.0.0. It corrects two legal dates, value ranges and links between tables. Rows, columns and keys are unchanged. See [CHANGELOG.md](CHANGELOG.md); every changed cell is listed in [reports/audit/changes_v1.1.0.csv](reports/audit/changes_v1.1.0.csv).

The data is for testing code and teaching. Do not use it for statistics about Indonesia, insurance or farming decisions, or legal advice.

## Tests

```bash
pip install -r requirements.txt
python -m pytest -q
```

## How to cite

Mustafa, Cecep (2027). CARYE-61 Agricultural Risk Justice Synthetic Pilot (version 1.1.0) [Data set]. Kaggle. https://doi.org/10.34740/kaggle/dsv/25589484 · ORCID: https://orcid.org/0000-0003-0037-497X

## Licence

Code: MIT. Synthetic data and metadata: CC BY 4.0.
