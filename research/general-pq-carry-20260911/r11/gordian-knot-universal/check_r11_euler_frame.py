"""Independent oracle for R11-01 (global Keller frame and Euler lift).

Predictions stated BEFORE running (see 01-global-euler-frame.md):
 P1 partial_P(P)=1, partial_P(Q)=0, partial_Q(P)=0, partial_Q(Q)=1.
 P2 [partial_P,partial_Q]=0 on x and on y.
 P3 V = B d/dx - A d/dy with A,B of (4).
 P4 V(P)=mP, V(Q)=nQ, V(Q^m/P^n)=0.
 P5 [V,partial_P]=-m partial_P and [V,partial_Q]=-n partial_Q on x and y.
 P6 div V = B_x - A_y = m+n.
 P7 L_V(mP dQ - nQ dP) = (m+n)(mP dQ - nQ dP)  (both components).
 P8 Zero(V) = Phi^{-1}(0,0) on explicit fixtures; each zero nondegenerate with
    char. polynomial (T-m)(T-n).
 P9 The translated field V_{a,b} satisfies the same identities with (P-a,Q-b).
A FAIL on any line means the note's sign conventions are wrong.
All derivations are built from Jacobians, never from the note's formulas.
"""
import sympy as sp

x, y = sp.symbols('x y')

def J(f, g):
    return sp.expand(sp.diff(f, x)*sp.diff(g, y) - sp.diff(f, y)*sp.diff(g, x))

def frame(P, Q, kap):
    dP = lambda f: sp.expand(-J(Q, f)/kap)      # partial_P
    dQ = lambda f: sp.expand(J(P, f)/kap)       # partial_Q
    return dP, dQ

def run(P, Q, m, n, label, a=0, b=0):
    kap = sp.simplify(J(P, Q))
    assert kap.is_number and kap != 0, (label, kap)
    Pt, Qt = sp.expand(P - a), sp.expand(Q - b)
    dP, dQ = frame(Pt, Qt, kap)
    ok = []
    ok.append(('P1', [sp.simplify(dP(Pt) - 1), sp.simplify(dP(Qt)),
                      sp.simplify(dQ(Pt)), sp.simplify(dQ(Qt) - 1)]))
    ok.append(('P2', [sp.simplify(dP(dQ(f)) - dQ(dP(f))) for f in (x, y)]))
    A = sp.expand((m*Pt*sp.diff(Qt, x) - n*Qt*sp.diff(Pt, x))/kap)
    B = sp.expand((m*Pt*sp.diff(Qt, y) - n*Qt*sp.diff(Pt, y))/kap)
    V = lambda f: sp.expand(m*Pt*dP(f) + n*Qt*dQ(f))
    Vxy = lambda f: sp.expand(B*sp.diff(f, x) - A*sp.diff(f, y))
    ok.append(('P3', [sp.simplify(V(f) - Vxy(f)) for f in (x, y, P*Q)]))
    ok.append(('P4', [sp.simplify(V(Pt) - m*Pt), sp.simplify(V(Qt) - n*Qt),
                      sp.simplify(sp.together(V(Qt**m/Pt**n)))]))
    ok.append(('P5', [sp.simplify(V(dP(f)) - dP(V(f)) + m*dP(f)) for f in (x, y)]
                   + [sp.simplify(V(dQ(f)) - dQ(V(f)) + n*dQ(f)) for f in (x, y)]))
    ok.append(('P6', [sp.simplify(sp.diff(B, x) - sp.diff(A, y) - (m + n))]))
    # P7: L_V(w) with w = mP dQ - nQ dP = kap*(A dx + B dy); components
    w1, w2 = sp.expand(kap*A), sp.expand(kap*B)
    LV1 = sp.expand(V(w1) + w1*sp.diff(V(x), x) + w2*sp.diff(V(y), x))
    LV2 = sp.expand(V(w2) + w1*sp.diff(V(x), y) + w2*sp.diff(V(y), y))
    ok.append(('P7', [sp.simplify(LV1 - (m + n)*w1), sp.simplify(LV2 - (m + n)*w2)]))
    zeros_V = sp.solve([A, B], [x, y], dict=True)
    zeros_F = sp.solve([Pt, Qt], [x, y], dict=True)
    key = lambda S: sorted(tuple(sp.nsimplify(s[v]) for v in (x, y)) for s in S
                           if x in s and y in s)
    ok.append(('P8a', [0 if key(zeros_V) == key(zeros_F) else 1]))
    bad = []
    for s in zeros_F:
        if x not in s or y not in s:
            continue
        Jm = sp.Matrix([[sp.diff(B, x), sp.diff(B, y)],
                        [-sp.diff(A, x), -sp.diff(A, y)]]).subs(s)
        T = sp.symbols('T')
        bad.append(sp.simplify(sp.expand(Jm.charpoly(T).as_expr()
                                         - (T - m)*(T - n))))
    ok.append(('P8b', bad))
    fails = 0
    for name, vals in ok:
        good = all(sp.simplify(v) == 0 for v in vals)
        print(('PASS ' if good else 'FAIL ') + name + ' ' + label)
        fails += 0 if good else 1
    return fails

fails = 0
fails += run(x, y, 2, 3, '[P=x,Q=y] (m,n)=(2,3)')
fails += run(x, y + x**2, 2, 3, '[P=x,Q=y+x^2] (m,n)=(2,3)')
fails += run(x + y**3, y, 3, 5, '[P=x+y^3,Q=y] (m,n)=(3,5)')
P0 = x + y**2
fails += run(P0, y + P0**2, 2, 5, '[triangular automorphism] (m,n)=(2,5)')
fails += run(x, y, 2, 3, '[P=x,Q=y] translated (a,b)=(1,-2)', a=1, b=-2)
fails += run(x, y + x**2, 3, 4, '[P=x,Q=y+x^2] translated', a=-1, b=3)
# Abhyankar weight-(1,0) control: J is NOT a unit, frame must be unavailable.
C, D = x**2*y*(y + 1)**3, x*y*(y + 1)
print(('PASS ' if sp.simplify(J(C, D) - C) == 0 and not J(C, D).is_number
       else 'FAIL ') + 'P10 Abhyankar control J(C,D)=C is not a nonzero constant')
print('TOTAL FAILS', fails)
print('SCOPE: exact identity regressions for R11-01; no H9/H10/JC2 claim.')
