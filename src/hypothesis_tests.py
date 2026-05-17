# ============================================
# CartDNA — Retail Customer Intelligence
# Module  : hypothesis_tests.py
# Purpose : Reusable statistical testing
#           functions for A/B style analysis
# ============================================

import numpy as np
from scipy import stats


def cohens_d(group1: np.ndarray, group2: np.ndarray) -> float:
    """
    Calculate Cohen's d — effect size between two groups.
    Tells us HOW MUCH different the groups are, not just IF different.

    Interpretation:
        Small  : d < 0.2
        Medium : 0.2 <= d < 0.8
        Large  : d >= 0.8
    """
    mean_diff = np.mean(group1) - np.mean(group2)
    pooled_std = np.sqrt(
        (np.std(group1, ddof=1) ** 2 + np.std(group2, ddof=1) ** 2) / 2
    )
    return abs(mean_diff / pooled_std)


def interpret_cohens_d(d: float) -> str:
    """
    Return human-readable interpretation of Cohen's d value.
    """
    if d < 0.2:
        return "Negligible effect"
    elif d < 0.8:
        return "Medium effect"
    else:
        return "Large effect"


def run_ttest(
    group1: np.ndarray,
    group2: np.ndarray,
    group1_name: str,
    group2_name: str,
    alpha: float = 0.05
) -> dict:
    """
    Run independent samples t-test between two groups.
    Returns full results as a dictionary.

    Parameters:
        group1      : First group data (numpy array)
        group2      : Second group data (numpy array)
        group1_name : Label for group 1
        group2_name : Label for group 2
        alpha       : Significance level (default 0.05)
    """
    # Run t-test
    t_stat, p_value = stats.ttest_ind(group1, group2, equal_var=False)

    # Effect size
    d = cohens_d(group1, group2)
    effect_label = interpret_cohens_d(d)

    # Decision
    reject_null = p_value < alpha

    results = {
        'group1_name'  : group1_name,
        'group2_name'  : group2_name,
        'group1_mean'  : round(np.mean(group1), 4),
        'group2_mean'  : round(np.mean(group2), 4),
        't_statistic'  : round(t_stat, 4),
        'p_value'      : round(p_value, 6),
        'alpha'        : alpha,
        'cohens_d'     : round(d, 4),
        'effect_size'  : effect_label,
        'reject_null'  : reject_null
    }

    return results


def print_results(results: dict) -> None:
    """
    Print t-test results in a clean, readable format.
    """
    print("=" * 55)
    print(" A/B TEST RESULTS")
    print("=" * 55)
    print(f"\n  Group A : {results['group1_name']}")
    print(f"  Group B : {results['group2_name']}")
    print(f"\n  Mean A  : AUD {results['group1_mean']}")
    print(f"  Mean B  : AUD {results['group2_mean']}")
    print(f"\n  t-stat  : {results['t_statistic']}")
    print(f"  p-value : {results['p_value']}")
    print(f"  alpha   : {results['alpha']}")
    print(f"\n  Cohen's d    : {results['cohens_d']} ({results['effect_size']})")

    print("\n" + "-" * 55)
    if results['reject_null']:
        print(f"   REJECT Null Hypothesis")
        print(f"  → Significant difference exists between groups")
    else:
        print(f"   FAIL TO REJECT Null Hypothesis")
        print(f"  → No significant difference between groups")
    print("=" * 55)