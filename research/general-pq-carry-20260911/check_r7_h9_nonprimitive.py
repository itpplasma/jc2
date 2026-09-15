#!/usr/bin/env python3
"""Exact regression checker for R7 H9 nonprimitive termination.

Predictions before execution:
P1 factorial height decreases in both E'<E and E'=E branches;
P2 fractional entry q|E makes TE/D integral and N>=2 gives supercriticality;
P3 contact logarithmic derivative gives the signed root weights;
P4 moment vanishing through N-2 is equivalent to constant contact numerator;
P5 contact normalization Jacobian is a nonzero weighted Vandermonde on the
   distinct-root stratum;
P6 the local hostile control B=t*(d^3*t-1)^5 has a rational constant source
   and therefore is not killed by a purely local source test.
Finite checks are regressions, not the universal proof.
"""
from math import factorial, gcd
import sympy as s

PASS=0

def check(name, cond):
    global PASS
    if s.simplify(cond) is not s.true and cond is not True:
        raise AssertionError(name + ': ' + str(s.simplify(cond)))
    PASS += 1

# P1: enumerate the arithmetic inequalities used in the proof.
for E in range(2,9):
    for W in range(1,15):
        phi=factorial(E)*W
        for b in range(1,E+1):
            for a in range(1,12):
                if gcd(a,b)!=1: continue
                D=b*W-a*E
                if D<=0: continue
                for Ep in range(1,E):
                    check('P1-drop', factorial(Ep)*D < phi)
        # equal multiplicity case proved b=1; then D=W-aE<W
        for a in range(1,12):
            D=W-a*E
            if D>0:
                check('P1-equal', factorial(E)*D < phi)

# P2: direct fractional entry arithmetic.
for q in range(2,9):
    for E in range(q,33,q):
        for A0 in range(1,9):
            if gcd(A0,q)!=1: continue
            N=s.Rational(A0,E*0+q)*E
            check('P2-integral', bool(N.q == 1))
            if N>=2:
                # TE-D = D(N-1)>0 for any positive D
                for D in range(1,5):
                    check('P2-supercritical', D*(N-1)>0)

# P3/P4: build contact identities directly from H,K.
v=s.symbols('v')
fixtures=[
    ([0,1], [2,3,4], 2,3),
    ([0,2,5], [1,3,4,6], 3,4),
]
for hr,kr,m,n in fixtures:
    H=s.prod(v-r for r in hr)
    K=s.prod(v-r for r in kr)
    num=s.expand(n*s.diff(H,v)*K-m*H*s.diff(K,v))
    roots=hr+kr
    weights=[n]*len(hr)+[-m]*len(kr)
    N=len(roots)
    # General arbitrary fixtures need not be contacts; verify coefficient/moment dictionary.
    P=s.prod(v-r for r in roots)
    lognum=s.expand(sum(w*s.cancel(P/(v-r)) for w,r in zip(weights,roots)))
    check('P3-log-identity', s.expand(num-lognum)==0)
    for rr in range(N):
        moment=sum(w*(x**rr) for w,x in zip(weights,roots))
        coeff=s.Poly(num,v).coeff_monomial(v**(N-1-rr))
        # triangular relation: if earlier moments vanish, next coefficient is next moment.
        earlier=[sum(w*(x**j) for w,x in zip(weights,roots)) for j in range(rr)]
        if all(z==0 for z in earlier):
            check('P4-triangular', s.simplify(coeff-moment)==0)

# Exact sourced contact example: solve small colored (m,n,E)=(2,3,1).
# H has 2 roots, K 3 roots. Normalize xi1=0, xi2=1 and solve moments r=0..3.
x3,x4,x5=s.symbols('x3 x4 x5')
xs=[0,1,x3,x4,x5]
ws=[3,3,-2,-2,-2]
# r=0 vanishes automatically. Solve r=1..3.
eqs=[s.expand(sum(w*x**r for w,x in zip(ws,xs))) for r in range(1,4)]
sol=s.solve(eqs,[x3,x4,x5], dict=True)
check('P4-small-contact-exists-finitely', len(sol)>0)
for so in sol:
    vals=[s.simplify(x.subs(so)) if hasattr(x,'subs') else x for x in xs]
    # only test distinct solutions, the contact stratum.
    if any(s.simplify(vals[i]-vals[j])==0 for i in range(5) for j in range(i)):
        continue
    for r in range(4):
        check('P4-contact-moment', s.simplify(sum(w*x**r for w,x in zip(ws,vals)))==0)
    L=s.simplify(sum(w*x**4 for w,x in zip(ws,vals)))
    check('P4-contact-source', L!=0)

# P5 weighted Vandermonde determinant formula, independently differentiated.
y3,y4,y5=s.symbols('y3 y4 y5')
y=[0,1,y3,y4,y5]
w=[3,3,-2,-2,-2]
Eqs=s.Matrix([sum(wi*yi**r for wi,yi in zip(w,y)) for r in range(1,4)])
J=Eqs.jacobian([y3,y4,y5]).det().factor()
V= s.factor(factorial(3)*s.prod(w[2:])*s.prod(y[j]-y[i] for i in range(2,5) for j in range(i+1,5)))
check('P5-vandermonde', s.factor(J-V)==0)

# P6 hostile rational source from R6 shape: B=t*(d^3*t-1)^5.
d,t=s.symbols('d t')
B=t*(d**3*t-1)**5
z=d**3*t
# one explicit rational primitive obtained by direct solve ansatz for J(B,U)=const.
# U=d*(z**2-s.Rational(7,3)*z+s.Rational(14,9))/(z-1)**4
U=d*(z**2-s.Rational(7,3)*z+s.Rational(14,9))/(z-1)**4
JBU=s.factor(s.diff(B,d)*s.diff(U,t)-s.diff(B,t)*s.diff(U,d))
check('P6-rational-source', s.simplify(JBU-s.Rational(14,9))==0)
check('P6-has-pole', s.denom(s.cancel(U)).has(z-1) or s.denom(s.cancel(U)).subs(z,d**3*t)!=1)

print(f'PASS {PASS} exact checks')
