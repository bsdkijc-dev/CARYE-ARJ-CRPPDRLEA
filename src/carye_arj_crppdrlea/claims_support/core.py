"""Modules 08 & 14 — Procedural claims-doc support & plain-language literacy."""

def check_claims_boundary(doc: dict) -> bool:
    return (doc.get("adjudicates_claim_flag") is False) and (doc.get("guarantees_payout_flag") is False)
