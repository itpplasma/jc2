#!/usr/bin/env python3
"""Independent Opus oracle for r4-alpha1-residual-emptiness-gpt-6-astra-pro-20260914.md.

Everything is computed from definitions (direct Jacobians, direct binomial
expansion, direct pole-order extraction), never from the note's formulas.
Sections: O1 chain rule (2.2); O2 leading-weight bracket (3.3)/(3.2) on an
explicit Laurent pair at b=4 and b=3; O3 b=3 profile quadratic, roots and
all-j resultant from the binomial definition; O4 the generic face Jacobian
identity behind Theorem 6.1's converse; O5 own enumeration of central orders
versus the label set (5.1); O6 hostile controls (Abhyankar, S1 rational-G
face, composition, automorphism).
"""
import itertools, math, random, sys, time
import sympy as S

r, w, t, v, u, z, x = S.symbols('r w t v u z x')
eps, kap, alpha = S.symbols('epsilon kappa alpha')
FAILS = 0
def check(name, cond):
    global FAILS
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        FAILS += 1
def jac(f, g, a, b):
    return S.expand(S.diff(f, a)*S.diff(g, b) - S.diff(f, b)*S.diff(g, a))

# ---------- O1: chain rule (2.2) is a general identity ----------
random.seed(7)
def randpoly(dr, dw):
    return sum(random.randint(-3, 3)*r**i*w**j for i in range(dr+1) for j in range(dw+1))
for b in (3, 4, 5):
    M = eps*v**b
    F, G = randpoly(3, 4), randpoly(4, 3)
    sub = {r: t/M, w: v + alpha}
    lhs = jac(F.subs(sub, simultaneous=True), G.subs(sub, simultaneous=True), t, v)
    rhs = S.expand(jac(F, G, r, w).subs(sub, simultaneous=True)/M)
    check(f'O1 chain rule J_tv = J_rw/M, b={b}', S.simplify(lhs - rhs) == 0)
# with the source: -kappa(r+w)^(b-2)/M = eta v^-B (t+M(v+alpha))^(b-2)
for b in (3, 4, 6):
    M = eps*v**b
    eta = -kap*eps**(-(b-1))
    src = (-kap*(r+w)**(b-2)).subs({r: t/M, w: v+alpha}, simultaneous=True)/M
    check(f'O1 source form (2.2), b={b}',
          S.simplify(src - eta*v**(-b*(b-1))*(t + M*(v+alpha))**(b-2)) == 0)

# ---------- O2: leading-weight bracket from an explicit Laurent pair ----------
def top_weight_part(J, lam, var):
    """Split a Laurent polynomial in (t,var) by weight p + i*lam (t^i var^-p); return top part."""
    P = S.Poly(S.expand(J*var**300), t, var)
    parts = {}
    for (i, pv), c in P.terms():
        wgt = (300 - pv) + i*lam
        parts[wgt] = parts.get(wgt, 0) + c*t**i*var**(pv-300)
    top = max(parts)
    return top, S.expand(parts[top])
# b=4 label (a,c,e,P,Q)=(1,2,0,11,1): (m,n)=(5,9), lambda=1, K=4, L=7; random lower-weight junk added
b, m, n, lam = 4, 5, 9, S.Integer(1)
xs = S.symbols('x1:5'); bs = S.symbols('beta1:8')
f = z**m + sum(xs[h-1]*z**(m-h) for h in range(1, 5))
g = z**n + sum(bs[h-1]*z**(n-h) for h in range(1, 8))
Fh = t**m + sum(xs[h-1]*v**(-h)*t**(m-h) for h in range(1, 5)) + 3*v**(-1)*t + 2*t**3 + 5
Gh = t**n + sum(bs[h-1]*v**(-h)*t**(n-h) for h in range(1, 8)) + v**(-3)*t**4 - 7*v**(-6)*t + t
mu = n*lam
top, part = top_weight_part(jac(Fh, Gh, t, v), lam, v)
W_direct = S.expand(part.subs(t, z/v).subs(v, 1))
W_pred = S.expand(lam*(m*f*S.diff(g, z) - n*S.diff(f, z)*g))
check('O2 b=4 leading weight = (m-1)lam+mu+1', top == (m-1)*lam + mu + 1)
check("O2 b=4 leading bracket = lam(m f g' - n f' g)", S.expand(W_direct - W_pred) == 0)
# b=3, (m,n)=(5,7), lambda=1/2: v=s^2, z=t s, s-weights doubled
s = S.symbols('s')
b, m, n = 3, 5, 7
x1, x2 = S.symbols('x1 x2'); b1, b2, b3 = S.symbols('b1 b2 b3')
f = z**5 + x1*z**3 + x2*z
g = z**7 + b1*z**5 + b2*z**3 + b3*z
Fh = t**5 + x1*v**(-1)*t**3 + x2*v**(-2)*t + 4*t**4 + v**(-1)*t**2
Gh = t**7 + b1*v**(-1)*t**5 + b2*v**(-2)*t**3 + b3*v**(-3)*t + 2*v**(-2)*t**2 + v**(-1)
J = jac(Fh, Gh, t, v).subs(v, s**2)
top, part = top_weight_part(J, S.Integer(1), s)
W_direct = S.expand(part.subs(t, z/s).subs(s, 1))
W_pred = S.expand(S.Rational(1, 2)*(m*f*S.diff(g, z) - n*S.diff(f, z)*g))
check('O2 b=3 leading s-weight = 2((m-1)/2 + 7/2 + 1)', top == 13)
check("O2 b=3 leading bracket = lam(m f g' - n f' g)", S.expand(W_direct - W_pred) == 0)
# and the identity behind (3.5)/(4.1): W is divisible by z^(a+c-1) with coefficient lam(mc-na) f_a g_c
Wz = S.Poly(W_pred, z)
check('O2 W vanishes below z^(a+c-1) (a=c=1)', all(Wz.coeff_monomial(z**k) == 0 for k in range(0, 1)))
check('O2 z^1 coefficient of W = lam(mc-na) x2 b3', S.expand(Wz.coeff_monomial(z) - S.Rational(1,2)*(5*1-7*1)*x2*b3) == 0)

# ---------- O3: b=3 profile from the binomial definition ----------
jj = S.symbols('j', positive=True, integer=True)
nu = (3*jj + 1)/(2*jj + 1)
A = 1 + x1*u + x2*u**2
ser = S.series(A**nu, u, 0, 7).removeO()
beta = [S.expand(ser.coeff(u, h)) for h in range(7)]
# note (7.1): with x1=1, x = x2: beta4 = 0  <=>  x^2+(nu-2)x+(nu-2)(nu-3)/12 = 0
q71 = x**2 + (nu-2)*x + (nu-2)*(nu-3)/12
b4 = beta[4].subs({x1: 1, x2: x})
check('O3 beta4 proportional to (7.1) quadratic', S.simplify(b4/q71 - nu*(nu-1)/2) == 0)
rp = ((jj+1) + S.sqrt((jj+1)/3))/(2*(2*jj+1)); rm = ((jj+1) - S.sqrt((jj+1)/3))/(2*(2*jj+1))
check('O3 x_+ root of beta4', S.simplify(b4.subs(x, rp)) == 0)
check('O3 x_- root of beta4', S.simplify(b4.subs(x, rm)) == 0)
check('O3 j=2 roots {1/5,2/5}', {rp.subs(jj, 2), rm.subs(jj, 2)} == {S.Rational(1,5), S.Rational(2,5)})
res = S.resultant(b4, beta[5].subs({x1: 1, x2: x}), x)
res_note = jj**4*(jj+1)**2*(3*jj+1)**4*(3*jj+2)*(4*jj+1)/(43200*(2*jj+1)**14)
check('O3 all-j resultant Res_x(beta4,beta5) matches note', S.simplify(S.factor(res) - res_note) == 0)
check('O3 resultant has no positive integer root', all(S.factor(res).subs(jj, k) != 0 for k in range(1, 30)))
check('O3 x1=0 forces beta4 = C(nu,2) x2^2 != 0', S.simplify(beta[4].subs(x1, 0) - S.binomial(nu, 2)*x2**2) == 0)
# eta = m*C*beta_N with C=5, N=5: check the ODE coefficient directly at j=2, x1=1, x=1/5
j0 = 2; m0, n0 = 5, 7
A0 = 1 + u + S.Rational(1,5)*u**2
B0 = sum(S.series(A0**S.Rational(n0, m0), u, 0, 4).removeO().coeff(u, h)*u**h for h in range(4))
lhs = S.expand(n0*S.diff(A0, u)*B0 - m0*A0*S.diff(B0, u))
b5 = S.series(A0**S.Rational(n0, m0), u, 0, 6).removeO().coeff(u, 5)
check('O3 nA\'B - mAB\' = m*N*beta_N u^(N-1) at j=2 (P=1)', S.expand(lhs - m0*5*b5*u**4) == 0)

# ---------- O4: generic face Jacobian identity (Theorem 6.1 converse) ----------
def face_identity(b, a, c, e, P, Q):
    K = (b*a - e)//P; L = (b*c - 1 + e)//P; N = K + L
    m, n = K*Q + a, L*Q + c
    xs = [S.Integer(1)] + list(S.symbols(f'x1:{K+1}'))
    bs = [S.Integer(1)] + list(S.symbols(f'y1:{L+1}'))
    Ff = sum(xs[h]*eps**(m-h*Q)*r**(m-h*Q)*v**(b*(m-h*Q)-h*P) for h in range(K+1))
    Gf = sum(bs[h]*eps**(n-h*Q)*r**(n-h*Q)*v**(b*(n-h*Q)-h*P) for h in range(L+1))
    Au = sum(xs[h]*u**h for h in range(K+1)); Bu = sum(bs[h]*u**h for h in range(L+1))
    ode = S.expand(n*S.diff(Au, u)*Bu - m*Au*S.diff(Bu, u))
    uval = eps**(-Q)*r**(-Q)*v**(-(b*Q+P))
    pred = S.expand(P*eps**(b-1)*r**(b-2)*(ode/u**(N-1)).subs(u, uval))
    ok = S.expand(jac(Ff, Gf, r, v) - pred) == 0
    poly = all(ex >= 0 for h in range(1, K+1) for ex in [b*(m-h*Q)-h*P]) and \
           all(b*(n-h*Q)-h*P >= 0 for h in range(1, L+1))
    return ok, poly, (m, n, K, L, N)
for lab in [(3,1,1,1,1,2), (4,1,2,0,1,1), (4,1,2,1,1,2), (8,2,5,1,5,1), (5,2,2,1,1,1), (5,1,3,0,1,1)]:
    ok, poly, info = face_identity(*lab)
    check(f'O4 J(Fface,Gface) = P eps^(b-1) r^(b-2) [nA\'B-mAB\']/u^(N-1), label {lab} -> {info}', ok)
    check(f'O4 faces polynomial, label {lab}', poly)

# ---------- O5: own enumeration of (4.1) versus the label set (5.1) ----------
def direct_central(b, m, n):
    """All (a,c,e) with a,c>=1, a+c=b-1, tied integrality, e=b a-(m-a)lam in {0,1},
    b c-(n-c)lam = 1-e, computed straight from lam = C/(m+n-b+1)."""
    C = b*(b-1) - 1
    lam = S.Rational(C, m+n-b+1)
    out = set()
    for a in range(1, m):
        c = b - 1 - a
        if not (1 <= c < n): continue
        if not ((m-a)*lam).is_integer or not ((n-c)*lam).is_integer: continue
        e = b*a - (m-a)*lam; e2 = b*c - (n-c)*lam
        if e in (0, 1) and e2 == 1 - e:
            out.add((a, c, int(e)))
    return out
def labels_51(b, m, n):
    C = b*(b-1) - 1
    out = set()
    for a in range(1, b-1):
        c = b - 1 - a
        for e in (0, 1):
            for P in S.divisors(C):
                if (b*a - e) % P or (b*c - 1 + e) % P: continue
                K, L = (b*a - e)//P, (b*c - 1 + e)//P
                if K < 1 or L < 1: continue
                if (m - a) % K or (n - c) % L: continue
                Q = (m - a)//K
                if Q < 1 or Q != (n - c)//L or math.gcd(P, Q) != 1: continue
                out.add((a, c, e))
    return out
t0 = time.time(); agree = True; fam = {}
for b in range(3, 12):
    for m in range(2, 61):
        for n in range(m+1, 61):
            if math.gcd(m, n) != 1 or b > m + n: continue
            d = direct_central(b, m, n); l = labels_51(b, m, n)
            if d != l: agree = False; print('MISMATCH', b, m, n, d, l)
            if d: fam.setdefault(b, []).append((m, n))
check('O5 direct central orders == (5.1) labels, b=3..11, m<n<=60', agree)
check('O5 b=3 residual pairs are exactly (2q+1,3q+1)', fam[3] == [(2*q+1, 3*q+1) for q in range(1, 20)])
check('O5 b=4 smallest pairs', sorted(fam[4])[:4] == [(5, 9), (7, 18), (9, 16), (13, 23)])
check('O5 b=8 keeps (5,13) with b>m', (5, 13) in fam[8])
check('O5 no m=2 pair survives at any b', all(m != 2 for b in fam for (m, n) in fam[b]))
check('O5 H2(ii) S1 (4,13), S2 (5,12), D2 (8,9) excluded at b=3', all(p not in fam[3] for p in [(4,13),(5,12),(8,9)]))
print(f'O5 enumeration {time.time()-t0:.1f}s; surviving pairs per b:', {b: len(fam[b]) for b in fam})

# ---------- O6: hostile controls ----------
Cx = r**2*v*(v+1)**3; Dx = r*v*(v+1)
check('O6 Abhyankar dC^dD = C dx^dy', S.expand(jac(Cx, Dx, r, v) - Cx) == 0)
check('O6 Abhyankar source is not -kappa(r+v)^(b-2) for any b (not a power of a linear form)',
      not any(S.factor(jac(Cx, Dx, r, v)).is_Pow for _ in [0]) and S.degree(jac(Cx,Dx,r,v), v) > 0)
H = r*v**3 + r + 1
check('O6 composition J(H^2,H^3)=0', jac(H**2, H**3, r, v) == 0)
Pa = r + v**3; Qa = v + Pa**2
check('O6 automorphism J=1 constant, not shifted source', jac(Pa, Qa, r, v) == 1)
# S1 face at b=3, (m,n)=(4,13): the leading source is satisfied by a RATIONAL G.
b0, m0, n0 = 3, 4, 13
nu0 = S.Rational(n0, m0)
A1 = 1 + u          # x1 = 1, K=1, Q=3, P=1 (lambda=1/3)
Bser = S.series(A1**nu0, u, 0, 6).removeO()
Bp = sum(Bser.coeff(u, h)*u**h for h in range(5))   # L=4
Ff = sum(A1.coeff(u, h)*eps**(m0-3*h)*r**(m0-3*h)*v**(3*(m0-3*h)-h) for h in range(2))
Gf = sum(Bp.coeff(u, h)*eps**(n0-3*h)*r**(n0-3*h)*v**(3*(n0-3*h)-h) for h in range(5))
Jf = jac(Ff, Gf, r, v)
check('O6 S1 (4,13) face satisfies the leading source J = const * r', S.simplify(Jf/r).free_symbols <= {eps})
check('O6 S1 (4,13) face has G with a v-pole (excluded only by G descent)', not Gf.is_polynomial(v))
check('O6 S1 (4,13) F face is polynomial', Ff.is_polynomial(r, v))
# f+alpha*w completion control: not polynomial-descended, (2.1) may not be applied
print('O6 f+alpha*w: outside the literal descent hypothesis H1; not applicable, noted.')

print('TOTAL FAILS', FAILS)
sys.exit(1 if FAILS else 0)
