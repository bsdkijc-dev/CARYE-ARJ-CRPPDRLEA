# Report 03 — Protection Access, Affordability & Structural Exclusion Gap Analysis

> **Status:** `SYNTHETIC_NON_OBSERVED` pilot draft — seed `20261218` — generated `2026-12-18`.
> **Non-Regulated Boundary:** Research, civic-information, and administrative-support prototype only.

## Executive Substance

Models premium-to-annual-income ratios across 0%, 25%, 50%, and 80% subsidy tiers (`insurance_affordability_scenarios`, n=200). See `reports/evaluation/figures/affordability_by_subsidy_tier.png`.

**Updated in v1.1.0 (1 January 2027):** products marked as not eligible no longer get a subsidy. 180 of 200 scenarios stay at or below 2% of yearly income (190 in version 1.0.0). The chart shows the new values.

## Evidence vs. Assumptions vs. Simulated Outputs

- **Verified evidence:** Official Indonesian statutory/portal metadata isolated in `data/reference/official_sources_metadata.csv`.
- **Assumptions:** Fictional 12-community rural archetypes, editable income/subsidy thresholds, CPU-first local execution.
- **Simulated outputs:** All metrics from `data/synthetic/carye_61_synthetic.duckdb` are modeled pilot figures—never observed real-world claims or impacts.
- **Policy recommendation:** Maintain strict legal-boundary separation, track OJK parametric standardization (target 2027), and require explicit human approval before Phase 5 handoff.
