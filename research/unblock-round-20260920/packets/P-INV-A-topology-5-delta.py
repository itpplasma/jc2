#!/usr/bin/env python3
r"""A5 step 1 + negative/mutation controls: the divided-difference determinant D.

For P,Q in C[x,y] put
    A1 = (P(x,y)-P(x',y))/(x-x'),  A2 = (P(x',y)-P(x',y'))/(y-y'),
    B1 = (Q(x,y)-Q(x',y))/(x-x'),  B2 = (Q(x',y)-Q(x',y'))/(y-y'),
    D  = A1*B2 - A2*B1.
Then on W = V(P-P', Q-Q') subset A^4 one has M.(x-x', y-y')^T = 0 with
M = [[A1,A2],[B1,B2]], so D vanishes at every point of W off the diagonal;
and D restricted to the diagonal is the Jacobian J(P,Q).
So for a Keller pair Delta = W cap {D != 0} is open in W and W\Delta is closed.
This script verifies the two identities exactly for each control and reports
whether closure(W\Delta) meets Delta (i.e. whether the splitting survives).
"""
import sympy as sp

x, y, xp, yp = sp.symbols('x y xp yp')

def divided(F):
    A1 = sp.cancel((F.subs({y: y}) - F.subs({x: xp})) / (x - xp))
    A2 = sp.cancel((F.subs({x: xp}) - F.subs({x: xp, y: yp})) / (y - yp))
    return sp.expand(A1), sp.expand(A2)

def report(name, P, Q):
    A1, A2 = divided(P)
    B1, B2 = divided(Q)
    # exactness of the divided differences
    ok1 = sp.simplify(sp.expand(A1*(x-xp) + A2*(y-yp) - (P - P.subs({x: xp, y: yp})))) == 0
    ok2 = sp.simplify(sp.expand(B1*(x-xp) + B2*(y-yp) - (Q - Q.subs({x: xp, y: yp})))) == 0
    D = sp.expand(A1*B2 - A2*B1)
    J = sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))
    Ddiag = sp.expand(D.subs({xp: x, yp: y}))
    print(f'--- {name}')
    print(f'    divided-difference identities exact : {ok1 and ok2}')
    print(f'    J(P,Q)      = {J}')
    print(f'    D|_Delta    = {Ddiag}   (equals J: {sp.simplify(Ddiag-J)==0})')
    print(f'    D           = {D}')
    # Delta cap {D=0}: solve D|_Delta = 0
    sols = sp.solve([Ddiag], [x, y], dict=True)
    if sp.simplify(Ddiag) != 0 and Ddiag.free_symbols == set():
        print('    {D|_Delta = 0} is EMPTY  -> Delta is open and closed in W: SPLITTING HOLDS')
    else:
        print(f'    {{D|_Delta = 0}} is NONEMPTY (e.g. solution set {sols}) -> SPLITTING FAILS')
    return D, Ddiag

N, m = 3, 2
print('== Keller / mutation controls (splitting must hold) ==')
report('identity (x,y)', x, y)
report('shear (x, y+x^3)', x, y + x**N)
report('triangular (x, y + x^5 - 7x^2)', x, y + x**5 - 7*x**2)

print()
print('== negative control F_m = (x, x*y^m + y), J = 1 + m x y^(m-1) ==')
for mm in (2, 3, 4):
    D, Dd = report(f'F_{mm}', x, x*y**mm + y)

print()
print('== explicit Delta-limit point for F_2 (splitting failure witness) ==')
mm = 2
P, Q = x, x*y**mm + y
A1, A2 = divided(P); B1, B2 = divided(Q)
D = sp.expand(A1*B2 - A2*B1)
t = sp.symbols('t')
pt = {x: sp.Rational(-1, 2), xp: sp.Rational(-1, 2), y: 1 + t, yp: 1 - t}
print('  curve in W\\Delta :', {k: v for k, v in pt.items()})
print('  P-P\' =', sp.simplify((P - P.subs({x: xp, y: yp})).subs(pt)),
      '  Q-Q\' =', sp.simplify(sp.expand((Q - Q.subs({x: xp, y: yp})).subs(pt))))
print('  in W for all t :', sp.simplify((Q - Q.subs({x: xp, y: yp})).subs(pt)) == 0)
print('  limit t -> 0 is the diagonal point (x,y)=(-1/2,1) with J =',
      sp.expand(1 + mm*x*y**(mm-1)).subs({x: sp.Rational(-1,2), y: 1}))

print()
print('== mutation control: proper etale degree 3 on C* x C, (x^3, y) ==')
P, Q = x**3, y
A1, A2 = divided(P); B1, B2 = divided(Q)
D = sp.expand(A1*B2 - A2*B1)
print('  D        =', D)
print('  D|_Delta =', sp.expand(D.subs({xp: x, yp: y})), '= J =', sp.expand(3*x**2))
w = sp.Rational(-1,2) + sp.sqrt(3)*sp.I/2
print('  on the non-diagonal component x\'=w*x (w primitive cube root): D =',
      sp.simplify(sp.expand(D.subs({xp: w*x}))))
print('  Delta cap {D=0} = {3x^2=0} = {x=0}, EMPTY in C* x C -> splitting holds,')
print('  Z = two graphs x\' = w^k x, finite over C* x C, so S_(pr_1) = Sigma = empty.')
