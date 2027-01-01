# Changelog

## 1.1.0 (1 January 2027)

Same tables, rows, columns and keys as 1.0.0. All data stay synthetic. The rules below are modelling choices, not observations.

- Law: POJK 8/2024 and SEOJK 14/SEOJK.05/2024 both took effect on 29 October 2024. Provisions of the 12 real instruments have a fitting topic. All 300 provisions now say that they are placeholders.
- Evidence: 20 entries without a document changed from verified_official to unverified_no_document.
- Climate readings: one plausible range per variable. missing_gap renamed to gap_filled_sim, because the rows hold values.
- Risk categories: the class and insurability follow the risk name. New name aquatic_disease.
- Hazards: exposures and seasonal rows use a hazard of their own community. Risk category links fit the hazard, crop or animal.
- Triggers: same hazard as the linked loss, an index that fits the hazard, thresholds in a plausible range, parametric products only, and a maximum payout within the product limit. Which triggers fire did not change.
- Basis risk: payouts and gaps recalculated. The classes did not change and remain a chance result.
- Products: insured peril fits the category. Crop cycles fit the crop (model values).
- Affordability: no subsidy on products marked as not eligible.
- Interventions: linked to a subsidy row of the same scenario.
- Distribution and fraud: licence status fits the partner type, control fits the threat.

Not changed: placeholders, constant design flags, livelihoods, languages and barriers drawn at random, and a public cost above zero in scenarios without a premium subsidy.

Changed cells: 3933

In this repository: Parquet, SQLite and DuckDB files hold the same values as the CSV files. The DuckDB file now opens with DuckDB 1.0 or newer. The affordability chart and reports 01, 03 and 04 were updated, and tests for the corrections were added. Every changed cell is in `reports/audit/changes_v1.1.0.csv`.

## 1.0.0 (2026-12-18)
- Phase 3 local synthetic prototype built (28 datasets, 6,102 rows, 12 packages / 20 modules, 9 notebooks).
