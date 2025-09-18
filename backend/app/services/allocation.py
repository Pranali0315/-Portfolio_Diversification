from typing import Literal, Dict

RiskProfile = Literal["Conservative", "Moderate", "Aggressive"]


def rule_based_allocation(horizon_years: int, risk_profile: RiskProfile) -> Dict[str, float]:
    """
    Implements the allocation grid specified in the tech spec.

    Returns percentages (0..1) for keys: equity, debt, alts.
    """
    # Determine horizon bucket
    if horizon_years < 3:
        bucket = "lt3"
    elif 3 <= horizon_years <= 7:
        bucket = "3to7"
    else:
        bucket = ">7"

    # Allocation grid
    grid = {
        "lt3": {
            "Conservative": {"equity": 0.15, "debt": 0.75, "alts": 0.10},
            "Moderate": {"equity": 0.25, "debt": 0.65, "alts": 0.10},
            "Aggressive": {"equity": 0.35, "debt": 0.55, "alts": 0.10},
        },
        "3to7": {
            "Conservative": {"equity": 0.40, "debt": 0.50, "alts": 0.10},
            "Moderate": {"equity": 0.55, "debt": 0.35, "alts": 0.10},
            "Aggressive": {"equity": 0.65, "debt": 0.25, "alts": 0.10},
        },
        ">7": {
            "Conservative": {"equity": 0.60, "debt": 0.30, "alts": 0.10},
            "Moderate": {"equity": 0.75, "debt": 0.15, "alts": 0.10},
            "Aggressive": {"equity": 0.85, "debt": 0.05, "alts": 0.10},
        },
    }

    return grid[bucket][risk_profile]


