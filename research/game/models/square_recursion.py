from baseline import OBSERVATIONS


CANDIDATE = {
    "beta7-odd-resultant-parity": {
        "route": "square_recursion",
        "expects_immediate_exclusion": False,
        "next_exact_target": "descending coefficient recursion",
    },
    "beta5-even-resultant-band": {
        "route": "square_recursion",
        "expects_immediate_exclusion": True,
        "next_exact_target": "continue leading first integral through lower coefficients",
    },
    "shared-factor-resultant-zero": {
        "route": "square_recursion",
        "expects_immediate_exclusion": False,
        "next_exact_target": "factor H and reduce the square Euclid system",
    },
    "marked-root-G0-zero": {
        "route": "square_recursion",
        "expects_immediate_exclusion": False,
        "next_exact_target": "marked-root coefficient recursion",
    },
    "digit-defect-812": {
        "route": "square_recursion",
        "expects_immediate_exclusion": False,
        "next_exact_target": "not primary mechanism",
    },
    "beta5-s14-higher-band": {
        "route": "square_recursion",
        "expects_immediate_exclusion": False,
        "next_exact_target": "j=2 leaves r0 and a Wronskian; recursion alone returns to the hard core",
        "falsified_by": "check_higher_band_top_two.py",
    },
    "lambda-nonzero-812": {
        "route": "square_recursion",
        "expects_immediate_exclusion": False,
        "next_exact_target": "derive lambda-deformed square identity",
    },
    "nonprimitive-812": {
        "route": "square_recursion",
        "expects_immediate_exclusion": False,
        "next_exact_target": "not primitive square branch",
    },
}


def predict(case):
    if case["id"] in OBSERVATIONS:
        return OBSERVATIONS[case["id"]]
    return CANDIDATE.get(case["id"], {"known": False})
