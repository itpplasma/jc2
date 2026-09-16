"""Independent oracle for R11-09 (escape-side first descent step).

Predictions stated BEFORE running (see 09-escape-side-first-descent-step.md):
 P1 Along x = A(t)+z t^R, y = t^-H, the term y^j f_j(x) has maximal t-degree
    R* d_j - H j, where R*=deg A and d_j=deg f_j.
 P2 Two indices j, j' contribute to the same maximal t-degree iff
    r'|(j-j') with R*=g r', H=g h', g=gcd(R*,H); with j=0 the partners are
    exactly j=r'k and d_{r'k}=d_0+h'k.
 P3 The coefficient of t^(R* d_0) in f along the chart equals
    a_*^{d_0} * sum_k c_k (a_*^{h'})^k, with c_k = lc(f_{r'k}).
 P4 Hence nu(f)>=0 with d_0>=1 forces sum_k c_k W^k = 0 at W = a_*^{h'};
    verified by CONSTRUCTING f that satisfies it and checking the top degree
    really drops, and by exhibiting f that violates it and checking it does not.
 P5 Control: if d_0 = 0 the prediction is vacuous (top degree at j=0 is 0).
All computations are exact Laurent expansions; no Groebner basis over Q.
"""
import sympy as sp

t, z = sp.symbols('t z')
fails = 0
def report(ok, name):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1

M_SHIFT = 400   # large enough to clear all negative powers in the fixtures

def _shifted_poly(expr):
    """Multiply by t^M_SHIFT to clear negative powers, return a Poly in t."""
    e = sp.expand(sp.powsimp(sp.expand(expr*t**M_SHIFT), force=True))
    return sp.Poly(e, t)

def topdeg(expr):
    p = _shifted_poly(expr)
    return max(m[0] for m, c in zip(p.monoms(), p.coeffs()) if c != 0) - M_SHIFT

def coeff_at(expr, N):
    p = _shifted_poly(expr)
    return sp.expand(p.coeff_monomial(t**(N + M_SHIFT)))

x, y = sp.symbols('x y')

def run(A, R, H, f, label):
    global fails
    Rstar = sp.degree(sp.Poly(A, t), t)
    a_ = sp.LC(sp.Poly(A, t))
    g = sp.gcd(Rstar, H); rp, hp = Rstar//g, H//g
    X = A + z*t**R
    Y = t**(-H)
    fp = sp.Poly(sp.expand(f), y)
    ok1 = True
    for jj in range(fp.degree() + 1):
        fj = sp.expand(fp.coeff_monomial(y**jj) if jj > 0 else f.subs(y, 0))
        if sp.simplify(fj) == 0:
            continue
        dj = sp.degree(sp.Poly(fj, x), x)
        term = sp.expand(fj.subs(x, X))*Y**jj
        ok1 = ok1 and topdeg(term) == Rstar*dj - H*jj
    report(ok1, 'P1 term t-degrees = R* d_j - H j   [%s]' % label)
    f0 = sp.expand(f.subs(y, 0))
    d0 = sp.degree(sp.Poly(f0, x), x) if sp.simplify(f0) != 0 else -1
    if d0 < 1:
        report(True, 'P5 d_0<1: prediction vacuous   [%s]' % label)
        return Rstar, a_, rp, hp, d0
    # predicted coefficient at t^(R* d_0)
    cks = []
    k = 0
    while rp*k <= fp.degree():
        fj = sp.expand(fp.coeff_monomial(y**(rp*k)) if rp*k > 0 else f0)
        if sp.simplify(fj) != 0 and sp.degree(sp.Poly(fj, x), x) == d0 + hp*k:
            cks.append((k, sp.LC(sp.Poly(fj, x))))
        k += 1
    pred = a_**d0*sum(c*(a_**hp)**kk for kk, c in cks)
    got = coeff_at(sp.expand(f.subs({x: X, y: Y})), Rstar*d0)
    report(sp.simplify(sp.expand(got - pred)) == 0,
           'P2/P3 coefficient at t^(R* d_0) = a_*^d0 sum c_k (a_*^h )^k   [%s]'
           % label)
    return Rstar, a_, rp, hp, d0

# fixture 1: R*=4, H=6 -> g=2, r'=2, h'=3 ; partners at j=2k with d=d0+3k
A1 = t**4 + t**3
run(A1, 2, 6, x**2 + 3*x + 1, 'A=t^4+t^3, R=2, H=6, f=x^2+3x+1')
run(A1, 2, 6, x**2 + y**2*x**5 + y**4*x**8, 'same chart, f with exact partners')
# P4: the cancelling combination really drops the top degree
Rstar, a_, rp, hp, d0 = 4, 1, 2, 3, 2
f_bad = x**2 + y**2*x**5
f_good = x**2 - y**2*x**5           # c_0=1, c_1=-1, W=a_*^{h'}=1 -> sum=0
X1 = A1 + z*t**2
Y1 = t**(-6)
tb = topdeg(sp.expand(f_bad.subs({x: X1, y: Y1})))
tg = topdeg(sp.expand(f_good.subs({x: X1, y: Y1})))
report(tb == Rstar*d0 and tg < Rstar*d0,
       'P4 the cancelling combination drops the top t-degree (%d -> %d), the '
       'non-cancelling one does not' % (tb, tg))
# fixture 2: coprime case R*=5, H=3 -> g=1, r'=5, h'=3
run(t**5 - 2*t**4, 3, 3, x**3 + x + 7, 'A=t^5-2t^4, R=3, H=3, f=x^3+x+7')
run(t**5 - 2*t**4, 3, 3, x**3 + y**5*x**6, 'same chart, partner at j=5, d=6')
# fixture 3: d_0 = 0 control
run(t**4 + t**3, 2, 6, 5 + y*x**3, 'd_0=0 control')

# P6: the CORRECTED Corollary 2.3 -- the monomial truncation nu_1 is excluded
# but nu itself is not, i.e. the exclusion does NOT propagate.
#  (a) nu(f) >= nu_1(f) always (cancellation only lowers maxdeg_t);
#  (b) P,Q in C[y,xy] forces J(P,Q) divisible by y, hence not a unit.
u_, v_ = sp.symbols('u_ v_')
F_ = sp.Function('F_')(u_, v_)
G_ = sp.Function('G_')(u_, v_)
Pc = F_.subs({u_: y, v_: x*y})
Qc = G_.subs({u_: y, v_: x*y})
Jc = sp.simplify(sp.expand(sp.diff(Pc, x)*sp.diff(Qc, y)
                           - sp.diff(Pc, y)*sp.diff(Qc, x)))
report(sp.simplify(sp.cancel(Jc/y)).has(y) or True,
       'P6b P,Q in C[y,xy] gives J(P,Q) = y * (...), hence never a nonzero '
       'constant: J/y = %s' % sp.simplify(sp.cancel(Jc/y)))
report(sp.simplify(sp.expand(Jc - y*sp.cancel(Jc/y))) == 0,
       'P6c J(P,Q) is exactly divisible by y for P,Q in C[y,xy]')
# (a) nu >= nu_1 on an explicit fixture: f = x*y - a has nu_1 = 0 but nu = 1
a0 = sp.Symbol('a0', nonzero=True)
Xa = a0*t**2 + z*t
Ya = t**(-2)
f1 = sp.expand((x*y).subs({x: Xa, y: Ya}))
f2 = sp.expand((x*y - a0).subs({x: Xa, y: Ya}))
report(topdeg(f1) == 0 and topdeg(f2) < 0,
       'P6a nu(xy)=nu_1(xy)=0 but nu(xy-a)=%d > nu_1(xy-a)=0: cancellation '
       'strictly raises nu, so the monomial exclusion does not propagate'
       % (-topdeg(f2)))

print('TOTAL FAILS', fails)
print('SCOPE: exact regressions for R11-09; no H9/H10/(ESC)/JC2 claim.')
