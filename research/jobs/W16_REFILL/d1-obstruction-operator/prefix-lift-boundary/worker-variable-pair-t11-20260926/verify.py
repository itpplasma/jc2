"""Exact sparse-polynomial audit of one variable-P boundary-class control.

No third-party algebra package is used.  Polynomial dictionaries use integer
powers of s,t (or Laurent powers of s in the forced recursion) and Fraction
coefficients.  The pair is a complete member of the unchanged chart ring; it
is intentionally only a control, not a Keller source.
"""
from fractions import Fraction as F
from math import comb


def add(*fs):
    d = {}
    for f in fs:
        for m, c in f.items():
            d[m] = d.get(m, F(0)) + c
    return {m: c for m, c in d.items() if c}


def scale(f, a):
    return {m: c * a for m, c in f.items() if c * a}


def mul(f, g):
    d = {}
    for (i, j), a in f.items():
        for (k, l), b in g.items():
            d[i + k, j + l] = d.get((i + k, j + l), F(0)) + a * b
    return {m: c for m, c in d.items() if c}


def power(f, n):
    out = {(0, 0): F(1)}
    for _ in range(n):
        out = mul(out, f)
    return out


def deriv(f, variable):
    out = {}
    for (i, j), c in f.items():
        n = (i, j)[variable]
        if n:
            m = (i - 1, j) if variable == 0 else (i, j - 1)
            out[m] = c * n
    return {m: c for m, c in out.items() if c}


def coeff_t(f, j):
    return {i: c for (i, k), c in f.items() if k == j}


def chart_negative_powers(f, degree):
    """All literal H_j rows for chart t -> u^3 c-u^2, s -> 1/u."""
    bad = []
    for j in range(degree + 1):
        row = {}
        for (a, ell), c in f.items():
            if ell >= j:
                e = 2 * ell + j - a
                row[e] = row.get(e, F(0)) + c * (-1) ** (ell - j) * comb(ell, j)
        if any(e < 0 and c for e, c in row.items()):
            bad.append(j)
    return bad


def laurent_add(*fs):
    d = {}
    for f in fs:
        for e, c in f.items():
            d[e] = d.get(e, F(0)) + c
    return {e: c for e, c in d.items() if c}


def laurent_scale(f, a):
    return {e: c * a for e, c in f.items() if c * a}


def laurent_mul(f, g):
    d = {}
    for i, a in f.items():
        for j, b in g.items():
            d[i + j] = d.get(i + j, F(0)) + a * b
    return {e: c for e, c in d.items() if c}


def fmt(f):
    return "0" if not f else " + ".join(
        f"{c}s^{e}" for e, c in sorted(f.items(), reverse=True)
    )


# The common-root class is generated from one fixed global pair and one
# further literal source generator.  c=s^3*t+s is the fixed chart generator.
H = {(6, 3): F(1), (0, 2): F(1)}
c = {(3, 1): F(1), (1, 0): F(1)}
E = mul({(2, 1): F(1)}, power(c, 3))
P0 = add(power(H, 2), E)
Q0 = add(power(H, 3), scale(mul(H, E), F(3, 2)))
P = add(P0, {(4, 4): F(1)}, c)  # P0 + (st)^4 + c
Q = add(Q0, {(0, 1): F(1)})    # Q0 + t

assert max(j for _, j in P) == 6 and max(j for _, j in Q) == 9
assert chart_negative_powers(P, 6) == []
assert chart_negative_powers(Q, 9) == []

# Exact first-face and common-root class data; t^4 is A_2 for deg_t(P)=6.
assert coeff_t(P, 6) == {12: F(1)}
assert coeff_t(P, 5) == {6: F(2)}
assert coeff_t(Q, 9) == {18: F(1)}
assert coeff_t(Q, 8) == {12: F(3)}
assert coeff_t(P, 4) == {11: F(1), 4: F(1), 0: F(1)}
# U=1; V=(A_2-U^2)/(2s^6)=s^5/2+s^-2/2.
# Thus V_inf=u^3*V(1/u)=u^5/2+1/(2u^2): both allowed components occur.

# Check complete power rows of this actual polynomial pair.
W = add(power(Q, 2), scale(power(P, 3), -1))
bad_power = [j for j in range(6, 19) if coeff_t(W, j)]
assert bad_power == list(range(6, 17))
assert coeff_t(W, 16) == {28: F(-3)}
assert coeff_t(W, 11) == {
    31: F(-9), 28: F(-15), 26: F(-6), 24: F(F(-81, 2)),
    21: F(-6), 20: F(F(-9, 2)), 19: F(-18), 17: F(-45),
    15: F(-18), 13: F(-18),
}
assert coeff_t(W, 5) == {
    19: F(-36), 17: F(-105), 15: F(-15), 11: F(3), 10: F(-6),
    8: F(-12), 7: F(9), 6: F(-6), 4: F(-6),
}

# Exact Jacobian and both endpoint coefficients.  J is nonzero, but not constant.
J = add(mul(deriv(P, 0), deriv(Q, 1)),
        scale(mul(deriv(P, 1), deriv(Q, 0)), -1))
assert J
assert coeff_t(J, 0) == {0: F(1)}  # low endpoint a0'*b1-a1*b0'=1
assert coeff_t(J, 1) == {4: F(5), 2: F(3)}
assert coeff_t(J, 12) == {21: F(-36)}
assert len(J) == 53

# Force the unique formal Q coefficients from rows t^18 down through t^11
# for this fixed P.  These are Laurent polynomials, not a polynomial lift.
P3 = power(P, 3)
q = {9: {18: F(1)}}
for j in range(8, 1, -1):
    degree = 9 + j
    other = {}
    for a in q:
        for b in q:
            if a + b == degree:
                other = laurent_add(other, laurent_mul(q[a], q[b]))
    rhs = laurent_add(coeff_t(P3, degree), laurent_scale(other, -1))
    q[j] = {e - 18: v / 2 for e, v in rhs.items()}
    assert q[j]
    assert laurent_add(
        *[laurent_mul(q[a], q[b]) for a in q for b in q if a + b == degree]
    ) == coeff_t(P3, degree)

assert min(q[8]) >= 0 and min(q[7]) >= 0 and min(q[6]) >= 0 and min(q[5]) >= 0
assert min(q[4]) == -4  # first forced non-polynomial coefficient, at row t^13
assert min(q[3]) == -10 and min(q[2]) == -16

print("pair: P=P0+(st)^4+c, Q=Q0+t; degrees (6,9); both full H_j membership systems pass")
print("first face: A1=2s^6, B1=3s^12, U=1")
print("class: V=s^5/2+s^-2/2; V_inf=u^5/2+1/(2u^2), both finite and boundary parts nonzero")
print("actual polynomial pair: W degree 16 (required <=5); missing power rows t^16,...,t^6")
print("actual t^16 row:", fmt(coeff_t(W, 16)))
print("actual t^11 row:", fmt(coeff_t(W, 11)))
print("endpoint: J_t0=1; high defect endpoint W_t5:", fmt(coeff_t(W, 5)))
print("Jacobian: nonzero, 53 monomials; J_t1=", fmt(coeff_t(J, 1)))
print("forced power prefix t^18..t^11: exact Laurent solution; q4 first has pole s^-4")
print("forced q2:", fmt(q[2]))
print("Scope: fixed variable-P class member only; no all-order lift or source conclusion")
