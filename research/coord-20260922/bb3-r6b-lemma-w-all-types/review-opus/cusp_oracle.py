"""Reviewer oracle for claim (4): different code path from cusp410.py.
(i) cusp type by the divided-difference route: U=t+s, V=ts, solve Dp(U,V)=0 for V(U), ord_U Dq(U,V(U)) = m,
    and N = 1+2m since U ~ -A t^2 and t-s ~ 2t.  (ii) special infinity in the literal q-root frame:
    u = q^(-1/10), first odd exponent j of u^4 p(t(u)).  (iii) birationality: q(t)-y over the 4 roots of
    p(t)=x0 gives 4 distinct values (resultant in y squarefree of degree 4), at two rational x0."""
import sympy as sp
t, U, V, T, u, y = sp.symbols('t U V T u y')
R = sp.Rational
curves = {
 9: (R(3,2), R(5,3), "7*t**10/4 + 63*t**9/16 + 8*t**8 + 4*t**7 + 2*t**6 + 120*t**5/161 + 2*t**4 + 1269*t**3/805 + 846*t**2/805"),
 11: (R(1,2), R(2,7), "7*t**10/4 + 245*t**9/32 + t**8/2 + 5*t**7/2 + 131403*t**6/4928 + 6973*t**5/176 + t**4 - 47579*t**3/704 - 47579*t**2/352"),
 13: (R(4,9), R(3,7), "5*t**10/2 + 175*t**9/27 + t**8/4 - 76279*t**7/4878 - 16811473*t**6/263412 - 1762481*t**5/29268 + 8*t**4 + 13794263*t**3/175608 + 13794263*t**2/78048"),
}
def dd(poly):  # divided difference (f(t)-f(s))/(t-s) as polynomial in U=t+s, V=ts
    s = sp.symbols('s')
    d = sp.cancel((poly.subs(t, t) - poly.subs(t, s)) / (t - s))
    d = sp.Poly(sp.expand(d), t, s)
    # express symmetric polynomial in U,V via elementary symmetric reduction
    from sympy.polys.polyfuncs import symmetrize
    sym, rem, = symmetrize(d.as_expr(), t, s, formal=True)[:2]
    assert rem == 0
    return sym
for N, (A, B, qs) in curves.items():
    p = t**2 + A*t**3 + B*t**4; q = sp.sympify(qs, locals={'t': t})
    from sympy.polys.polyfuncs import symmetrize
    s = sp.symbols('s')
    def to_UV(f):
        d = sp.expand(sp.cancel((f - f.subs(t, s)) / (t - s)))
        e, rem, defs = symmetrize(d, t, s, formal=True)
        assert rem == 0
        sub = {defs[0][0]: U, defs[1][0]: V}
        return sp.expand(e.subs(sub))
    Dp, Dq = to_UV(p), to_UV(q)
    Vsol = sp.solve(sp.Eq(Dp, 0), V); assert len(Vsol) == 1
    ser = sp.series(Dq.subs(V, Vsol[0]), U, 0, 12).removeO()
    m = min(sp.Poly(ser, U).monoms())[0] if ser != 0 else None
    # (ii) literal q-root frame at infinity via own truncated power series over QQ; t = 1/T
    from fractions import Fraction as Fr
    L = 10
    c10 = sp.Poly(q, t).LC()
    Qc = [Fr(str(sp.Poly(q, t).coeff_monomial(t**(10 - i)) / c10)) for i in range(11)] + [Fr(0)] * L
    Pc = [Fr(str(sp.Poly(p, t).coeff_monomial(t**(4 - i)))) for i in range(5)] + [Fr(0)] * L
    Qc, Pc = Qc[:L], Pc[:L]
    def mul(a, b):
        r = [Fr(0)] * L
        for i in range(L):
            if a[i]:
                for k in range(L - i): r[i + k] += a[i] * b[k]
        return r
    def comp(f, g):  # f(g), g[0]=0
        r = [Fr(0)] * L; pk = [Fr(1)] + [Fr(0)] * (L - 1)
        for k in range(L):
            r = [x + f[k] * z for x, z in zip(r, pk)]; pk = mul(pk, g)
        return r
    def powser(f, al):  # f^al, f[0]=1, via f' g = al f g' recurrence
        g = [Fr(1)] + [Fr(0)] * (L - 1)
        for n in range(1, L):
            s_ = sum((al * k - (n - k)) * f[k] * g[n - k] for k in range(1, n + 1))
            g[n] = s_ / n
        return g
    uvar = [Fr(0), Fr(1)] + [Fr(0)] * (L - 2)
    Tu = uvar[:]
    for _ in range(L + 1):
        Tu = mul(uvar, powser(comp(Qc, Tu), Fr(1, 10)))          # T = u Q(T)^(1/10)
    ratio = powser([x for x in Tu[1:]] + [Fr(0)], Fr(-4))        # (u/T)^4 = (T/u)^(-4)
    up = mul(comp(Pc, Tu), ratio)                                # u^4 p = P(T) (u/T)^4
    oddc = [(k, up[k]) for k in (1, 3, 5, 7)]
    jj = next((k for k, c in oddc if c != 0), None)
    # (iii) birationality at two x0
    bir = []
    for x0 in (R(2, 3), R(-5, 11)):
        res = sp.Poly(sp.resultant(p - x0, q - y, t), y)
        bir.append((res.degree(), sp.degree(sp.gcd(res, res.diff(y)), y)))
    print(f"N={N}: ord_U Dq = {m} -> cusp (2,{1+2*m}); u^4p odd coeffs {[(k, 'zero' if c == 0 else 'nonzero') for k, c in oddc]} -> j={jj}, a2=20-j={20-jj}; "
          f"q(t)-y over p=x0: (deg, deg gcd(res,res')) = {bir}")
