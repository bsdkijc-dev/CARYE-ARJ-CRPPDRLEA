"""Modules 02, 09 & 10 — Hazard intelligence, provenance separation & crop calendars."""

def enforce_source_separation(records: list[dict]) -> dict:
    synth = sum(1 for r in records if r.get("synthetic_flag") is True)
    obs = sum(1 for r in records if r.get("is_observed_bmkg") is True)
    mixed = sum(1 for r in records if r.get("synthetic_flag") is True and r.get("is_observed_bmkg") is True)
    return {"synthetic": synth, "observed_bmkg": obs, "mixed_violations": mixed, "valid": mixed == 0}
