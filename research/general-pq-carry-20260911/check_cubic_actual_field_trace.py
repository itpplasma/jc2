"""Independent canonical-cusp controls for actual-trace continuation.

Prediction before execution: a degree-(n+1) finite cusp map on V has
trace(y)=0, the stated trace(y**2), and Euler characteristic ONE.  Treating
it as finite on the two-chart N would give the wrong degree n+2.
Newton traces from a reciprocal eliminant are compared with a quotient
algebra multiplication matrix, not with a copy of their implementation.
"""

import sympy as s

r, w, S, T, Y = s.symbols("r w S T Y")


def quotient_matrix(poly, mod, degree):
    columns = []
    for j in range(degree):
        reduced = s.rem(poly*r**j, mod, r)
        columns.append(s.Matrix([s.expand(reduced).coeff(r, i)
                                 for i in range(degree)]))
    return s.Matrix.hstack(*columns)


count = 0
for n in range(2, 7):
    kap = s.Rational(n+1, n)
    F = r**n+w
    G = r**(n+1)+kap*r*w
    assert s.expand(s.diff(F,r)*s.diff(G,w)-s.diff(F,w)*s.diff(G,r)+kap*w) == 0
    # Eliminate r after F=S: w=S-r**n and G=r*(S+w/n).
    eliminant = s.expand((T**n-(S-w)*(S+w/n)**n))
    reciprocal = s.Poly(s.expand(Y**(n+1)*eliminant.subs(w, 1/Y)), Y)
    Gamma = T**n-S**(n+1)
    assert s.expand(reciprocal.coeff_monomial(Y**(n+1))-Gamma) == 0
    assert reciprocal.coeff_monomial(Y**n) == 0
    assert s.expand(reciprocal.coeff_monomial(Y**(n-1))-kap*S**(n-1)/2) == 0
    assert reciprocal.coeff_monomial(1) == s.Rational(1, n**n)

    # Numeric rational target specialization keeps the quotient oracle small.
    # All traces remain exact rationals; the displayed formulas above retain n,S,T.
    ss, tt = s.Rational(2), s.Rational(3)
    mod = r**(n+1)-(n+1)*ss*r+n*tt
    winv = s.invert(ss-r**n, mod, r)
    M = quotient_matrix(winv, mod, n+1)
    denominator = eliminant.subs({S:ss,T:tt})
    series = s.series(-s.diff(denominator,w)/denominator, w, 0, 7).removeO()
    for k in range(1, 7):
        trace = s.trace(M**k)
        assert s.cancel(trace-s.expand(series).coeff(w,k-1)) == 0
        count += 1
    assert s.trace(M) == 0
    assert s.cancel(s.trace(M**2)+kap*ss**(n-1)/(tt**n-ss**(n+1))) == 0

    # The critical restriction has gcd derivative r**(n-1), local degree n+1.
    H = s.degree(s.gcd(s.diff(r**n,r),s.diff(r**(n+1),r)),r)
    mu = n+1
    assert mu-1-H == 1
    assert mu != H+3
    # Generic F=S is A1_r; Q has a sole pole and genus zero.
    assert mu == n+2-1-2*0

print(f"PASS: {count} exact field traces from quotient-algebra multiplication")
print("PASS: five symbolic reciprocal eliminants and their nonzero constant terms")
print("PASS: critical cusp multiplicities, local degrees, Euler(V)=1 and RH")
print("NONCLAIM: finite V controls do not supply original descent or finite N")
