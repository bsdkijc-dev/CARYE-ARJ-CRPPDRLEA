"""Modules 15, 17 & 19 — Inclusion, non-debt recovery & subsidy equity."""

def enforce_non_debt_recovery(scenarios: list[dict]) -> bool:
    return all(s.get("debt_trap_avoidance_flag") is True for s in scenarios)
