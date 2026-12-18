import pytest
from carye_arj_crppdrlea.employment.core import count_verified_paid_roles
from carye_arj_crppdrlea.claims_support.core import check_claims_boundary
from carye_arj_crppdrlea.policy.core import enforce_non_debt_recovery
from carye_arj_crppdrlea.evaluation.core import indicator_separation_check

def test_all_300_youth_roles_paid_and_verified(db):
    rows = db.execute("SELECT paid_flag, demand_verified_flag, is_unpaid_volunteer, monthly_remuneration_idr_sim FROM youth_climate_service_employment_profiles").fetchdf().to_dict("records")
    res = count_verified_paid_roles(rows)
    assert res["total_records"] == 300
    assert res["verified_paid_roles"] == 300
    assert res["mean_monthly_remuneration_idr_sim"] > 0

def test_unpaid_volunteer_excluded_from_count():
    res = count_verified_paid_roles([{"paid_flag": False, "demand_verified_flag": True, "is_unpaid_volunteer": True, "monthly_remuneration_idr_sim": 0}])
    assert res["verified_paid_roles"] == 0

@pytest.mark.parametrize("sc_num", list(range(1, 21)))
def test_all_20_policy_scenarios_present(db, sc_num):
    cnt = db.execute(f"SELECT COUNT(*) FROM policy_subsidy_scenarios WHERE scenario_number = {sc_num}").fetchone()[0]
    assert cnt >= 1

def test_non_debt_recovery_enforced(db):
    rows = db.execute("SELECT debt_trap_avoidance_flag FROM policy_subsidy_scenarios").fetchdf().to_dict("records")
    assert enforce_non_debt_recovery(rows) is True

def test_indicators_not_observed_real_world(db):
    rows = db.execute("SELECT synthetic_flag, is_observed_real_world FROM evaluation_indicators").fetchdf().to_dict("records")
    assert indicator_separation_check(rows) is True

def test_claims_boundary_helper():
    assert check_claims_boundary({"adjudicates_claim_flag": False, "guarantees_payout_flag": False}) is True
    assert check_claims_boundary({"adjudicates_claim_flag": True, "guarantees_payout_flag": False}) is False

def test_inclusion_non_discriminatory_referral(db):
    bad = db.execute("SELECT COUNT(*) FROM producer_inclusion_scenarios WHERE non_discriminatory_referral_flag IS NOT TRUE").fetchone()[0]
    assert bad == 0

def test_distribution_governance_coi_disclosed(db):
    bad = db.execute("SELECT COUNT(*) FROM insurance_distribution_governance_scenarios WHERE conflict_of_interest_disclosed IS NOT TRUE OR commission_transparency_flag IS NOT TRUE").fetchone()[0]
    assert bad == 0
