"""T-C1 controls 3: positive, negative, vacuous and hypothesis-mutation runs.
C1  (x,y^n)  at the affine ramified divisor Z={y=0}  -> affine row, v_Z(J)=n-1>0
C2  (x,y^3+xy) at the affine ramification curve 3y^2+x=0 over the discriminant
C3  (x,y^2)  at the SOURCE-infinity divisor v(x)=-2,v(y)=-1 dominating L_t:
    NEGATIVE control, the affine row must FAIL and the R25 infinity row hold
C4  F_m at v(x)=v(y)=1 (target centre is a POINT, codimension 2): MUTATION,
    the codim-1 hypothesis is dropped and the row must FAIL
C5  shear (x, y+x^N), a Keller automorphism: VACUOUS for the affine row (no
    missing divisor at all); its unique divisor over L_t tests the R25 row
    k-3a = -2e-1 on a genuinely Keller map."""
import sys, sympy as sp
sys.path.insert(0, '/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock')
from importlib import import_module
L = import_module('P-INV-C-algebra-1-lib')
x, y, t, T = L.x, L.y, L.t, L.T
print("sympy", sp.__version__)

def show(tag, r, want, kind):
    got = r['lhs']
    print("%-26s a=%2d k=%3d e=%2d f=%2s v(x)=%3d v(y)=%3d v(J)=%3d "
          "v(dx^dy)=%3d | v(J)+v(dx^dy)=%4d  target %s=%4d  -> %s"
          % (tag, r['a'], r['k'], r['e'], r['f'], r['v(x)'], r['v(y)'],
             r['v(J)'], r['v(dx^dy)'], got, kind, want,
             "HOLDS" if got == want else "FAILS"))
    return got == want

print("\n-- C1 POSITIVE: (x,y^n) at Z={y=0}, h={Q=0} affine, v_Z(J)=n-1>0")
c1 = all(show("(x,y^%d)" % n,
              L.chart_row(x, y**n, fx=T, fy=t, unif=y**n, resgen=x),
              n - 1, "e-1") for n in [2, 3, 4, 7])

print("\n-- C2 POSITIVE: (x,y^3+xy) at the affine ramification curve x=-3y^2")
# CAUTION: the f-column is only the residue degree if resgen generates C(h).
# h = {4P^3+27Q^2=0} is a cuspidal cubic: C(h) = C(Q/P), NOT C(P).  Using
# resgen=P returns 2, which is [C(h):C(P)], not f.  Both runs are printed.
r2 = L.chart_row(x, y**3 + x * y, fx=-3 * T**2 + t, fy=T,
                 unif=4 * x**3 + 27 * (y**3 + x * y)**2, resgen=x)
print("   wrong residue generator resgen=P gives spurious f =", r2['f'])
r2 = L.chart_row(x, y**3 + x * y, fx=-3 * T**2 + t, fy=T,
                 unif=4 * x**3 + 27 * (y**3 + x * y)**2,
                 resgen=(y**3 + x * y) / x)
c2 = show("(x,y^3+xy) ram. curve", r2, r2['e'] - 1, "e-1")
print("   (uniformizer of h used: 4P^3+27Q^2, the discriminant; e computed =",
      r2['e'], "; residue of Q/P along Z =", r2['residue'], ")")

print("\n-- C3 NEGATIVE: (x,y^2) at v(x)=-2,v(y)=-1, which dominates L_t")
r3 = L.chart_row(x, y**2, fx=T / t**2, fy=1 / t, unif=1 / y**2, resgen=x / y**2)
c3a = show("(x,y^2) over L_t [affine]", r3, r3['e'] - 1, "e-1")
c3b = show("(x,y^2) over L_t [R25]", r3, -2 * r3['e'] - 1, "-2e-1")

print("\n-- C4 MUTATION: F_m at v(x)=v(y)=1, target centre is a POINT")
c4 = []
for m in [3, 5]:
    r4 = L.chart_row(x, x * y**m + y, fx=t, fy=t * T, unif=x, resgen=x * y**m + y)
    c4.append(show("F_%d at centre (0,0)" % m, r4, r4['e'] - 1, "naive e-1"))
    print("   (a,k) printed here are meaningless: the centre is not on L_s)")

print("\n-- C5 VACUOUS/KELLER: shear (x,y+x^N)")
print("   mu = 1, S_F empty, no missing divisor: the affine row has EMPTY range")
c5 = []
for N in [2, 3, 4]:
    Q = y + x**N
    r5 = L.chart_row(x, Q, fx=T / t, fy=1 / t - T**N / t**N,
                     unif=1 / Q, resgen=x / Q)
    c5.append(show("shear N=%d over L_t" % N, r5, -2 * r5['e'] - 1, "-2e-1"))
    print("   ... k-3a = %d, -2e-1 = %d, a = %d, v(J) = %d"
          % (r5['k'] - 3 * r5['a'], -2 * r5['e'] - 1, r5['a'], r5['v(J)']))

print("\nSUMMARY  C1 positive HOLDS:", c1, "| C2 positive HOLDS:", c2,
      "| C3 affine FAILS as required:", not c3a, "and R25 row HOLDS:", c3b,
      "| C4 mutation FAILS as required:", not any(c4),
      "| C5 Keller infinity row HOLDS:", all(c5))
