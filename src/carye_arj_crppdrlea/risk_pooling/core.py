"""Module 06 — Lawful community risk pooling & solidarity governance."""

def validate_pool_safeguards(pool: dict) -> bool:
    return (pool.get("holds_deposits_flag") is False) and (pool.get("unauthorised_scheme_flag") is False)
