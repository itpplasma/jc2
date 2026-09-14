#!/usr/bin/env python3
"""Checker for ggv-family-literal-chart-opus-20260914.md (Opus worker, 14 Sep 2026).

Independent oracle: every Newton-polygon object (support, convex hull, edges,
directions Dir, (rho,sigma)-degree v, face ell, start/end points st/en in GGV's
counterclockwise convention, successor/predecessor) is computed here from the
definitions of GGV arXiv:1401.1784v3 sections 1 and 3 by exact Laurent-polynomial
arithmetic on supports, not from the formulas of the note.  Coordinate changes are
applied by substitution (flip psi_1, y -> y + lambda x^k, target constants).

The synthetic pair is the audited control C4 of ggv-literal-chart-corner-theorem.md
(m,n)=(2,3), p=8, q=12: H = R0 + R1^4 - x^4 y^12, P = H^2 + 1, Q = H^3 + x + 1 with
R0 = x(xy^4-1)^3, R1 = y(xy^2-1).  It has the full Corollary 7.13 shape but a
nonconstant Jacobian, so it is a control, not a Keller pair.

PREDICTIONS (stated before running):
 A1  (3,5) is not in the family: the integer systems {2j+1=3, 3j+1=5} and
     {2j+1=5, 3j+1=3} have no solution; family <=> 3m-2n=1, and 3*3-2*5=-1.
 A2  Table j=1..8: (m,n)=(2j+1,3j+1), degrees (16m,16n) from the top forms
     (xy^3)^(4m),(xy^3)^(4n): (3,4)->48,64; (5,7)->80,112; (7,10)->112,160;
     (9,13)->144,208; (11,16)->176,256; (13,19)->208,304; (15,22)->240,352;
     (17,25)->272,400; max<125 only for j=1,2 (GGHV 2022 Theorem 2.1 range).
 B1  C4 in the literal chart: Dir(P)=Dir(Q)={(4,-1),(-2,1),(-1,0),(0,-1)},
     ell_(4,-1)(P)=R0^2, ell_(4,-1)(Q)=R0^3, ell_(-2,1)(P)=R1^8, ell_(-2,1)(Q)=R1^12,
     en_(4,-1)(P)=(8,24)=2*(4,12), st_(1,0)(P)=(8,24) (standard), [x^8]P=y^24.
 B2  Un-depressing by y->y+1 destroys the corner: [x^8 y^23]P = 24 != 0,
     ord_0 [x^8]P = 0 (not standard), v_(4,-1)(P) = 32 = 16m.  The Proposition 5.20
     translation computed from the definition (the root of [x^8]P of multiplicity
     >p) is tau=-1 and restores B1 exactly.
 B3  Face eigenform: the linear system [F,R0^m]=R0^m for F in span{xy,x^2y^5,x^3y^9}
     has a unique solution for m=2 and m=3, en_(4,-1)(F)=(3,9).
 C1  Flip psi_1 (x->y, y->-x): Dir(P0)=Dir(Q0)={(-1,4),(1,-2),(0,-1),(-1,0)},
     ell_(-1,4)(P0)=(y(x^4y-1)^3)^2, ell_(1,-2)(P0)=(x(x^2y-1))^8, same for Q0 with
     exponents 3 and 12; v_(1,1) ratio 2/3 = v_(0,1) ratio; chain rule
     [psi_1 P, psi_1 Q] = psi_1([P,Q]).
 C2  Constants: adding c to P0 leaves every face of positive weight unchanged.
 C3  phi_1 (y->y+x^-2): ell_(-1,4) unchanged; ell_(1,-2)(P1)=(x^3y)^8 (monomial);
     st_(-1,4)(P1)=(24,8)=m(12,4), en_(-1,4)(P1)=(0,2)=(0,m);
     ell_(-1,2)(P1)=mu (y+x^-2)^2 with en_(-1,2)(P1)=(-4,0)=(-2m,0);
     v_(1,1), v_(0,1) unchanged; chain rule holds.
 C4  Keller-dependent conclusions of Proposition 8.1 FAIL on the control, as they
     must: v_(1,-3)(P1)=4, v_(1,-3)(Q1)=6 (not 0), and Pred_{P1}(-1,4)=(2,-5), which
     lies in the open interval ](1,-3),(1,-2)[ that Corollary 7.4 forbids for a
     Keller pair.  This is the first replayed step at which C4 dies.
 C5  phi_a (y->y+x^-4) on P1: ell_(-1,4)(phi_a P1)=x^16 y^6 (x^4y+1)^2, i.e.
     x^(8m)y^(3m)(x^4y+lambda0)^m, (1/m)en_(-1,4)=(8,3); same for Q1 with n=3.
 C6  phi_b (y->y+mu x^-3) is (-1,3)-homogeneous: ell_(-1,4) unchanged; for
     R=x^-1(z-mu)h(z), z=x^3y, en_(-1,3)(phi_b R)=(2,1) (Proposition 8.2(3) model).
     RESULT of the first run: the auxiliary prediction en_(-1,3)(R)=(5,2) was a
     slip; by GGV's convention (en maximizes j-i for a direction in V_>0) the
     definition gives en_(-1,3)(R)=(-1,0), st=(8,3).  The load-bearing value
     en_(-1,3)(phi_b R)=(2,1) held.  The assertion below states the definitional
     value; the slip is recorded here and in the note.
 C7  Order convention (Definition 3.4): for the Laurent polynomial
     S=x^24y^8+y^2+x^-4+1 (the polygon of Proposition 8.1(1) at m=2),
     Dir(S)={(-1,4),(-1,2),(0,-1),(1,-3)}, Succ_S(1,-3)=(-1,4), Succ_S(-1,4)=(-1,2),
     Pred_S(-1,4)=(1,-3).
 D1  Diophantine bookkeeping of Proposition 8.3, symbolic m,n: (8m+1,3m)~(8n-2,3n-1)
     <=> 3(n-1)=2(m-1); (8m-2,3m-1)~(8n+1,3n) <=> 2(n-1)=3(m-1);
     dir((3j+1)(8,3)-(-1,0)) = (-3j-1,8j+3) for j=1..8 from the definition of dir.
 E1  Abhyankar control C=x^2y(y+1)^3, D=xy(y+1): [C,D]=C (nonconstant) and
     ell_(1,0)(C) is not a perfect power (multiplicities 2,1,3).
 E2  Shear control y->y+x on C4's P: deg_x jumps from 8 to 32 and [x^8]P changes;
     the argument never applies such a map.
Runtime prediction: under 30 s.
"""
import math
import sys
import time
from fractions import Fraction
from math import comb, gcd

import sympy as s

T0 = time.time()
NCHECK = 0
NFAIL = 0


def report(ok, name):
    global NCHECK, NFAIL
    NCHECK += 1
    if not ok:
        NFAIL += 1
    print(('PASS' if ok else 'FAIL') + ': ' + name)


# ---------------------------------------------------------------- Laurent polynomials
# element of L^(1) = K[x,x^-1,y]: dict {(i,j): Fraction}, i in Z, j in N0

def clean(a):
    return {k: c for k, c in a.items() if c != 0}


def add(a, b):
    r = dict(a)
    for k, c in b.items():
        r[k] = r.get(k, 0) + c
    return clean(r)


def scale(a, c):
    return clean({k: v * c for k, v in a.items()})


def mul(a, b):
    r = {}
    for (i1, j1), c1 in a.items():
        for (i2, j2), c2 in b.items():
            k = (i1 + i2, j1 + j2)
            r[k] = r.get(k, 0) + c1 * c2
    return clean(r)


def power(a, k):
    r = {(0, 0): Fraction(1)}
    for _ in range(k):
        r = mul(r, a)
    return r


def mono(i, j, c=1):
    return {(i, j): Fraction(c)}


def const(c):
    return mono(0, 0, c)


X = mono(1, 0)
Y = mono(0, 1)


def sub_y(a, lam, k):
    """y -> y + lam x^k (an automorphism of L^(1) for k in Z)."""
    lam = Fraction(lam)
    r = {}
    for (i, j), c in a.items():
        for t in range(j + 1):
            key = (i + k * t, j - t)
            r[key] = r.get(key, 0) + c * comb(j, t) * lam ** t
    return clean(r)


def flip(a):
    """psi_1: x -> y, y -> -x, i.e. x^i y^j -> (-1)^j x^j y^i."""
    return clean({(j, i): c * (-1) ** j for (i, j), c in a.items()})


def dx(a):
    return clean({(i - 1, j): c * i for (i, j), c in a.items() if i != 0})


def dy(a):
    return clean({(i, j - 1): c * j for (i, j), c in a.items() if j != 0})


def bracket(a, b):
    return add(mul(dx(a), dy(b)), scale(mul(dy(a), dx(b)), -1))


def to_sympy(a, x, y):
    return sum(s.Rational(c.numerator, c.denominator) * x ** i * y ** j for (i, j), c in a.items())


def from_sympy(expr, x, y):
    expr = s.expand(expr)
    r = {}
    for term in s.Add.make_args(expr):
        c, rest = term.as_coeff_Mul()
        pw = rest.as_powers_dict()
        i = int(pw.get(x, 0))
        j = int(pw.get(y, 0))
        r[(i, j)] = r.get((i, j), 0) + Fraction(int(c.p), int(c.q))
    return clean(r)


# ---------------------------------------------------------------- Newton polygon data

def v(a, rho, sig):
    return max(rho * i + sig * j for (i, j) in a)


def face(a, rho, sig):
    m = v(a, rho, sig)
    return {k: c for k, c in a.items() if rho * k[0] + sig * k[1] == m}


def hull(points):
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts

    def cross(o, p, q):
        return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])

    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]  # counterclockwise


def primitive(u, w):
    g = gcd(abs(u), abs(w))
    return (u // g, w // g)


def directions(a):
    """Dir(P): outward primitive normals of the edges of the Newton polygon."""
    h = hull(list(a.keys()))
    if len(h) < 2:
        return set()
    if len(h) == 2:
        d = (h[1][0] - h[0][0], h[1][1] - h[0][1])
        return {primitive(d[1], -d[0]), primitive(-d[1], d[0])}
    out = set()
    for k in range(len(h)):
        p, q = h[k], h[(k + 1) % len(h)]
        d = (q[0] - p[0], q[1] - p[1])
        out.add(primitive(d[1], -d[0]))
    return out


def st_en(a, rho, sig):
    """GGV Remark 1.x: (rho,sigma) x (en - st) > 0; monomial face: st = en."""
    f = face(a, rho, sig)
    w = (-sig, rho)
    pts = sorted(f.keys(), key=lambda k: w[0] * k[0] + w[1] * k[1])
    return pts[0], pts[-1]


def angle_from(base, d):
    t = math.atan2(d[1], d[0]) - math.atan2(base[1], base[0])
    while t <= 1e-12:
        t += 2 * math.pi
    while t > 2 * math.pi + 1e-12:
        t -= 2 * math.pi
    return t


def succ(a, base):
    cands = [d for d in directions(a) if d != base]
    return min(cands, key=lambda d: angle_from(base, d))


def pred(a, base):
    cands = [d for d in directions(a) if d != base]
    return max(cands, key=lambda d: angle_from(base, d))


def strictly_between(d, lo, hi):
    """d in the open counterclockwise interval ]lo,hi[ (interval shorter than a half circle)."""
    return 1e-12 < angle_from(lo, d) < angle_from(lo, hi) - 1e-12


def coeff_of_x(a, i):
    return {(0, j): c for (ii, j), c in a.items() if ii == i}


# ---------------------------------------------------------------- A: Diophantine
print('== A: the family {(2j+1,3j+1)} and (3,5), all j ==')
j = s.symbols('j', integer=True)
solA = s.solve([2 * j + 1 - 3, 3 * j + 1 - 5], j, dict=True)
solB = s.solve([2 * j + 1 - 5, 3 * j + 1 - 3], j, dict=True)
report(solA == [] and solB == [], 'A1 no integer j with {2j+1,3j+1}={3,5} (both orders)')
mm, nn = s.symbols('m n', integer=True)
# family <=> 3m-2n=1 (with m<n, m>1): substitute the parametrization
report(s.expand(3 * (2 * j + 1) - 2 * (3 * j + 1)) == 1, 'A1 3m-2n=1 on the family')
# conversely 3m-2n=1 forces m odd and n=(3m-1)/2=3j+1 with m=2j+1
report(s.simplify((3 * (2 * j + 1) - 1) / 2 - (3 * j + 1)) == 0, 'A1 3m-2n=1 => n=3j+1 for m=2j+1')
report(3 * 3 - 2 * 5 != 1 and 3 * 3 - 2 * 4 == 1, 'A1 (3,5) fails 3m-2n=1, (3,4) satisfies it')
report(all(3 * m0 - 2 * n0 != 1 for (m0, n0) in [(3, 5), (2, 3), (2, 5), (2, 7), (4, 5), (4, 7)]),
       'A1 non-members (3,5),(2,3),(2,5),(2,7),(4,5),(4,7) all fail 3m-2n=1')

xs, ys = s.symbols('x y')
expected = {1: (3, 4, 48, 64), 2: (5, 7, 80, 112), 3: (7, 10, 112, 160), 4: (9, 13, 144, 208),
            5: (11, 16, 176, 256), 6: (13, 19, 208, 304), 7: (15, 22, 240, 352), 8: (17, 25, 272, 400)}
ok = True
for jj in range(1, 9):
    m0, n0 = 2 * jj + 1, 3 * jj + 1
    dP = s.Poly((xs * ys ** 3) ** (4 * m0), xs, ys).total_degree()
    dQ = s.Poly((xs * ys ** 3) ** (4 * n0), xs, ys).total_degree()
    ok &= (m0, n0, dP, dQ) == expected[jj] and gcd(m0, n0) == 1 and gcd(dP, dQ) == 16
    print('   j=%d (m,n)=(%d,%d) deg=(%d,%d) max=%d %s' % (jj, m0, n0, dP, dQ, max(dP, dQ),
          'max<125: GGHV 2022 Thm 2.1 range' if max(dP, dQ) < 125 else 'outside GGHV 2022 range'))
report(ok, 'A2 degree table j=1..8 from the top forms, gcd(m,n)=1, gcd(deg)=16')
report([jj for jj in range(1, 9) if 16 * (3 * jj + 1) < 125] == [1, 2], 'A2 only j=1,2 have max degree < 125')

# ---------------------------------------------------------------- B: literal chart, C4 control
print('== B: the C4 control in the literal chart, Proposition 5.20 translation, eigenform ==')
m, n = 2, 3
p, q = 4 * m, 4 * n
R0 = mul(X, power(add(mul(X, power(Y, 4)), const(-1)), 3))       # x(xy^4-1)^3
R1 = mul(Y, add(mul(X, power(Y, 2)), const(-1)))                  # y(xy^2-1)
H = add(add(R0, power(R1, 4)), mono(4, 12, -1))
P = add(power(H, 2), const(1))
Q = add(add(power(H, 3), X), const(1))
report(directions(P) == {(4, -1), (-2, 1), (-1, 0), (0, -1)}, 'B1 Dir(P) of C4')
report(directions(Q) == {(4, -1), (-2, 1), (-1, 0), (0, -1)}, 'B1 Dir(Q) of C4')
report(face(P, 4, -1) == power(R0, m) and face(Q, 4, -1) == power(R0, n), 'B1 (4,-1)-faces R0^m, R0^n')
report(face(P, -2, 1) == power(R1, 4 * m) and face(Q, -2, 1) == power(R1, 4 * n), 'B1 (-2,1)-faces R1^4m, R1^4n')
report(st_en(P, 4, -1) == ((m, 0), (4 * m, 12 * m)) and st_en(Q, 4, -1) == ((n, 0), (4 * n, 12 * n)),
       'B1 st/en of the (4,-1) faces, corner (1/m)en=(4,12)')
report(st_en(P, 1, 0) == ((p, 3 * p), (p, 3 * p)) and coeff_of_x(P, p) == mono(0, 3 * p), 'B1 standard: [x^p]P=y^3p')
report(v(P, 1, 1) * n == v(Q, 1, 1) * m and v(P, 1, 0) * n == v(Q, 1, 0) * m, 'B1 ratios v11, v10 = m/n')
JPQ = bracket(P, Q)
report(JPQ == scale(mul(H, dy(H)), -2) and len(JPQ) > 1, 'B1 C4 Jacobian = -2 H H_y, nonconstant (control, not Keller)')

# B2: un-depress and re-standardize
Pu = sub_y(P, 1, 0)   # y -> y+1
Qu = sub_y(Q, 1, 0)
Au = coeff_of_x(Pu, p)
report(Au.get((0, 3 * p - 1), 0) == 3 * p and min(jj for (_, jj) in Au) == 0,
       'B2 un-depressed: [x^p y^(3p-1)]P = 3p, ord_0 [x^p]P = 0 (not standard)')
report(v(Pu, 4, -1) == 4 * p and st_en(Pu, 4, -1)[1] == (p, 0), 'B2 un-depressed: v_(4,-1)=16m, corner destroyed')
# Proposition 5.20 translation from the definition: root of A_p of multiplicity > p
Ay = s.Poly(to_sympy(Au, xs, ys), ys)
roots = [(r, mult) for r, mult in s.roots(Ay).items() if mult > p]
report(len(roots) == 1 and roots[0] == (-1, 3 * p), 'B2 unique root of multiplicity > p is -1 (mult 3p): tau=-1')
tau = roots[0][0]
Pr = sub_y(Pu, tau, 0)
Qr = sub_y(Qu, tau, 0)
report(Pr == P and Qr == Q, 'B2 the tracked translation restores the depressed C4 pair exactly')
report(coeff_of_x(Pr, p) == mono(0, 3 * p) and st_en(Pr, 4, -1)[1] == (4 * m, 12 * m) and face(Pr, 4, -1) == power(R0, m),
       'B2 restored: [x^p]P=y^3p, corner (4,12), face R0^m')

# B3: face eigenform from the definition [F,R0^m]=R0^m, F in span{xy, x^2y^5, x^3y^9}
c1, c2, c3 = s.symbols('c1 c2 c3')
ok = True
for mm0 in (2, 3):
    Fs = c1 * xs * ys + c2 * xs ** 2 * ys ** 5 + c3 * xs ** 3 * ys ** 9
    Rm = to_sympy(power(R0, mm0), xs, ys)
    eq = s.expand(s.diff(Fs, xs) * s.diff(Rm, ys) - s.diff(Fs, ys) * s.diff(Rm, xs) - Rm)
    sol = s.solve(s.Poly(eq, xs, ys).coeffs(), [c1, c2, c3], dict=True)
    ok &= len(sol) == 1 and sol[0][c3] != 0
    if len(sol) == 1:
        Fd = from_sympy(Fs.subs(sol[0]), xs, ys)
        ok &= v(Fd, 4, -1) == 3 and st_en(Fd, 4, -1) == ((1, 1), (3, 9))
report(ok, 'B3 unique eigenform F with [F,R0^m]=R0^m, v_(4,-1)(F)=3, en_(4,-1)(F)=(3,9), m=2,3')

# ---------------------------------------------------------------- C: tracked coordinate changes
print('== C: flip, constants, phi_1, phi_a, phi_b on the C4 control ==')
lam0, lam1 = 1, 1
P0, Q0 = flip(P), flip(Q)
R0f = mul(Y, power(add(mul(power(X, 4), Y), const(-lam0)), 3))    # y(x^4y-lambda0)^3
R1f = mul(X, add(mul(power(X, 2), Y), const(-lam1)))              # x(x^2y-lambda1)
report(directions(P0) == {(-1, 4), (1, -2), (0, -1), (-1, 0)} and directions(Q0) == directions(P0),
       'C1 (et1) Dir(P0)=Dir(Q0)={(-1,4),(1,-2),(0,-1),(-1,0)}')
report(face(P0, -1, 4) == power(R0f, m) and face(Q0, -1, 4) == power(R0f, n), 'C1 (et2) ell_(-1,4)=R0^m, R0^n, lambda_P=lambda_Q=1')
report(face(P0, 1, -2) == power(R1f, 4 * m) and face(Q0, 1, -2) == power(R1f, 4 * n), 'C1 (et3) ell_(1,-2)=R1^4m, R1^4n')
report(v(P0, 1, 1) * n == v(Q0, 1, 1) * m and v(P0, 0, 1) * n == v(Q0, 0, 1) * m, 'C1 ratios v11 and v01 equal m/n')
report(bracket(P0, Q0) == flip(JPQ), 'C1 chain rule [psi1 P, psi1 Q] = psi1([P,Q]) ([y,-x]=1)')
report(face(P0, -1, 2) == mono(0, m, face(P0, -1, 2).get((0, m), 0)) and st_en(P0, -1, 4)[1] == (0, m),
       'C1 ell_(-1,2)(P0)=mu y^m, en_(-1,4)(P0)=(0,m) (Proposition 8.1 (ecua3))')
# C2 constants
P0c = add(P0, const(5))
report(all(face(P0c, r, sg) == face(P0, r, sg) for (r, sg) in [(-1, 4), (1, -2), (-1, 2), (1, 1), (0, 1)]),
       'C2 target constant leaves every positive-weight face unchanged')
report((0, 0) in P0 and (0, 0) in Q0 and (0, 0) in sub_y(P0, lam1, -2) and (0, 0) in sub_y(Q0, lam1, -2),
       'C2 (et4) constant terms present in P0,Q0,phi1(P0),phi1(Q0) for C4')
# C3 phi_1
P1, Q1 = sub_y(P0, lam1, -2), sub_y(Q0, lam1, -2)
report(face(P1, -1, 4) == face(P0, -1, 4) and face(Q1, -1, 4) == face(Q0, -1, 4), 'C3 ell_(-1,4) unchanged by phi_1')
report(face(P1, 1, -2) == mono(12 * m, 4 * m) and face(Q1, 1, -2) == mono(12 * n, 4 * n), 'C3 ell_(1,-2)(P1)=(x^3y)^4m monomial')
report(st_en(P1, -1, 4) == ((12 * m, 4 * m), (0, m)) and st_en(Q1, -1, 4) == ((12 * n, 4 * n), (0, n)),
       'C3 st_(-1,4)(P1)=m(12,4), en=(0,m) (ecua3)')
mu = face(P0, -1, 2)[(0, m)]
report(face(P1, -1, 2) == scale(power(add(Y, mono(-2, 0, lam1)), m), mu) and st_en(P1, -1, 2)[1] == (-2 * m, 0),
       'C3 ell_(-1,2)(P1)=mu(y+lambda1 x^-2)^m, en_(-1,2)(P1)=(-2m,0) (ecua4)')
report(v(P1, 1, 1) == v(P0, 1, 1) and v(P1, 0, 1) == v(P0, 0, 1) and v(Q1, 1, 1) == v(Q0, 1, 1) and v(Q1, 0, 1) == v(Q0, 0, 1),
       'C3 v_(1,1), v_(0,1) preserved by phi_1')
report(bracket(P1, Q1) == sub_y(bracket(P0, Q0), lam1, -2), 'C3 chain rule [phi1 P, phi1 Q] = phi1([P,Q]) ([x,y+x^-2]=1)')
# C4: Keller-dependent conclusions must fail on the control
v13P, v13Q = v(P1, 1, -3), v(Q1, 1, -3)
pr = pred(P1, (-1, 4))
print('   control: v_(1,-3)(P1)=%d, v_(1,-3)(Q1)=%d, Pred_P1(-1,4)=%s, Dir(P1)=%s' % (v13P, v13Q, pr, sorted(directions(P1))))
report(v13P == 4 and v13Q == 6, 'C4 CONTROL: v_(1,-3)(P1)=4, v_(1,-3)(Q1)=6, not 0 (Proposition 8.1(2) fails on non-Keller C4)')
report(pr == (2, -5) and strictly_between(pr, (1, -3), (1, -2)),
       'C4 CONTROL: Pred_P1(-1,4)=(2,-5) in ](1,-3),(1,-2)[, the interval Corollary 7.4 forbids for a Keller pair')
# C5 phi_a on P1, Q1 (face formula, Jacobian-independent)
Pa, Qa = sub_y(P1, lam0, -4), sub_y(Q1, lam0, -4)
tgt = lambda k: mul(mul(power(X, 8 * k), power(Y, 3 * k)), power(add(mul(power(X, 4), Y), const(lam0)), k))
report(face(Pa, -1, 4) == tgt(m) and face(Qa, -1, 4) == tgt(n), 'C5 ell_(-1,4)(phi_a P1)=x^8m y^3m (x^4y+lambda0)^m (eqq25)')
report(st_en(Pa, -1, 4)[1] == (8 * m, 3 * m) and st_en(Qa, -1, 4)[1] == (8 * n, 3 * n), 'C5 (1/m)en_(-1,4)(phi_a P1)=(8,3) (eqq14)')
report(bracket(Pa, Qa) == sub_y(bracket(P1, Q1), lam0, -4), 'C5 chain rule for phi_a')
report(v(Pa, 1, -3) == v(P1, 1, -3) and face(Pa, 1, -3) == face(P1, 1, -3), 'C5 ell_(1,-3) unchanged by phi_a ((1,-4)<(1,-3)<(-1,4))')
# C6 phi_b model of Proposition 8.2(3)
mub = 2
hz = lambda zz: add(add(power(zz, 2), scale(zz, 3)), const(7))       # h(z)=z^2+3z+7, h(mu)!=0
z = mul(power(X, 3), Y)
Rb = mul(mono(-1, 0), mul(add(z, const(-mub)), hz(z)))              # x^-1 (z-mu) h(z)
Rbb = sub_y(Rb, mub, -3)
report(st_en(Rbb, -1, 3)[1] == (2, 1) and st_en(Rb, -1, 3) == ((8, 3), (-1, 0)),
       'C6 en_(-1,3)(phi_b R)=(2,1) for R=x^-1(z-mu)h(z); st(R)=(8,3), en(R)=(-1,0) (prediction (5,2) was a slip)')
Pb = sub_y(Pa, mub, -3)
report(face(Pb, -1, 4) == face(Pa, -1, 4) and v(Pb, 1, -3) == v(Pa, 1, -3), 'C6 phi_b leaves ell_(-1,4) and v_(1,-3) unchanged')

# C7 order convention on the Proposition 8.1(1) polygon
S8 = add(add(add(mono(12 * m, 4 * m), mono(0, m)), mono(-2 * m, 0)), const(1))
report(directions(S8) == {(-1, 4), (-1, 2), (0, -1), (1, -3)} and succ(S8, (1, -3)) == (-1, 4)
       and succ(S8, (-1, 4)) == (-1, 2) and pred(S8, (-1, 4)) == (1, -3),
       'C7 Dir={(-1,4),(-1,2),(0,-1),(1,-3)}: Succ(1,-3)=(-1,4), Succ(-1,4)=(-1,2), Pred(-1,4)=(1,-3)')

# ---------------------------------------------------------------- D: Diophantine bookkeeping of 8.3
print('== D: Proposition 8.3 bookkeeping, symbolic ==')
crossA = s.expand((8 * mm + 1) * (3 * nn - 1) - 3 * mm * (8 * nn - 2))
report(s.expand(crossA - (3 * (nn - 1) - 2 * (mm - 1))) == 0, 'D1 (8m+1,3m)~(8n-2,3n-1) <=> 3(n-1)=2(m-1)')
crossB = s.expand((8 * mm - 2) * (3 * nn) - (3 * mm - 1) * (8 * nn + 1))
report(s.expand(crossB - (2 * (nn - 1) - 3 * (mm - 1))) == 0, 'D1 (8m-2,3m-1)~(8n+1,3n) <=> 2(n-1)=3(m-1)')


def dir_of(r, sv):
    d = gcd(abs(r), abs(sv))
    return (-sv // d, r // d) if r - sv > 0 else (sv // d, -r // d)


ok = True
for jj in range(1, 9):
    r, sv = (3 * jj + 1) * 8 + 1, (3 * jj + 1) * 3
    ok &= dir_of(r, sv) == (-3 * jj - 1, 8 * jj + 3) and (-3 * jj - 1) * r + (8 * jj + 3) * sv == 0
report(ok, 'D1 dir((3j+1)(8,3)-(-1,0))=(-3j-1,8j+3), j=1..8, from GGV (val)')
report([k for k in range(1, 10) if (k + 1) * 3 < 8] == [1], 'D1 k=1 is the unique positive integer with (k+1)3<8')

# ---------------------------------------------------------------- E: hostile controls
print('== E: hostile controls ==')
Cab = s.expand(xs ** 2 * ys * (ys + 1) ** 3)
Dab = s.expand(xs * ys * (ys + 1))
Jab = s.expand(s.diff(Cab, xs) * s.diff(Dab, ys) - s.diff(Cab, ys) * s.diff(Dab, xs))
report(s.expand(Jab - Cab) == 0 and s.Poly(Jab, xs, ys).total_degree() > 0, 'E1 Abhyankar control: [C,D]=C, nonconstant')
mults = [e for (_, e) in s.factor_list(Cab)[1]]
report(gcd(*mults) == 1, 'E1 ell_(1,0)(C)=C is not a perfect power (multiplicities %s)' % mults)
Psh = sub_y(P, 1, 1)   # y -> y + x
report(max(i for (i, _) in Psh) == 32 and coeff_of_x(Psh, p) != coeff_of_x(P, p),
       'E2 shear y->y+x destroys the chart: deg_x 8 -> 32, [x^8]P changed (never applied in the argument)')

print('RUNTIME %.1f s; %d checks, %d failures' % (time.time() - T0, NCHECK, NFAIL))
print('OVERALL ' + ('PASS' if NFAIL == 0 else 'FAIL'))
sys.exit(0 if NFAIL == 0 else 1)
