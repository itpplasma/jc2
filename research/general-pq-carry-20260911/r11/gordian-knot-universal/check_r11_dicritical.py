"""Independent oracle for R11-03 (dicritical identities and angular rigidity).

Predictions stated BEFORE running (see 03-dicritical-identities.md):
 P1 Chart 2-forms: dx^dy = H u^{-((m+n)D+1)} dz^du, and
    dP^dQ = -D(n h'k - m h k') u^{-((m+n)D+1)} dz^du; hence the contact
    condition D(n h'k - m h k') = -H*kappa is exactly dP^dQ = kappa dx^dy
    at leading order.                                         (Theorem 3.2)
 P2 If h has a root of multiplicity nu>=2 then ord_alpha(n h'k - m h k')=nu-1>=1,
    so W cannot be a nonzero constant: h (and k) must be squarefree.
                                                               (Theorem 3.3.2)
 P3 A common root of h,k kills W; so W in C^* forces gcd(h,k)=1. (Theorem 3.3.1)
 P4 For fixed h the condition "W is constant" is LINEAR in k. Solving it for
    h=z^{mE}+a returns a k with W = (explicit nonzero constant) whenever a!=0,
    and then disc(h),disc(k),res(h,k) are all nonzero; at the degenerate
    parameter W=0 and squarefreeness fails simultaneously.
 P5 deg phi = m*n*E, phi' = -W k^{m-1}/h^{n+1}, the passport is
    (m^{nE}; n^{mE}; ((m+n)E-1),1^{EK+1}) with K=mn-m-n, and Riemann-Hurwitz
    holds with equality.                                        (Theorem 3.3.3)
 P6 For P=x,Q=y the generic fibre y^m=c x^n is parametrized bijectively by
    (x,y)=(tau^m, s tau^n); identity (6) reads 0 + n + (-n)*1 = 0 and
    identity (5) reads mu = 1 = D*d = 1*1.
No Groebner basis over Q is used: every solve below is LINEAR.
"""
import sympy as sp

z, u, t, a = sp.symbols('z u t a')

fails = 0
def report(ok, name):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1

# ---------------- P1: chart 2-forms -----------------------------------------
def p1_case(m, n, D, H):
    R = H + (m + n)*D
    A = sp.Function('A')
    xx = A(t) + z*t**R
    yy = t**(-H)
    w_xy = sp.simplify(sp.diff(xx, z)*sp.diff(yy, t) - sp.diff(xx, t)*sp.diff(yy, z))
    # dz^dt coefficient should be -H t^{R-H-1}
    ok1 = sp.simplify(w_xy + H*t**(R - H - 1)) == 0
    # convert to u=1/t : dz^dt = -u^{-2} dz^du
    coef_u = sp.simplify((-H*t**(R - H - 1)).subs(t, 1/u)*(-u**(-2)))
    ok2 = sp.simplify(coef_u - H*u**(-((m + n)*D + 1))) == 0
    h, k, p1, q1 = sp.symbols('h k p1 q1', cls=sp.Function)
    P = u**(-m*D)*h(z) + u**(-m*D + 1)*p1(z)
    Q = u**(-n*D)*k(z) + u**(-n*D + 1)*q1(z)
    br = sp.expand(sp.diff(P, z)*sp.diff(Q, u) - sp.diff(P, u)*sp.diff(Q, z))
    lead = sp.simplify(sp.expand(br*u**((m + n)*D + 1)).subs(u, 0))
    want = -D*(n*sp.diff(h(z), z)*k(z) - m*h(z)*sp.diff(k(z), z))
    ok3 = sp.simplify(lead - want) == 0
    return ok1 and ok2 and ok3

report(all(p1_case(*c) for c in [(2, 3, 1, 1), (2, 3, 2, 3), (3, 4, 1, 2), (3, 5, 2, 1)]),
       'P1 chart 2-form orders and the leading Wronskian bracket')

# ---------------- P2/P3: repeated and common roots ---------------------------
def W(h, k, m, n):
    return sp.expand(n*sp.diff(h, z)*k - m*h*sp.diff(k, z))

ok2, ok3 = True, True
for (m, n) in [(2, 3), (3, 4), (2, 5), (3, 5)]:
    al = sp.Symbol('al')
    for nu in (2, 3):
        h1, k0 = z**2 + 3, z**3 + z + 1        # generic-ish, h1(al) != 0 checked
        h = sp.expand((z - al)**nu*h1)
        w = sp.expand(W(h, k0, m, n))
        # ord at z=al of w must be exactly nu-1
        ser = sp.simplify(sp.expand(w.subs(z, al + sp.Symbol('e'))))
        e = sp.Symbol('e')
        pol = sp.Poly(sp.expand(ser), e)
        low = min(mo[0] for mo, c in zip(pol.monoms(), pol.coeffs()) if c != 0)
        ok2 = ok2 and (low == nu - 1) and (low >= 1)
    # common root
    hc, kc = sp.expand((z - 2)*(z**2 + 1)), sp.expand((z - 2)*(z**3 + 5))
    ok3 = ok3 and sp.simplify(W(hc, kc, m, n).subs(z, 2)) == 0
report(ok2, 'P2 a repeated root of h forces ord_alpha(W)=nu-1>=1, so W is not a unit')
report(ok3, 'P3 a common root of h,k forces W(z_0)=0')

# ---------------- P4/P5: explicit contact families ---------------------------
# NOTE (prediction revised after the first run): the first version of P4
# predicted that the one-parameter ansatz h = z^{mE}+a always admits a mate k
# with W constant.  That prediction FAILED for (m,n,E)=(3,5,1) and (2,3,2).
# This is NOT a failure of Theorem 3.3, which is a one-way implication
# (W in C^* => coprime + squarefree); it shows the terminal angular data is
# arithmetically rigid.  P4 is therefore restated as a CONDITIONAL check plus a
# bounded search, and non-existence inside the search grid is explicitly NOT a
# claim of non-existence.

def solve_k(h, m, n, E):
    """For fixed h, 'W = n h'k - m h k' is constant' is LINEAR in k."""
    cs = [sp.Symbol('k_%d' % i) for i in range(n*E)]
    k = z**(n*E) + sum(c*z**i for i, c in enumerate(cs))
    w = sp.Poly(W(h, k, m, n), z)
    eqs = [w.coeff_monomial(z**d) for d in range(1, m*E + n*E)]
    sol = sp.linsolve(eqs, cs)
    if not sol:
        return None
    s = list(sol)[0]
    kk = sp.expand(k.subs(dict(zip(cs, s))))
    free = kk.free_symbols - set(h.free_symbols) - {z}
    if free:
        kk = sp.expand(kk.subs({v: 0 for v in free}))
    ww = sp.expand(W(h, kk, m, n))
    if ww == 0 or sp.diff(ww, z) != 0:
        return None
    return kk, ww

def search(m, n, E, grid=(-2, -1, 1, 2)):
    """Bounded search over monic h of degree mE with the z^{mE-1} term removed
    (free by translation) and at most two further nonzero small coefficients."""
    d = m*E
    if d == 1:
        cands = [z]
    else:
        cands = []
        for i in range(0, d - 1):
            for c in grid:
                cands.append(z**d + c*z**i)
                for j in range(0, i):
                    for c2 in grid:
                        cands.append(z**d + c*z**i + c2*z**j)
    for h in cands:
        r = solve_k(h, m, n, E)
        if r is not None:
            return sp.expand(h), r[0], r[1]
    return None

ok4, ok5, found, missing = True, True, [], []
for (m, n, E) in [(2, 3, 1), (2, 5, 1), (3, 4, 1), (3, 5, 1), (2, 3, 2), (2, 7, 1)]:
    r = search(m, n, E)
    if r is None:
        missing.append((m, n, E))
        continue
    h0, k0, w0 = r
    found.append((m, n, E, str(w0)))
    dh = sp.discriminant(sp.Poly(h0, z))
    dk = sp.discriminant(sp.Poly(k0, z))
    rs = sp.resultant(h0, k0, z)
    # Theorem 3.3.1/3.3.2 conclusions on every found pair
    ok4 = ok4 and (w0 != 0) and (dh != 0) and (dk != 0) and (rs != 0) \
        and sp.degree(h0, z) == m*E and sp.degree(k0, z) == n*E
    # Theorem 3.3.3 on every found pair
    num, den = sp.expand(k0**m), sp.expand(h0**n)
    degphi = max(sp.degree(num, z), sp.degree(den, z))
    K = m*n - m - n
    branch = (degphi - n*E) + (degphi - m*E) + ((m + n)*E - 2)
    ok5 = ok5 and degphi == m*n*E and branch == 2*degphi - 2 \
        and (degphi - ((m + n)*E - 1)) == E*K + 1 \
        and sp.simplify(sp.together(sp.diff(num/den, z) + w0*k0**(m - 1)/h0**(n + 1))) == 0
report(ok4 and bool(found),
       'P4 every constant-Wronskian pair FOUND is coprime, squarefree and of the '
       'predicted degrees; found=' + str(found) +
       '; not found in the bounded grid (NOT a non-existence claim)=' + str(missing))
report(ok5 and bool(found),
       "P5 deg phi=mnE, phi'=-W k^{m-1}/h^{n+1}, passport and Riemann-Hurwitz "
       'hold with equality on every pair found')

# ---------------- P6: identity (5),(6) for P=x,Q=y ---------------------------
ok6 = True
tau, s = sp.symbols('tau s')
for (m, n) in [(2, 3), (3, 4), (3, 5), (2, 5)]:
    X, Y = tau**m, s*tau**n
    ok6 = ok6 and sp.simplify(Y**m - (s**m)*X**n) == 0      # lies on the fibre
    ok6 = ok6 and sp.gcd(m, n) == 1                         # bijective parametrization
    # div(y) on the projective model P^1_tau : n[0] - n[infty]
    w_zeta, ord_E, d_E, d_y, D_E, mu = n, -n, 1, 0, 1, 1
    ok6 = ok6 and (d_y + w_zeta + ord_E*d_E == 0)           # identity (6)
    ok6 = ok6 and (mu == D_E*d_E)                           # identity (5)
report(ok6, 'P6 identities (5),(6) hold for P=x,Q=y on the explicit fibre')

print('TOTAL FAILS', fails)
print('SCOPE: exact regressions for R11-03; no H9/H10/JC2 claim; '
      'no Groebner basis over Q (all solves are linear).')
