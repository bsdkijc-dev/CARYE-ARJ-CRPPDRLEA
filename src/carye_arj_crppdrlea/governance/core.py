"""Module 18 — Privacy, anti-exploitation & PDP audit helpers."""

FORBIDDEN_PII_COLS = {"nik", "ktp", "full_name", "bank_account", "phone_number", "email", "home_gps_lat", "home_gps_lon"}

def scan_columns_for_pii(columns: list[str]) -> list[str]:
    return sorted(c for c in columns if c.lower() in FORBIDDEN_PII_COLS)
