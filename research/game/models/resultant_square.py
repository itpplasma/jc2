from baseline import OBSERVATIONS


CANDIDATE = {
    "beta7-odd-resultant-parity": {
        "route": "resultant_square",
        "expects_immediate_exclusion": True,
        "reason": "d*Delta*degR is odd under the frozen nonvanishing hypotheses",
    },
    "beta5-even-resultant-band": {
        "route": "resultant_square",
        "expects_immediate_exclusion": False,
        "reason": "d is even so endpoint parity alone is silent",
    },
    "shared-factor-resultant-zero": {
        "route": "resultant_square",
        "expects_immediate_exclusion": False,
        "next_exact_target": "shared fixed factor H,R -> composition/degree reduction",
    },
    "marked-root-G0-zero": {
        "route": "resultant_square",
        "expects_immediate_exclusion": None,
        "next_exact_target": "compute marked-root contribution to endpoint resultant valuation",
    },
    "digit-defect-812": {
        "route": "resultant_square",
        "expects_immediate_exclusion": False,
        "next_exact_target": "not primary mechanism",
    },
    "beta5-s14-higher-band": {
        "route": "resultant_square",
        "expects_immediate_exclusion": False,
        "reason": "d=4 is even, so endpoint resultant parity alone is silent",
        "next_exact_target": "combine the corrected j=2 row with fixed-factor data",
    },
    "lambda-nonzero-812": {
        "route": "resultant_square",
        "expects_immediate_exclusion": False,
        "next_exact_target": "first derive lambda-deformed finite Euclid identity",
    },
    "nonprimitive-812": {
        "route": "resultant_square",
        "expects_immediate_exclusion": False,
        "next_exact_target": "perfect-power resultant multiplicities",
    },
}


def predict(case):
    if case["id"] in OBSERVATIONS:
        return OBSERVATIONS[case["id"]]
    return CANDIDATE.get(case["id"], {"known": False})
