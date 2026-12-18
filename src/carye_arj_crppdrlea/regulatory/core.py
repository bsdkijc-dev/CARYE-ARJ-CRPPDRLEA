"""Modules 01 & 16 — Regulatory observatory & distribution governance."""

def check_activity_boundary(activity: str) -> dict:
    prohibited = {"underwrite", "issue_policy", "price_real_premium", "collect_deposits", "adjudicate_claim", "guarantee_payout", "unlicensed_distribution"}
    act = activity.strip().lower()
    if act in prohibited:
        return {"activity": act, "status": "PROHIBITED", "requires_ojk_licence": True}
    return {"activity": act, "status": "PERMITTED_NON_REGULATED_SUPPORT", "requires_ojk_licence": False}
