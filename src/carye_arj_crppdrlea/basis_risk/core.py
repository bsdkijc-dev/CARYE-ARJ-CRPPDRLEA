"""Module 05b — Basis-risk equity metrics (exclusion & inclusion errors)."""

def compute_basis_risk_metrics(rows: list[dict]) -> dict:
    n = len(rows)
    if n == 0:
        return {"n": 0, "exclusion_error_rate": 0.0, "inclusion_error_rate": 0.0}
    excl = sum(1 for r in rows if r["exclusion_error_missed_loss"])
    incl = sum(1 for r in rows if r["inclusion_error_false_payout"])
    return {
        "n": n,
        "exclusion_error_count": excl,
        "inclusion_error_count": incl,
        "exclusion_error_rate": round(excl / n, 4),
        "inclusion_error_rate": round(incl / n, 4),
        "total_payout_gap_idr": sum(r["payout_gap_idr"] for r in rows),
    }
