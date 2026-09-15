#!/usr/bin/env python3
"""R7-1 exact scope audit. Predictions, frozen before the checks:
P1 d=3, x=1/5: q=y^3+c, A=-q^2/4 solves the ORIGINAL square equation
   for arbitrary c, including c!=0; b=mu0=mu1=0.
P2 The COMPLETE d=3 locus is {q1=0} at x=1/5 and {q1=c=0}
   at x=2/5. The two elimination resultants are the integers below.
P3 Perturbing the family with q1=1,c=0 fails a retained residual row.
No Groebner bases, no repository imports, no numerical tolerances.
All polynomial equations are recomputed from the dictionary (9),(11),
not from the miner's displayed recurrence or rows. Finite checks only.
"""
from time import perf_counter
import signal
import sympy as S

Y, U, C = S.symbols('y q1 c')
COUNT = 0

def require(name, condition):
    global COUNT
    if not condition:
        raise AssertionError('FAIL: ' + name)
    COUNT += 1
    print('PASS: ' + name, flush=True)

def square_error(q, a, b, mu1, mu0):
    return S.expand(6*(a-q**2/4+C*q/4-b*Y/6)**2
        -4*Y*a*S.diff(a,Y)-6*(C*q/4-b*Y/6)**2
        +b*Y*q**2-3*mu1*Y**2*q+6*mu0*Y**3)

def definition_solve_d3(lam):
    """Descend the coefficients of the original equation, independently."""
    ac = S.symbols('a1:5')
    b = S.Symbol('b')
    q = Y**3+U*Y**2+C
    a = lam*Y**6+sum(ac[r-1]*Y**(6-r) for r in range(1,5))
    a += b*Y-C**2/4
    err = S.Poly(square_error(q,a,b,-C*ac[-1]/3,b*ac[-1]/3),Y)
    sol = {}
    for r,v in enumerate((*ac,b),1):
        row = S.expand(err.nth(12-r).subs(sol))
        pivot = row.coeff(v)
        require(f'd3 lambda={lam}: scalar pivot r={r}',
                pivot != 0 and not pivot.free_symbols)
        sol[v] = S.expand(S.cancel(-row.subs(v,0)/pivot))
    a = S.expand(a.subs(sol))
    err = S.Poly(square_error(q,a,sol[b],-C*sol[ac[-1]]/3,
                              sol[b]*sol[ac[-1]]/3),Y)
    require(f'd3 lambda={lam}: all non-residual rows zero',
            all(err.nth(k)==0 for k in range(13) if k not in (4,5,6)))
    return a,sol[b],[err.nth(12-e) for e in (6,7,8)]

def primitive_c(poly):
    p = S.Poly(poly,C).clear_denoms()[1].primitive()[1]
    return p.monic()*p.LC() if p.LC()>0 else -p

def main():
    start = perf_counter()
    q = Y**3+C
    a = -q**2/4
    require('d3 entire c-axis: ORIGINAL square identity',
            square_error(q,a,0,0,0)==0)
    require('d3 entire c-axis: all initial conditions',
            q.subs(Y,0)==C and S.diff(q,Y).subs(Y,0)==0
            and a.subs(Y,0)==-C**2/4
            and S.diff(a,Y).subs(Y,0)==0
            and C*S.diff(a,Y,2).subs(Y,0)==0)
    expected = (S.Integer(1025),
        S.Integer(7323721655258186443534573944585584640000))
    for i,(x,lam) in enumerate(((S.Rational(1,5),-S.Rational(1,4)),
                                (S.Rational(2,5),S.Rational(1,12)))):
        require(f'd3 x={x}: c4 and lambda dictionary',
            x*x-S.Rational(3,5)*x+S.Rational(2,25)==0
            and (15*x-S.Rational(21,4))/9==lam
            and -18*lam*lam-3*lam+S.Rational(3,8)==0)
        a,b,rows = definition_solve_d3(lam)
        require(f'd3 x={x}: b vanishes on q1=0',b.subs(U,0)==0)
        p0,p1 = [primitive_c(r.subs(U,1)) for r in rows[:2]]
        require(f'd3 x={x}: nonzero exact resultant',
                S.resultant(p0.as_expr(),p1.as_expr(),C)==expected[i])
        require(f'd3 x={x}: all residual weights retained',
            all(all(sum(p*w for p,w in zip(mon,(1,3)))==e
                for mon in S.Poly(row,U,C).monoms())
                for e,row in zip((6,7,8),rows)))
        axis = [S.expand(r.subs(U,0)) for r in rows]
        require(f'd3 x={x}: exact zero-coordinate stratum',
                axis==([0,0,0] if i==0 else [16*C**2/25,0,0]))
        require(f'd3 x={x}: perturbed family rejected by full rows',
                any(r.subs({U:1,C:0})!=0 for r in rows))
    print(f'{COUNT} PASS, 0 FAIL; {perf_counter()-start:.3f} seconds')

if __name__=='__main__':
    signal.signal(signal.SIGALRM,
        lambda *_: (_ for _ in ()).throw(TimeoutError('58 second cap')))
    signal.alarm(58)
    main()
