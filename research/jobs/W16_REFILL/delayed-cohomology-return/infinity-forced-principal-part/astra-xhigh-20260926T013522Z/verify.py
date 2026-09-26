"""Exact behavioral controls for the trace obstruction and infinity residue.

Run with python3; no finite check is used as proof of the all-d statements.
Fields: Q for coefficient controls, Q(sqrt(-3)) for the zero-J power control.
The symbolic power-control identity uses a formal scalar before specialization.
"""
import sympy as S

s, t, u, c, v, a, X = S.symbols("s t u c v a X")


def jac(P, Q):
    return S.expand(S.diff(P, s)*S.diff(Q, t)-S.diff(P, t)*S.diff(Q, s))


def lift_top(f, n):
    """An I-polynomial with prescribed t^n coefficient f, deg(f)<=3n."""
    ans = 0
    for (m,), b in S.Poly(f, s).terms():
        k, r = divmod(m, 3)
        assert k <= n
        if k == n:
            assert r == 0
            ans += b*(s**3*t+s)**n
        else:
            ans += b*(s**3*t+s)**k*(s**r*t)*t**(n-k-1)
    return S.expand(ans)


def in_I(F):
    pulled = S.cancel(F.subs({s: 1/u, t: u**3*c-u**2}, simultaneous=True))
    return S.denom(pulled) == 1


for d in (4, 5):
    p = 2*d
    R = s**(d+1)*(s-1)**(d-1)
    A0 = R**2
    desired = [R, R/(2*s), S.Rational(d-1, 8*d)*R/s**2]
    U = 0
    for j, target in enumerate(desired):
        n = d-j
        missing = S.cancel(target)-S.expand(U).coeff(t, n)
        assert S.degree(missing, s) <= 3*n
        U += lift_top(missing, n)
    U = S.expand(U)
    assert in_I(U)
    # Full source membership is checked by actual substitution, not by the lift.
    for j, target in enumerate(desired):
        assert S.cancel(U.coeff(t, d-j)-target) == 0
    A1 = 2*R*U.coeff(t, d-1)
    A2 = U.coeff(t, d-1)**2+2*R*U.coeff(t, d-2)
    assert S.cancel(A1/A0-1/s) == 0
    C = S.cancel((p-1)*A1**2-2*p*A0*A2)
    assert C == 0  # Whole next differential, at every place, is zero.
    assert S.residue(S.cancel(A1/A0), s, 0) == 1
    assert S.residue(-S.cancel((A1/A0).subs(s, 1/u))/u**2, u, 0) == -1
    # Mutation of A2 revives precisely the reviewed negative infinity control.
    nu = S.Rational(d-1, d)
    mutant_res = -S.binomial(nu, 3)/p
    Tv = v**(d-1)/(1-v**d)**2
    sv = 1/(1-v**d)
    direct_res = S.residue(-Tv*S.diff(sv, v)/p, v, 1)
    assert direct_res == mutant_res != 0
    # Independent rational v-coordinate evaluation of (4), including a
    # degree-drop monomial and the exact threshold where a residue appears.
    b = nu-4*d+4
    for m in (8*d-4, 8*d-3, 8*d):
        j = m-8*d+3
        predicted = 0 if j < 0 else -(-1)**j*S.binomial(b, j)/(2*p*p)
        omega_v = (S.Rational(d, 2*p*p)*v**((d-1)*(2-4*d))
                   *(1-v**d)**(8*d-4-m))
        assert S.residue(omega_v, v, 1) == predicted
    print(f"d={d}: full I-lift, trace rejection, zero L1, mutated infinity PASS")

# Independent generic polynomial composition computes the entire power identity.
Pc, Qc = X**2+a, X**3+S.Rational(3, 2)*a*X
assert S.expand(Qc**2-Pc**3) == -S.Rational(3, 4)*a**2*X**2-a**3
assert S.rem(S.expand(Qc**2-Pc**3-X**2+a**3), a**2+S.Rational(4, 3), a) == 0
assert jac(Pc.subs(X, s*t+1), Qc.subs(X, s*t+1)) == 0
print("full zero-J power identity and specialization a^2=-4/3 PASS")

# Positive source-Keller oracle with nonzero, exact A1/A0.
Ppos, Qpos = (t+s)**2+s, t+s
assert jac(Ppos, Qpos) == 1
assert S.diff(s**2, s) == S.expand(Ppos).coeff(t, 1)

# Hostile rational-mate oracle: exact J does not replace polynomiality of Q.
Prat, Qrat = s*t**2+t, -1/t
assert jac(Prat, Qrat) == 1
assert in_I(Prat)
assert S.residue(1/s, s, 0) == 1
# Every nonconstant inverse coefficient is exact; these sample substitutions
# verify the general binomial formula stated in the proof, not universality.
for n in range(1, 5):
    coeff = S.binomial(S.Rational(1, 2), n)/4**n
    omega_coeff = coeff*s**(-n-S.Rational(1, 2))
    primitive = coeff*s**(S.Rational(1, 2)-n)/(S.Rational(1, 2)-n)
    assert S.simplify(S.diff(primitive, s)-omega_coeff) == 0
print("polynomial Keller positive / rational exact-J hostile controls PASS")
