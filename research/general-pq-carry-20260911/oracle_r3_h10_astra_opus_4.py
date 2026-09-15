"""Independent SymPy oracle for the H10 round-4 note (fourth review, Opus).
Computes from definitions, not from the note's formulas:
 O1 residue change-of-variable identity (24) for random phi, B;
 O2 end-to-end: for random f, decide solvability of (19) for g in C[z,1/z][[delta]]
    through order E+R by direct linear algebra, and compare with the tower test
    "T_r in image of P -> P' - Lambda_r (A'/A) P on Laurent polynomials", r<=R;
 O3 Theorem 8 codimension at the H5 numbers (H=z(z-1)^5 onto; s=3,4 codim s-2);
 O4 the note's exact-source control satisfies (19) (M=6,N=9,E=13,Q=1);
 O5 Abhyankar control bracket.
"""
import random, sympy as sp
from sympy import Rational as Q
z, d = sp.symbols('z delta')
random.seed(20260915)
res = []
def rec(name, ok):
    res.append((name, bool(ok))); print(('PASS ' if ok else 'FAIL ') + name)

def trunc(expr, n):
    """truncate polynomial-in-delta expr at delta^n (keep orders <= n)"""
    p = sp.Poly(sp.expand(expr), d)
    return sum(c * d**k for (k,), c in p.terms() if k <= n)
def coeff(expr, k):
    return sp.expand(expr).coeff(d, k)

# ---------- O1: identity (24): [sigma^r] B(delta(sigma))/(1 - delta phi'/phi) = [delta^r] B phi^r
R = 5
phi = 1 + sum(Q(random.randint(-5,5), random.randint(1,4)) * d**i for i in range(1, R+1))
B = sum(Q(random.randint(-5,5), random.randint(1,4)) * d**i for i in range(0, R+1))
s = sp.symbols('sigma')
# delta(sigma) by fixed-point iteration delta = sigma*phi(delta)
dl = s
for _ in range(R+2):
    dl = sp.expand(sp.series(s*phi.subs(d, dl), s, 0, R+1).removeO())
ok = True
lhs_full = sp.series((B/(1 - d*sp.diff(phi,d)/phi)).subs(d, dl), s, 0, R+1).removeO()
for r in range(R+1):
    lhs = sp.expand(lhs_full).coeff(s, r)
    rhs = coeff(sp.series(B*phi**r, d, 0, R+1).removeO(), r)
    ok &= sp.simplify(lhs - rhs) == 0
rec('O1 residue change-of-variable identity (24), r=0..5, random phi,B', ok)

# ---------- O2: direct decision of (19) vs the tower
def laurent_span(lo, hi, tag):
    cs = sp.symbols(f'{tag}_{lo}:{hi+1}'.replace('-', 'm'))
    return sum(c*z**(lo+i) for i, c in enumerate(cs)), list(cs)

def tower_ok(f, A, M, Theta, a, r, lo=-6, hi=40):
    """Is T_r = z^(a-1) A^r [delta^r] (f/A)^nu_r in the image of P -> P' - Lambda_r A'/A P, P Laurent?"""
    nu = Q(r - Theta, M); Lam = r + Q(Theta - r, M)
    U = sp.expand(f / A)
    Unu = sp.series(U**nu, d, 0, r+1).removeO()   # binomial series in delta (coeffs rational in z)
    T = sp.cancel(z**(a-1) * A**r * coeff(Unu, r))
    P, cs = laurent_span(lo, hi, 'p')
    eq = sp.expand(sp.cancel((sp.diff(P, z) - Lam*sp.diff(A, z)/A*P - T) * A * z**(-lo+2)))
    sol = sp.solve(sp.Poly(eq, z).coeffs(), cs, dict=True)
    return len(sol) > 0

def direct_ok(f, M, N, E, a, Qc, order, lo=-6, hi=40):
    """Does g = sum_{j<=order} g_j delta^j with g_j in span z^lo..z^hi solve (19) mod delta^(order+1)?"""
    gs, unknowns = [], []
    for j in range(order+1):
        gj, cs = laurent_span(lo, hi, f'g{j}'); gs.append(gj); unknowns += cs
    g = sum(gj*d**j for j, gj in enumerate(gs))
    L = d*(sp.diff(f, z)*sp.diff(g, d) - sp.diff(f, d)*sp.diff(g, z)) + M*f*sp.diff(g, z) - N*sp.diff(f, z)*g
    L = sp.expand(L) - Qc*d**E*z**(a-1)
    eqs = []
    for k in range(order+1):
        ck = sp.expand(coeff(L, k) * z**(-lo+2))
        eqs += sp.Poly(ck, z).coeffs()
    sol = sp.solve(eqs, unknowns, dict=True)
    return len(sol) > 0

# O2a: a genuine solution of (19) with U != 1 from an automorphism chart (computed from definitions):
# A=t, B=u t^2 (J_(u,t)(A,B) = -t^2, a=3); F1=A+B^2, G=B+F1^2, F=F1+G^2 (tame automorphism of (A,B));
# at u=0 the pole Newton path of F is the single edge (4,0)-(16,8), slope p/q=2/3; hats u=delta^3, t=z/delta^2.
u, t = sp.symbols('u t')
F1 = t + (u*t**2)**2; Ga = u*t**2 + F1**2; Fa = F1 + Ga**2
Jut = sp.expand(sp.diff(Fa,u)*sp.diff(Ga,t) - sp.diff(Fa,t)*sp.diff(Ga,u))
rec('O2a chart pair has monomial source J_(u,t)(F,G) = -t^2 (a=3)', Jut == -t**2)
fa = sp.expand(d**8*Fa.subs({u: d**3, t: z/d**2})); ga = sp.expand(d**4*Ga.subs({u: d**3, t: z/d**2}))
Ma, Na = 8, 4
La = sp.expand(d*(sp.diff(fa,z)*sp.diff(ga,d) - sp.diff(fa,d)*sp.diff(ga,z)) + Ma*fa*sp.diff(ga,z) - Na*sp.diff(fa,z)*ga)
Ea = min(k for (k,), c in sp.Poly(La, d).terms()); Qa = sp.Poly(La, d).coeff_monomial(d**Ea)
Aa = fa.coeff(d, 0); Tha = Ma + Na - Ea
rec(f'O2a hats in C[z][delta] satisfy (19): L(f,g) = ({Qa}) delta^{Ea}, E={Ea}, Theta={Tha}>0, f_0 = z^4(1+z^3)^4 = H^4, g_0 = H^2, U != 1',
    La == sp.expand(Qa*d**Ea) and sp.expand(Qa/z**2).is_number and Tha > 0 and sp.factor(Aa) == sp.factor(z**4*(1+z**3)**4)
    and ga.coeff(d,0) == sp.expand(z**2*(1+z**3)**2) and fa.coeff(d,3) != 0 and sp.Poly(fa, d).degree() >= 3)
tw = [tower_ok(fa, Aa, Ma, Tha, 3, r, lo=-6, hi=40) for r in range(6)]
rec(f'O2a Theorem 7 necessity on an actual solution (M=8,N=4,E={Ea},a=3): tower solvable r=0..5: {tw}', all(tw))
fbad = fa + d**3*z**5   # perturbed f, not known to come from any solution: informative only
twb = [tower_ok(fbad, Aa, Ma, Tha, 3, r, lo=-6, hi=40) for r in range(4)]
print('INFO O2a perturbed f (+delta^3 z^5): tower', twb)
# O2b: random f (not from a solution), same A: the direct linear decision of (19) through E+r must imply the tower through r
for trial in range(2):
    fr = Aa + sum(sum(random.randint(-2,2)*z**k for k in range(1,5)) * d**i for i in range(1,3))
    twr = [tower_ok(fr, Aa, Ma, Tha, 3, r, lo=-6, hi=30) for r in range(3)]
    drr = [direct_ok(fr, Ma, Na, Ea, 3, Qa, Ea + r, lo=-6, hi=30) for r in range(3)]
    nec = all((not drr[r]) or all(twr[:r+1]) for r in range(3))
    rec(f'O2b random f trial={trial}: tower={twr} direct={drr}; necessity (direct => tower) {nec}', nec)
# O2c: the note's regular formal control family (section 11): f=z^2+b, g=z^3+(3/2) b z, b^2 = A delta^(4D) + 4Q delta^E/(3(4D-E)); D=2,E=9
Dd, Ee, Ac, Qc2 = 2, 9, 3, 5
bb = sp.sqrt(Ac*d**(4*Dd) + 4*Qc2*d**Ee/(3*(4*Dd-Ee)))
bser = sp.series(bb, d, 0, 12).removeO()
fc = z**2 + bser; gc = z**3 + Q(3,2)*bser*z
Lc = sp.expand(d*(sp.diff(fc,z)*sp.diff(gc,d) - sp.diff(fc,d)*sp.diff(gc,z)) + 2*Dd*fc*sp.diff(gc,z) - 3*Dd*sp.diff(fc,z)*gc)
rec('O2c regular formal control satisfies (19) mod delta^12 with M=2D, N=3D, source Q delta^E (b not polynomial)',
    sp.expand(trunc(Lc, 11) - Qc2*d**Ee) == 0 and sp.Poly(bser, d).degree() > 8)

# ---------- O3: Theorem 8 at the H5 numbers: b=2, B=12, lambda=(B+2)/W=7/3, W=6
def image_codim(Hp, b=2, Bd=12):
    lam = Q(Bd+2, sp.degree(Hp, z))
    roots = sp.roots(sp.Poly(Hp, z))
    rad = sp.prod([(z - r0) for r0 in roots if r0 != 0])
    s = len(roots)
    qdeg = Bd + 2 - (b+1) - (s-1)
    cs = sp.symbols(f'q0:{qdeg+1}')
    P = z**(b+1)*rad*sum(c*z**i for i, c in enumerate(cs))
    img = sp.expand(sp.cancel(sp.diff(P, z) - lam*sp.diff(Hp, z)/Hp*P))
    assert sp.Poly(img, z).degree() <= Bd and min(k for (k,), c in sp.Poly(img, z).terms() if c != 0) >= b
    rows = [[img.coeff(z, k).coeff(c) for c in cs] for k in range(b, Bd+1)]
    rk = sp.Matrix(rows).rank()
    return (Bd - b + 1) - rk, s, rk == len(cs)
for Hp, s_exp in ((z*(z-1)**5, 2), (z*(z-1)**2*(z-2)**3, 3), (z*(z-1)**2*(z-2)**2*(z-3), 4)):
    cd, s, inj = image_codim(sp.expand(Hp))
    rec(f'O3 Theorem 8 codim s-2 at H5 numbers, H with s={s}: codim={cd}, injective={inj}', cd == s-2 and inj)

# ---------- O4: the note's exact-source control (section 11) satisfies (19), and C solves the theta=2/3 primitive
Hh = z*(z-1)**5; Rr = z*(z-1)*(z**2 - Q(7,3)*z + Q(14,9)); C = -Q(27,14)*Rr
f4 = sp.expand(Hh**2); g4 = sp.expand(Hh**3) + d**13*C/(6*Hh**2)
L4 = d*(sp.diff(f4,z)*sp.diff(g4,d) - sp.diff(f4,d)*sp.diff(g4,z)) + 6*f4*sp.diff(g4,z) - 9*sp.diff(f4,z)*g4
rec('O4 exact-source control: L(f,g) = delta^13 (M=6,N=9,Q=1,a=1)', sp.simplify(L4 - d**13) == 0)
rec('O4 C solves C\' - (2/3)(H\'/H) C = 1 with C simple at every root of H, deg C = theta*W = 4',
    sp.simplify(sp.diff(C,z) - Q(2,3)*sp.diff(Hh,z)/Hh*C - 1) == 0 and C.subs(z,0)==0 and C.subs(z,1)==0
    and sp.degree(sp.expand(C), z) == 4)
rec('O4 reconstructed g has a genuine pole at z=1 (tower satisfied, Laurent descent fails)',
    sp.limit(sp.cancel(C/(6*Hh**2))*(z-1)**9, z, 1) not in (0, sp.zoo, sp.oo, -sp.oo) and sp.cancel(C/(6*Hh**2)).as_numer_denom()[1].subs(z,1)==0)
# (25) at H5: T_1 = -f_1/6 and lambda_1 = 7/3 from the definitions of Theorem 7 with M=6, Theta=2, D=3, m=2
f1s = sp.Function('f1')(z)
Theta, Mm = 2, 6
nu1 = Q(1-Theta, Mm); Lam1 = 1 + Q(Theta-1, Mm)
T1 = sp.expand(f4 * sp.series((1 + f1s/f4*d)**nu1, d, 0, 2).removeO().coeff(d, 1))
rec('O5 (25): T_1 = -f_1/6 and lambda_1 = m*Lambda_1 = 7/3', sp.simplify(T1 + f1s/6) == 0 and 2*Lam1 == Q(7,3))

# ---------- O6: Abhyankar weight-(1,0) control
x, y = sp.symbols('x y')
Ca = x**2*y*(y+1)**3; Da = x*y*(y+1)
br = sp.expand(sp.diff(Ca,x)*sp.diff(Da,y) - sp.diff(Ca,y)*sp.diff(Da,x))
rec('O6 Abhyankar: dC^dD = C dx^dy, nonconstant bracket (constant-source hypothesis of (19) fails)', sp.expand(br - Ca) == 0 and sp.Poly(br, x, y).total_degree() > 0)

print(f'\n{sum(ok for _, ok in res)}/{len(res)} checks PASS')
