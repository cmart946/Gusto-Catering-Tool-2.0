# logic.py
# All calculation functions for the Gusto Catering Tool
# Kept separate from the UI so logic can be tested and reused independently

YIELD_PERCENT = 0.75       # 25% weight lost after cooking
POUNDS_PER_CASE = 40       # raw pounds per case of chicken
OUNCES_PER_BOWL = 6        # cooked oz per catering bowl (6oz includes buffer over 5.5oz standard)
OUNCES_PER_POUND = 16


def cooked_to_raw(cooked_pounds: float) -> float:
    """Convert cooked pounds of chicken to raw pounds needed."""
    return cooked_pounds / YIELD_PERCENT


def raw_to_cases(raw_pounds: float) -> float:
    """Convert raw pounds of chicken to number of cases needed."""
    return raw_pounds / POUNDS_PER_CASE


def bowls_to_cooked_pounds(num_bowls: int) -> float:
    """Convert a number of catering bowls into cooked pounds of chicken needed."""
    cooked_ounces = num_bowls * OUNCES_PER_BOWL
    return cooked_ounces / OUNCES_PER_POUND


def total_cases_needed(total_cooked_pounds: float) -> float:
    """Given total cooked pounds needed, return how many cases of raw chicken to order."""
    total_raw = cooked_to_raw(total_cooked_pounds)
    return raw_to_cases(total_raw)