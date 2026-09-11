from baseline import OBSERVATIONS


CANDIDATE = {
    "beta7-odd-resultant-parity": {
        "route": "digit_defect",
        "expects_immediate_exclusion": False,
        "next_exact_target": "not cheapest on this stratum",
    },
    "beta5-even-resultant-band": {
        "route": "digit_defect",
        "expects_immediate_exclusion": False,
        "next_exact_target": "translate square Euclid state to endpoint digit defect",
    },
    "shared-factor-resultant-zero": {
        "route": "digit_defect",
        "expects_immediate_exclusion": False,
        "next_exact_target": "factor-induced square-convolution defect",
    },
    "marked-root-G0-zero": {
        "route": "digit_defect",
        "expects_immediate_exclusion": False,
        "next_exact_target": "use marked endpoint defect multiplicity",
    },
    "digit-defect-812": {
        "route": "digit_defect",
        "expects_immediate_exclusion": None,
        "next_exact_target": "derive tail-to-defect divisibility for Psi_3,Psi_2,Psi_1,Psi_0",
    },
    "beta5-s14-higher-band": {
        "route": "digit_defect",
        "expects_immediate_exclusion": None,
        "next_exact_target": "translate forced r2,r1 and the j=2 row into endpoint digit defects",
    },
    "lambda-nonzero-812": {
        "route": "digit_defect",
        "expects_immediate_exclusion": False,
        "next_exact_target": "canonical digit equations with one fixed half-power mode",
    },
    "nonprimitive-812": {
        "route": "digit_defect",
        "expects_immediate_exclusion": None,
        "next_exact_target": "exploit additional perfect-power relations among gcd-root digits",
    },
}


def predict(case):
    if case["id"] in OBSERVATIONS:
        return OBSERVATIONS[case["id"]]
    return CANDIDATE.get(case["id"], {"known": False})
