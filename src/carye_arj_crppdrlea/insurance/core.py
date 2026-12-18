"""Modules 04 & 07 — Product transparency catalogue & affordability equity."""

def affordability_summary(rows: list[dict], threshold: float = 0.02) -> dict:
    if not rows:
        return {"count": 0, "affordable_share": 0.0, "threshold": threshold}
    ok = sum(1 for r in rows if r["premium_to_annual_income_ratio"] <= threshold)
    return {"count": len(rows), "affordable_count": ok, "affordable_share": round(ok / len(rows), 4), "threshold": threshold}
