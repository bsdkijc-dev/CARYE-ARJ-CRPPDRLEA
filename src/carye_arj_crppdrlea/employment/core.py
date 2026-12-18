"""Module 13 — Rural youth decent-work & paid demand verification."""

def count_verified_paid_roles(rows: list[dict]) -> dict:
    paid = [r for r in rows if r.get("paid_flag") is True and r.get("demand_verified_flag") is True and r.get("is_unpaid_volunteer") is False]
    mean_remun = round(sum(r["monthly_remuneration_idr_sim"] for r in paid) / len(paid)) if paid else 0
    return {"total_records": len(rows), "verified_paid_roles": len(paid), "mean_monthly_remuneration_idr_sim": mean_remun}
