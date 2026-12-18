"""Module 05 — Parametric trigger simulation engine (synthetic only)."""

def evaluate_trigger(observed_value: float, threshold: float, max_payout_idr: int) -> dict:
    if observed_value < threshold:
        return {"triggered": False, "simulated_payout_idr": 0, "is_binding_policy": False}
    ratio = min(1.0, (observed_value - threshold) / max(1.0, threshold * 0.5))
    return {"triggered": True, "simulated_payout_idr": int(round(max_payout_idr * ratio)), "is_binding_policy": False}
