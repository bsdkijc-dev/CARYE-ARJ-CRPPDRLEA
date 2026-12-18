"""Module 20 — Integrated 20-scenario simulation & indicator tracking."""

def indicator_separation_check(rows: list[dict]) -> bool:
    return all(r.get("is_observed_real_world") is False for r in rows if r.get("synthetic_flag") is True)
