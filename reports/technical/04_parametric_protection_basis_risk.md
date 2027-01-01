# Report 04 — Parametric Protection & Basis-Risk Equity Technical Report

> **Status:** `SYNTHETIC_NON_OBSERVED` pilot draft — seed `20261218` — generated `2026-12-18`.
> **Non-Regulated Boundary:** Research, civic-information, and administrative-support prototype only.

## Executive Substance

**Simulated outputs (`SYNTHETIC_NON_OBSERVED`, n=200):** Exclusion error (missed loss) = **62 (31.0%)**; Inclusion error (false payout) = **42 (21.0%)**; Total simulated payout gap = **Rp 1,902,373,073**. Demonstrates transparently why parametric instruments cannot guarantee payouts for every harmed producer. See `reports/evaluation/figures/basis_risk_classification.png`.

**Updated in v1.1.0 (1 January 2027):** the maximum payout now stays within the coverage limit of the product, so the total gap rose from Rp 1,737,170,598. The error counts did not change. Triggers and losses were drawn independently of each other, so these counts are a chance result of the generator, not evidence about parametric insurance.

## Evidence vs. Assumptions vs. Simulated Outputs

- **Verified evidence:** Official Indonesian statutory/portal metadata isolated in `data/reference/official_sources_metadata.csv`.
- **Assumptions:** Fictional 12-community rural archetypes, editable income/subsidy thresholds, CPU-first local execution.
- **Simulated outputs:** All metrics from `data/synthetic/carye_61_synthetic.duckdb` are modeled pilot figures—never observed real-world claims or impacts.
- **Policy recommendation:** Maintain strict legal-boundary separation, track OJK parametric standardization (target 2027), and require explicit human approval before Phase 5 handoff.
