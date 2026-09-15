"""Independent oracle for the r4-continuation note (Route A, Theorems A3, A4).
Everything is computed from the definitions of [D] h2ii-family-resj-astra
section 3: equation (9) with mu1=-m c/3, mu0=b c/3 (c=[y^2]A), initial
conditions (11).  The note's formulas enter only as comparison targets.
Run: python3 rA2-oracle.py    (SymPy only)."""
import sys, time
from sympy import (symbols, Poly, groebner, Rational, expand, diff, series,
                   sqrt, S, together, fraction, factor, simplify, solve, Symbol)
from sympy.abc import y, z
t0 = time.time(); PASS = FAIL = 0
def check(name, ok):
    global PASS, FAIL
    PASS += ok; FAIL += (not ok); print(('PASS' if ok else 'FAIL'), name, flush=True)

def E9(A, q, m, b, c, mu1=None, mu0=None):
    """Left minus right of (9) of [D] section 3."""
    if mu1 is None: mu1 = -m*c/3
    if mu0 is None: mu0 = b*c/3
    L = m*q/4 - b*y/6
    return expand(6*(A - q**2/4 + L)**2 - 4*y*A*diff(A, y) - 6*L**2
                  + b*y*q**2 - 3*mu1*y**2*q + 6*mu0*y**3)

# ---------------- O1: the contact condition A/q^2 -> 3/4 (c = 0) ----------------
# local: q = q0 u^k(1+...), A = a0 u^(2k) + a1 u^(2k+1), y = alpha + u, generic b, m.
u, al, q0, q1, a0, a1, b, m = symbols('u alpha q0 q1 a0 a1 b m')
for k in (1, 2, 3):
    qq = q0*u**k + q1*u**(k+1); AA = a0*u**(2*k) + a1*u**(2*k+1)
    L = m*qq/4 - b*(al+u)/6
    e = expand(6*(AA - qq**2/4 + L)**2 - 4*(al+u)*AA*diff(AA, u) - 6*L**2 + b*(al+u)*qq**2)
    low = [e.coeff(u, i) for i in range(2*k)]
    c2k = e.coeff(u, 2*k)
    check('O1 k=%d: orders <2k vanish identically' % k, all(expand(x) == 0 for x in low))
    check('O1 k=%d: order-2k row is -2 b alpha (a0 - 3 q0^2/4)' % k,
          expand(c2k + 2*b*al*(a0 - Rational(3, 4)*q0**2)) == 0)

# ---------------- O2: Theorem A3, m != 0: all contacts => A = a q^2 => b = 0 ----------------
a = symbols('a')
for d in (3, 4, 5):
    ps = symbols('p1:%d' % (d-1))          # q = y^d + p1 y^(d-1) + ... + p_{d-2} y^2 + m
    q = y**d + sum(ps[i]*y**(d-1-i) for i in range(d-2)) + m
    A = a*q**2
    cval = A.coeff(y, 2) if False else expand(A).coeff(y, 2)
    e = E9(A, q, m, b, cval)
    eqs = [e.coeff(y, i) for i in range(4*d+1)] + [expand(A).subs(y, 0) + m**2/4,
           expand(diff(A, y)).subs(y, 0) - b]
    tt = symbols('tt')
    G = groebner(eqs + [tt*b*m - 1], *ps, a, b, m, tt, order='grevlex')
    check('O2 d=%d: A = a q^2, (9)+(11), b m != 0 is the unit ideal' % d, list(G.exprs) == [1])
    # the hand argument's two constants: contact gives a=3/4, A(0)=-m^2/4 gives a=-1/4
    check('O2 d=%d: A(0) = -m^2/4 with A = a q^2 gives a = -1/4' % d,
          solve(expand(A).subs(y, 0) + m**2/4, a) == [Rational(-1, 4)])

# ---------------- O3: Theorem A3, m = 0: direct all-contact ansatz ----------------
# q = y^k H, H monic deg D, H(0) != 0; all nonzero roots contacts <=> H^2 | A.
# A = H^2 S, deg S = 2k, (11): S(0)=0, H(0)^2 S'(0) = b, A''(0) = 0 (c = 0).
def all_contact(k, D, timeout_note=''):
    hs = symbols('h0:%d' % D); ss = symbols('s1:%d' % (2*k+1))
    H = y**D + sum(hs[i]*y**i for i in range(D)); Sp = sum(ss[i]*y**(i+1) for i in range(2*k))
    A = expand(H**2*Sp); q = y**k*H
    bb = expand(diff(A, y)).subs(y, 0); cc = expand(A).coeff(y, 2)
    e = E9(A, q, 0, bb, cc)
    eqs = [e.coeff(y, i) for i in range(4*(k+D)+1)] + [cc]
    tt = symbols('tt')
    G = groebner(eqs + [tt*bb*hs[0] - 1], *hs, *ss, tt, order='grevlex')
    return list(G.exprs) == [1]
for (k, D) in ((2, 2), (2, 3), (3, 3), (2, 4)):
    t1 = time.time()
    check('O3 (k,D)=(%d,%d), d=%d: all-contact m=c=0 sector with b H(0) != 0 is EMPTY (%.1fs)'
          % (k, D, k+D, time.time()-t1), all_contact(k, D))

# ---------------- O3b: the note's identity, arithmetic only ----------------
# theta = -2D + 2a/3 + 1/(2(4k-3)), a = 1/(4-8 theta), theta^2 = (k+D)/3; any integer solutions?
th = symbols('theta')
sols = []
for k in range(2, 40):
    for D in range(0, 80):
        expr = th + 2*D - Rational(2, 3)/(4 - 8*th) - Rational(1, 2*(4*k-3))
        num = fraction(together(expr))[0]
        for r in [sqrt(Rational(k+D, 3)), -sqrt(Rational(k+D, 3))]:
            if simplify(num.subs(th, r)) == 0: sols.append((k, D, r))
check('O3b: no (k>=2, D>=0) satisfies the note identity together with theta^2=d/3 (k<40,D<80)', sols == [])
print('  (D=0, q=y^d: the note argument is vacuous there; parent Lemma 3 gives b=0 on p=0)')

# ---------------- O4: Theorem A4 conclusion at finite instances ----------------
# q = y^k (y^(2r) + p y^r + h), m=c=0, b != 0.  z = y^r, k=(r+1)/2 (s=1) or (3r+1)/2 (s=3);
# A = y U(z), deg U = s+4 (weight homogeneity). (9)/y^2 becomes a z-polynomial.
def cyclic(r, s):
    k = (s*r+1)//2; d = k + 2*r; degU = s + 4
    p, h, bb = symbols('p h b'); us = symbols('u1:%d' % (degU+1))
    U = bb + sum(us[i]*z**(i+1) for i in range(degU)); H = z**2 + p*z + h
    # q^2 = y^(2k) H^2 = y^(s r + 1) H^2 = y z^s H^2 ;  A' = U + r z U'
    e = expand(6*(U - z**s*H**2/4 - bb/6)**2 - 4*U*(U + r*z*diff(U, z)) - bb**2/6 + bb*z**s*H**2)
    eqs = [e.coeff(z, i) for i in range(Poly(e, z).degree()+1)]
    tt = symbols('tt')
    G = groebner(eqs + [tt*bb*p*h - 1], *us, p, h, bb, tt, order='grevlex')
    return list(G.exprs) == [1], d, k
for (r, s) in ((1, 3), (3, 1), (3, 3), (5, 1)):
    t1 = time.time(); ok, d, k = cyclic(r, s)
    check('O4 r=%d s=%d (k=%d, d=%d): cyclic profile, m=c=0, b p h != 0, is EMPTY (%.1fs)'
          % (r, s, k, d, time.time()-t1), ok)
# sanity: with p=h=0 dropped from the saturation (b != 0 only), r=3,s=1
print('total', PASS, 'PASS', FAIL, 'FAIL', '%.1f s' % (time.time()-t0))

# ---------------- O5: positive and hostile controls ----------------
# d=3 family q=y^3+m, A=-q^2/4, b=c=0 solves (9)+(11): the machinery is not vacuous.
q3 = y**3 + m; A3 = -q3**2/4
check('O5 d=3 family solves (9) with b=c=0', E9(A3, q3, m, 0, 0) == 0)
# weakened all-contact system (rows 0..2d only, no saturation) is NOT the unit ideal:
# emptiness in O3 is not an artifact of the ansatz.
hs = symbols('h0:2'); ss = symbols('s1:5'); tt = symbols('tt')
H = y**2 + hs[1]*y + hs[0]; Sp = sum(ss[i]*y**(i+1) for i in range(4)); A = expand(H**2*Sp); q = y**2*H
bb = expand(diff(A, y)).subs(y, 0); cc = expand(A).coeff(y, 2); e = E9(A, q, 0, bb, cc)
G = groebner([e.coeff(y, i) for i in range(0, 9)] + [cc], *hs, *ss, order='grevlex')
check('O5 control: half of the (k,D)=(2,2) rows is a proper ideal', list(G.exprs) != [1])
# Abhyankar C=x^2 y (y+1)^3, D=x y (y+1): dC^dD = C dx^dy, no image in (C_d) (deg in x is 2, not
# a monic-in-y normalized pair); recorded as inert, the note has no perfect-power step.
X = symbols('x'); Cc = X**2*y*(y+1)**3; Dd = X*y*(y+1)
J = expand(diff(Cc, X)*diff(Dd, y) - diff(Cc, y)*diff(Dd, X))
check('O5 Abhyankar control: dC^dD = C dx^dy', expand(J - Cc) == 0)
print('total', PASS, 'PASS', FAIL, 'FAIL', '%.1f s' % (time.time()-t0))
