#!/usr/bin/env python3
"""Arithmetic certificates for proof.md; all-h coverage is proved there."""
from __future__ import annotations
from fractions import Fraction
from math import gcd, isqrt
import json
import platform


def divs(n: int) -> list[int]:
    if type(n) is not int or n <= 0:
        raise ValueError("positive integer required")
    ans = set()
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            ans.update((d, n//d))
    return sorted(ans)


def main() -> None:
    # Exhaustive because multiplicity <=3 and (a-1)(b-1)/2 <=6.
    rows = [(a,b) for a in (2,3) for b in range(a+1, 13//(a-1)+2)
            if gcd(a,b) == 1 and (a-1)*(b-1) <=12]
    assert rows == [(2,3),(2,5),(2,7),(2,9),(2,11),(2,13),(3,4),(3,5),(3,7)]
    degrees = {str((a,b)):str(Fraction(9*a*b,a+b-1)) for a,b in rows}
    allowed = [(a,b) for a,b in rows if Fraction(9*a*b,a+b-1).denominator == 1]
    assert allowed == [(2,5),(3,4),(3,7)]
    divisor_certificates = {}
    for numerator in (30,36):
        ds = divs(numerator)
        possible = [d for d in ds if d >= 13 and (d+1) % 7 == 0]
        assert not possible
        divisor_certificates[str(numerator)] = {"divisors":ds,"possible_7h_minus_1":possible}
    # Polynomial identities certifying the Euclidean reduction, not a scan.
    # 7*(10h-1)*ab - 10*ab*(7h-1) = 3ab.
    for ab in (10,12):
        assert 7*10*ab-10*ab*7 == 0
        assert -7*ab+10*ab == 3*ab
    # Resonant E12 gap coefficients: 5*12+(11h+1)-(11h+39)=22.
    assert (11-11, 5*12+1-39) == (0,22)
    assert (51-1) % 6 == 2  # h=1, d=51, all six local defects equal.
    # Bounded regressions are controls ONLY, not the exhaustion argument.
    for h in range(1,10001):
        mu, d, e = 21*h+84, 11*h+40, 10*h-1
        assert mu-d == 5*9+e
        n = Fraction(e*h*21, 10*h-1)
        assert n == 21*h
        assert 5*12+(n-e)-(d-1) == 22
        if h > 1:
            for a,b in ((2,5),(3,4)):
                assert Fraction(e*h*a*b,h*(a+b)-1).denominator != 1
    mutations = {
        "wrong_Euler_offset": 5*12+1-40 != 22,
        "omit_five_short_caps": 1-39 != 22,
        "replace_tail_index_by_one": Fraction(59*21,9) != 126,
        "infer_quotient_impossibility_from_locality": Fraction(9*2*6,2*5-1) == 12,
    }
    assert all(mutations.values())
    for bad in (0,-1,True):
        try:
            divs(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("bad divisor input accepted")
    print(json.dumps({"status":"EXACT-COMPUTATION-SCOPED", "python":platform.python_version(),
        "bounded_branch_types":rows,"smooth_index_9_degrees":degrees,"allowed":allowed,
        "divisor_certificates":divisor_certificates,"resonant_gap_coefficients":[0,22],
        "h1_Euler_residue_mod6":2,"regression_h_count":10000,
        "mutations_rejected":mutations,
        "boundary":"Only arithmetic under proof.md's source hypotheses; no source realization or universal JC2."},
        indent=2,sort_keys=True))

if __name__ == "__main__":
    main()
