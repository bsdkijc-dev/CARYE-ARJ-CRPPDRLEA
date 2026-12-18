"""Modules 03, 11 & 12 — Smallholder exposure, livestock/aquaculture & resilient assets."""

def summarize_exposure(rows: list[dict]) -> dict:
    if not rows:
        return {"count": 0, "total_exposed_idr": 0, "total_sim_loss_idr": 0, "mean_loss_ratio": 0.0}
    tot_exp = sum(r["exposed_value_idr_sim"] for r in rows)
    tot_loss = sum(r["simulated_loss_idr"] for r in rows)
    mean_lr = round(sum(r["simulated_loss_ratio"] for r in rows) / len(rows), 4)
    return {"count": len(rows), "total_exposed_idr": tot_exp, "total_sim_loss_idr": tot_loss, "mean_loss_ratio": mean_lr}
