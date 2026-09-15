#!/usr/bin/env python3
"""R6-3 independent, exact checks; no Groebner bases or external CAS.
Predictions BEFORE execution:
  1. The original unexpanded GGV equation at b=c=0 is
       E = 3/8*(q**2-4*A)**2 - 4*y*A*A'.
  2. A nonzero finite root of A gives odd order 2*m-1 in y*A*A'.
     The root y=0 is NOT excluded by this argument (order 2*m).
  3. The two monomial branches obey the same leading quadratic at every d.
  4. A direct coefficient solve of the ORIGINAL equation at d=3, both
     roots, accounts for all coefficients and yields homogeneous b/rows.
  5. The d=3 central-fibre ideal is (q1^5,c) at BOTH roots.
  6. The finite-module hostile algebra has nonzero b^3.
These are regression oracles for the written all-d proofs, NOT an all-d
zero-locus decision. Python 3 + SymPy; intended runtime below 60 seconds.
"""
import time
import sympy as sp

START = time.monotonic()
COUNT = 0

def check(name, truth):
    global COUNT
    if not bool(truth):
        raise AssertionError('FAIL ' + name)
    COUNT += 1
    print('PASS ' + name)

def original_E(y, q, A, b, c, a):
    """Dictionary (9),(11), not the miner recurrence or expanded equation."""
    mu1, mu0 = -c*a/3, b*a/3
    left = 6*(A-q*q/4+c*q/4-b*y/6)**2
    right = (4*y*A*sp.diff(A,y) + 6*(c*q/4-b*y/6)**2
             -b*y*q*q + 3*mu1*y*y*q - 6*mu0*y**3)
    return sp.expand(left-right)

def homogeneous(poly, variables, weights, target):
    return all(sum(a*w for a,w in zip(exps,weights)) == target
               for exps,_ in sp.Poly(poly,*variables).terms()) if poly != 0 else True

def direct_d3(lam):
    """Independently solve high coefficients; do not import recurrence (5)."""
    y,q1,c,b,a1,a2,a3,a4 = sp.symbols('y q1 c b a1 a2 a3 a4')
    q = y**3 + q1*y*y + c
    A = lam*y**6 + a1*y**5 + a2*y**4 + a3*y**3 + a4*y*y + b*y-c*c/4
    E = original_E(y,q,A,b,c,a4)
    sol = {}
    for unknown,power in zip((a1,a2,a3,a4,b), (11,10,9,8,7)):
        row = sp.expand(E.coeff(y,power).subs(sol))
        pivot = sp.diff(row,unknown)
        check(f'd=3 lambda={lam}, pivot at y^{power}',
              pivot != 0 and not pivot.has(q1,c,unknown))
        sol[unknown] = sp.cancel(-row.subs(unknown,0)/pivot)
    Ae = sp.expand(A.subs(sol))
    Ee = original_E(y,q,Ae,sol[b],c,sol[a4])
    check(f'd=3 lambda={lam}, high and low coefficients',
          all(Ee.coeff(y,k) == 0 for k in list(range(4))+list(range(7,13))))
    check(f'd=3 lambda={lam}, b weight 5',
          homogeneous(sol[b],(q1,c),(1,3),5))
    for e in range(6,9):
        check(f'd=3 lambda={lam}, residual weight {e}',
              homogeneous(Ee.coeff(y,12-e),(q1,c),(1,3),e))
    return q1,c,sol[b], [Ee.coeff(y,k) for k in (6,5,4)]

def main():
    y = sp.symbols('y')
    q = sp.Function('q')(y)
    A = sp.Function('A')(y)
    E = original_E(y,q,A,sp.S.Zero,sp.S.Zero,sp.Symbol('a'))
    check('square identity from original GGV equation',
          sp.expand(E-sp.Rational(3,8)*(q*q-4*A)**2+4*y*A*sp.diff(A,y)) == 0)

    z,alpha,V,Vp,m = sp.symbols('z alpha V Vp m')
    normalized = sp.expand((alpha+z)*V*(m*V+z*Vp))
    check('symbolic nonzero-root leading coefficient alpha*m*V(0)^2',
          normalized.subs(z,0) == alpha*m*V**2)
    # A second, actual polynomial oracle, not the displayed formula.
    for mult in (1,2,3,4,7):
        local_A = z**mult*(2+3*z+z*z)
        rhs = sp.Poly((5+z)*local_A*sp.diff(local_A,z),z)
        valuation = min(p[0][0] for p in rhs.terms())
        check(f'nonzero-root parity, multiplicity {mult}',
              valuation == 2*mult-1 and valuation % 2 == 1)
        rhs0 = sp.Poly(z*local_A*sp.diff(local_A,z),z)
        check(f'origin exception retained, multiplicity {mult}',
              min(p[0][0] for p in rhs0.terms()) == 2*mult)

    d,lam,T = sp.symbols('d lam T')
    # Original squares, with y*A' = 2*d*lam*T^2 for A=lam*y^(2d).
    mono = sp.expand(6*(lam*T*T-T*T/4)**2-8*d*lam*lam*T**4)
    p = (64*d-48)*lam**2+24*lam-3
    check('all-d monomial branch coefficient from original squares',
          sp.expand(mono+p*T**4/8) == 0)
    for degree in (3,4,5,7,12,27):
        k = 6-8*degree
        for sign in (-1,1):
            root = (sp.Rational(3,2)+sign*sp.sqrt(3*degree))/k
            check(f'both branches including split algebras d={degree}, sign={sign}',
                  sp.simplify(p.subs({d:degree,lam:root})) == 0 and root != 0)

    for root in (sp.Rational(-1,4),sp.Rational(1,12)):
        q1,c,b,rows = direct_d3(root)
        central = [sp.Poly(f.subs(c,0),q1) for f in [b]+rows]
        g = central[0]
        for f in central[1:]:
            g = sp.gcd(g,f)
        check(f'd=3 lambda={root}, central fibre ideal q1^5',
              g.monic().as_expr() == q1**5)

    x,c,B = sp.symbols('x c B')
    for degree in (3,4,7):
        p = 2*degree-1
        for n in (p-1,p,p+2,3*p):
            rem = sp.rem(x**n,x**p-B,x)
            expected = B**(n//p)*x**(n%p)
            check(f'finite-module control d={degree}, exponent {n}',rem == expected)
        # Reduction only by c^2 leaves every x-power unchanged.
        check(f'finiteness does NOT kill b^3, d={degree}',
              sp.rem(x**(3*p),c**2,c) == x**(3*p))

    x = sp.symbols('x')
    C,D = x*x*y*(y+1)**3, x*y*(y+1)
    jac = lambda P,Q: sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))
    check('Abhyankar control has Jacobian C, not the normalized source',jac(C,D)==sp.expand(C))
    P=x+y**3; Q=y+P**2
    check('automorphism control retains Jacobian one',jac(P,Q)==1)
    check('composition control retains Jacobian zero',jac(P,P**2)==0)
    print(f'PASS {COUNT} checks; {time.monotonic()-START:.3f}s; terminal Res_j remains OPEN')

if __name__ == '__main__':
    main()
