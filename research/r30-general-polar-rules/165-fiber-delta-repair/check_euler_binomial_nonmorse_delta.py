"""Exact replay for the scoped Euler/binomial non-Morse delta conversion.

The control checks the family
    Psi = v**(m+1)/(m+1) - s**q*v,
with gcd(m,q)=1 and M*m > q*(m+1).  It independently checks:

* the polar branch and Euler valuation;
* the factor/branch delta formula;
* the Milnor quotient dimension, hence delta via 2*delta=mu+r-1;
* the reviewed m=3,q=2 warning against floor(N/2).

This is a bounded local oracle, not a source or JC2 proof.
"""

from fractions import Fraction
from math import gcd

import sympy as sp


s, v, tau = sp.symbols("s v tau")


def standard_monomial_count(groebner):
    """Count standard monomials for a zero-dimensional 2-variable Groebner basis.

    The family has a simple exact quotient basis, but this second calculation
    uses the leading monomial ideal returned by SymPy so the delta check is not
    just a restatement of the normalization formula.
    """
    leading = []
    for poly in groebner.polys:
        monom = poly.LM(order=groebner.order).exponents
        leading.append(monom)
    if not leading:
        raise AssertionError("empty Groebner basis")

    # A finite staircase is obtained by scanning a box larger than every
    # pure-power intercept.  The expected family bounds are modest here.
    bound = 4 * max(m_global, q_global) + 8

    def divisible(exp, lm):
        return exp[0] >= lm[0] and exp[1] >= lm[1]

    standard = []
    for i in range(bound):
        for j in range(bound):
            if not any(divisible((i, j), lm) for lm in leading):
                standard.append((i, j))

    # Ensure the box actually contains the full staircase: every variable
    # direction must be bounded by a pure leading monomial.
    assert any(lm[1] == 0 for lm in leading), leading
    assert any(lm[0] == 0 for lm in leading), leading
    return len(standard), leading


def check_pair(m, q):
    global m_global, q_global
    m_global, q_global = m, q
    assert m >= 2 and q >= 2 and gcd(m, q) == 1
    N = q * (m + 1)
    M = N // m + 1
    while M * m <= N:
        M += 1

    Psi = v ** (m + 1) / sp.Integer(m + 1) - s ** q * v
    F = sp.diff(Psi, v)
    Psi_s = sp.diff(Psi, s)
    G = sp.expand(M * Psi - s * Psi_s)

    # Literal normalized polar branch.
    assert sp.expand(F.subs({s: tau ** m, v: tau ** q})) == 0
    phi = sp.expand(Psi.subs({s: tau ** m, v: tau ** q}))
    expected_phi = -sp.Rational(m, m + 1) * tau ** N
    assert sp.expand(phi - expected_phi) == 0

    g_on_branch = sp.expand(G.subs({s: tau ** m, v: tau ** q}))
    expected_g = sp.expand((M - sp.Rational(N, m)) * expected_phi)
    assert sp.expand(g_on_branch - expected_g) == 0
    assert sp.Poly(g_on_branch, tau).as_dict() == {(N,): expected_g.coeff(tau, N)}
    assert expected_g.coeff(tau, N) != 0
    assert N < M * m

    # Exact reduced-factor delta calculation.
    factor = sp.expand((m + 1) * Psi / v)
    assert sp.expand(factor - (v ** m - (m + 1) * s ** q)) == 0
    delta_branch = Fraction((m - 1) * (q - 1), 2)
    intersection_with_line = q
    delta_union = delta_branch + intersection_with_line
    delta_from_N = Fraction(N - m + 1, 2)
    assert delta_union == delta_from_N

    # Independent Milnor quotient computation.  The two partials generate
    # (s^(q-1)*v, v^m-s^q); the Groebner staircase has dimension
    # mq-m+q, and r=2 reduced branches, so delta=(mu+1)/2.
    fs = sp.diff(Psi, s)
    fv = sp.diff(Psi, v)
    gb = sp.groebner([fs, fv], s, v, order="lex", domain=sp.QQ)
    mu, leading = standard_monomial_count(gb)
    expected_mu = m * q - m + q
    assert mu == expected_mu, (m, q, mu, expected_mu, leading)
    assert Fraction(mu + 1, 2) == delta_from_N

    # The naive Morse formula is demonstrably wrong in the first reviewed
    # ramified example.
    if (m, q) == (3, 2):
        assert N == 8
        assert delta_from_N == 3
        assert N // 2 == 4
        assert delta_from_N != Fraction(N // 2, 1)

    return {
        "m": m,
        "q": q,
        "M": M,
        "n": m,
        "N": N,
        "delta": delta_from_N,
        "mu": mu,
    }


if __name__ == "__main__":
    cases = [(2, 3), (3, 2), (3, 4), (4, 3), (5, 2), (5, 4), (6, 5)]
    rows = [check_pair(m, q) for m, q in cases]
    print("PASS scoped Euler/binomial non-Morse delta conversion")
    for row in rows:
        print(row)
