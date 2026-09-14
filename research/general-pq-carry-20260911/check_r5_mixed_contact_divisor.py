#!/usr/bin/env python3
"""R5-1, GPT-6 Astra Pro, 2026-09-14. Standalone exact SymPy oracle.
Predictions frozen before execution: the original square gives the displayed
origin coefficients; theta^2=d/3; no b=0 or non-normalized control is excluded.
Additional predictions: full contact principal parts, exact contact order
4e-1 at m=0, the distinct-root budget, and the weighted residue law.
Two-point m=0 predictions: the real-root quadratic, the nonnegative square,
the Jacobi energy eigenvalues and the strict weighted-moment contradiction.
Two-point m!=0 predictions: binomial principal parts, strict coefficient
mean domination and inconsistency of BOTH source equations.
Finite examples are regressions, never all-degree certificates. No Groebner
basis, external data, or long-running CAS. Run with Python 3 and SymPy.
"""
import time
import random
import sympy as S

START = time.monotonic()
PASSES = 0
FAILURES = []
y = S.symbols('y')

def check(label, condition):
    global PASSES
    if bool(condition):
        PASSES += 1
        print('PASS', label)
    else:
        FAILURES.append(label)
        print('FAIL', label)

def zero(label, expression):
    check(label, S.cancel(S.expand(expression)) == 0)

def square(q, A, m, b):
    B = m*q/4-b*y/6
    return S.expand(6*(A-q*q/4+B)**2-4*y*A*S.diff(A,y)
                    -6*B**2+b*y*q*q)

def origins():
    a, d, m, b, eta, z, n = S.symbols('a d m b eta z n')
    fd = (6-8*d)*a*a-3*a+S.Rational(3,8)
    theta = S.Rational(1,2)-1/(8*a)
    zero('both leading roots: exact theta identity',
         theta**2-d/3-fd/(24*a*a))
    for k in range(2,6):
        nn = 2*k-1
        q = y**k*(eta+2*y+y*y)
        U = b+z*y**nn
        row = square(q,y*U,0,b).coeff(y,nn+2)
        zero(f'origin row k={k}', row-((2-4*nn)*b*z-3*b*eta**2/2))
        uz = S.solve(row,z)[0]
        zero(f'origin U coefficient k={k}', uz+3*eta**2/(4*(4*k-3)))
        # Obtain the leading numerator and denominator directly; no series oracle.
        A = y*U.subs(z,uz)
        C = q*q+4*b*y
        tc = S.expand(4*A-C).coeff(y,2*k)/(8*b)
        zero(f'exact nonzero T coefficient k={k}',
             tc+k*eta**2/(2*b*(4*k-3)))
    q2,q3,a3,a4 = S.symbols('q2 q3 a3 a4')
    q = m+q2*y*y+q3*y**3
    A = -m*m/4+b*y+a3*y**3+a4*y**4
    N = S.expand(4*A-(q*q-2*m*q+4*b*y))
    check('m!=0: numerator through degree two vanishes', all(N.coeff(y,i)==0 for i in range(3)))
    zero('m!=0: first possible T coefficient', N.coeff(y,3)/(-2*m*m)+2*a3/(m*m))
    check('m!=0: a3=0 branch retained', N.subs(a3,0).coeff(y,3)==0)

def principal_part(expression, variable, root, order):
    """Exact finite Taylor division after cancelling the prescribed pole."""
    t = S.Dummy('t')
    regular = S.cancel(expression*(variable-root)**order)
    num, den = S.fraction(S.cancel(regular.subs(variable,root+t)))
    num, den = S.Poly(num,t), S.Poly(den,t)
    d0 = den.nth(0)
    assert d0 != 0
    cc = []
    for i in range(order):
        cc.append(S.cancel((num.nth(i)-sum(den.nth(j)*cc[i-j]
                      for j in range(1,i+1)))/d0))
    return sum(cc[i]*(variable-root)**(i-order) for i in range(order))

def contacts():
    t,z = S.symbols('t z')
    for e in range(1,4):
        for m in (S.Integer(0),S.Integer(2)):
            alpha, b = S.Integer(1), S.Integer(3)
            marker = alpha+t
            q = t**e*(2+3*t+t*t)
            A = S.Integer(0)
            for i in range(2*e,4*e):
                trial = A+z*t**i
                BB = m*q/4-b*marker/6
                EE = S.expand(6*(trial-q*q/4+BB)**2
                     -4*marker*trial*S.diff(trial,t)-6*BB**2+b*marker*q*q)
                row = EE.coeff(t,i)
                assert S.diff(row,z,2)==0 and row.coeff(z)!=0
                A += S.cancel(-row.subs(z,0)/row.coeff(z))*t**i
            T = (1-(q*q-2*m*q+4*b*marker)/(4*A))/(2*marker)
            forced = -2*b/(3*q*q)+m/(marker*q)-2*S.diff(q,t)/q
            zero(f'full contact PP e={e}, m={m}',
                 principal_part(T,t,0,2*e)-principal_part(forced,t,0,2*e))
            delta = S.expand(A-3*q*q/4)
            if m==0:
                check(f'exact Delta order e={e}',
                      all(delta.coeff(t,i)==0 for i in range(4*e-1))
                      and delta.coeff(t,4*e-1)!=0)
            # The other shared-root branch is not folded into a contact.
            simpleT = (1-(q*q-2*m*q+4*b*marker)/(-2*b*t))/(2*marker)
            zero(f'simple-A residue e={e}, m={m}',principal_part(simpleT,t,0,1)-1/t)
    k,h,j,tt,u,ss = S.symbols('k h j tt u ss')
    zero('distinct-root degree-count identity',
         (4*k-3)+(2*h-2*tt)+(2*j-ss-u)
         -(2*(k+h+j)-2)-(2*k-1-2*tt-u-ss))

def profile_residues():
    rng = random.Random(20260914)
    for case in range(4):
        rr = rng.sample([-4,-3,-2,-1,1,2,3,4],3)
        ee = [rng.randint(1,2),1,1]
        k,b = 2+case%2,S.Rational(case+2,3)
        q = y**k*S.prod((y-r)**e for r,e in zip(rr,ee))
        H,SS = (y-rr[0])**ee[0], y-rr[1]
        forced = -2*b/(3*q*q)-2*S.diff(q,y)/q
        T = principal_part(forced,y,rr[0],2*ee[0])+1/(y-rr[1])
        # Sum residues via coefficient at infinity, independently of root counts.
        pp1 = principal_part(1/(q*q),y,rr[0],2*ee[0])
        t = S.symbols('t')
        lcT = S.limit(y*T,y,S.oo)
        resinv = S.expand(pp1.subs(y,t+rr[0])).coeff(t,-1)
        zero(f'ordinary residue identity profile {case}',lcT-(1-2*ee[0]-2*b*resinv/3))
        phi = S.cancel(q*q*T*T+2*b*T/3)
        zero(f'weighted contact residue profile {case}',
             principal_part(phi,y,rr[0],1)-4*b*ee[0]/(3*(y-rr[0])))
        zero(f'weighted simple-A residue profile {case}',
             principal_part(phi,y,rr[1],1)-2*b/(3*(y-rr[1])))
        remainder = S.cancel(phi-2*b*(2*S.diff(H,y)/H+S.diff(SS,y)/SS)/3)
        check(f'weighted remainder polynomial profile {case}',S.denom(remainder).has(y)==False)
        # These are partial-fraction profiles, deliberately NOT full solutions.
        check(f'hostile: free profile violates exact source, case {case}',
              S.cancel(T.subs(y,0))!=0 or S.cancel(S.diff(T,y).subs(y,0))!=0)

def beta_moment(power, F):
    return S.factorial(power+5)*S.factorial(F-1)/S.factorial(power+F+5)

def mean_with_weight(poly, F, moment=0):
    terms = S.Poly(S.expand(poly),y).terms()
    return sum(c*beta_moment(power[0]+moment,F) for power,c in terms)

def two_point_m0():
    E0,F0,K,z = S.symbols('E0 F0 K z', nonzero=True)
    gam = 1+E0*(1-z)**2/K
    zero('two-point real-root quadratic elimination',
         (K*z*(z-gam)-F0*(z-1)**2)/(z-1)
         +(E0*z*z+(F0-E0-K)*z-F0))
    zero('quadratic discriminant',
         S.discriminant(E0*z*z+(F0-E0-K)*z-F0,z)
         -((F0-E0-K)**2+4*E0*F0))
    x = S.symbols('x')
    gam = (E0+F0*x*x)/(E0+F0*x)
    zero('moment contradiction is an exact square',
         F0*gam*gam-4*E0*(1-gam)
         -F0*(E0*(1-2*x)-F0*x*x)**2/(E0+F0*x)**2)
    jj = S.symbols('jj', integer=True, positive=True)
    F = S.symbols('F', positive=True)
    Lp = -y*(1-y)*S.diff(y**jj,y,2)-(6-(F+6)*y)*S.diff(y**jj,y)
    zero('energy operator symbolic eigenvalue',
         S.powsimp(Lp/y**(jj-1))-jj*(jj+F+5)*y+jj*(jj+5))
    nn = S.symbols('nn')
    zero('strict all-n bound gap',
         8*(nn+1)*(2*nn+1)-(4*nn*nn+24*nn+12)-(12*nn*nn-4))
    # Independent Gram integration, not a call to an eigenvalue theorem.
    for F in (1,3,7):
        for j in range(1,5):
            i = (j+1)%5
            lhs = j*(j+F+5)*beta_moment(i+j,F)-j*(j+5)*beta_moment(i+j-1,F)
            rhs = i*j*S.factorial(i+j+4)*S.factorial(F)/S.factorial(i+j+F+5)
            zero(f'energy Gram integration F={F}, i={i}, j={j}',lhs-rhs)
    for e in range(1,6):
        for F in (1,3,7):
            for alpha in (S.Rational(1,5),S.Rational(1,2),S.Rational(4,5)):
                p2 = (y-alpha)**(2*e-2)
                I = mean_with_weight(p2,F)
                gam = mean_with_weight(p2,F,1)/I
                check(f'strict moment e={e}, F={F}, alpha={alpha}',
                      F*gam*gam/(1-gam)<8*e*(2*e-1))
    for alpha in (S.Integer(-2),S.Rational(1,2),S.Integer(2)):
        for e,f in ((2,1),(2,3),(3,2)):
            integrand = S.Poly(y**5*(y-alpha)**(2*e-2)*(y-1)**(2*f-1),y)
            integral = sum(c/S.Integer(p[0]+1) for p,c in integrand.terms())
            check(f'regular two-point sign e={e}, f={f}, alpha={alpha}',integral<0)

def two_point_m_nonzero():
    e,f,n = S.symbols('e f n', integer=True, positive=True)
    v = e/(e+f)
    rho = v*(2*f+e+n)/(e+n+1)
    ra = v*(f+n)/(n+1)
    zero('all-e/f ratio difference from one',
         rho-1-(f*(e-n-1)-e)/((e+f)*(e+n+1)))
    zero('all-e/f consecutive ratio difference',
         ra-rho-v*(f*(e-n-1)-e)/((n+1)*(e+n+1)))
    for ee in range(1,10):
        for ff in (1,2,3,7,12):
            r = S.Rational(ee,ff)
            vv = S.Rational(ee,ee+ff)
            cc = [(1+r)**(-2*ff)*S.binomial(2*ff+2*ee-j-1,2*ee-j)*vv**(2*ee-j)
                  for j in range(1,2*ee+1)]
            dd = [(1+r)**(-ff)*sum(S.binomial(ff+l-1,l)*vv**l for l in range(ee-j+1))
                  for j in range(1,ee+1)]
            P0,P1 = sum(cc),sum((j+1)*c for j,c in enumerate(cc))
            Q0,Q1 = sum(dd),sum((j+1)*d for j,d in enumerate(dd))
            check(f'positive PP mean domination e={ee}, f={ff}', P1*Q0>P0*Q1)
            check(f'likelihood ratios e={ee}, f={ff}',
                  all(cc[j]*dd[j-1]>cc[j-1]*dd[j] for j in range(1,ee)))
            for delta in (0,1):
                B0 = (Q0+2*ee+delta*r)/P0
                check(f'source derivative contradiction e={ee}, f={ff}, delta={delta}',
                      -B0*P1+Q1+2*ee-delta*r*r<0)
            if ee<=3 and ff<=3:
                p=(1-y)**ee*(1+r*y)**ff
                PP=sum(c/(1-y)**(j+1) for j,c in enumerate(cc))
                QQ=sum(d/(1-y)**(j+1) for j,d in enumerate(dd))
                zero(f'PP square independent Taylor e={ee}, f={ff}',
                     principal_part(1/(p*p),y,1,2*ee)-PP)
                zero(f'PP linear independent Taylor e={ee}, f={ff}',
                     principal_part(1/(y*p),y,1,ee)-QQ)
                zero(f'exact two-root source normalization e={ee}, f={ff}',S.diff(p,y).subs(y,0))

def controls():
    m = S.symbols('m')
    q = y**3+m
    zero('hostile: d=3, b=0 family survives', square(q,-q*q/4,m,0))
    q = y**3
    check('hostile: divisibility without full equation is rejected', square(q,y**6,0,0)!=0)
    x = S.symbols('x')
    C = x*x*y*(y+1)**3
    D = x*y*(y+1)
    bracket = lambda P,Q: S.expand(S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x))
    zero('hostile: Abhyankar bracket, not a power claim', bracket(C,D)-C)
    P = x+y**16
    zero('hostile: triangular automorphism survives', bracket(P,y+P*P)-1)
    zero('hostile: composition is Jacobian zero', bracket(P,P*P))

def main():
    origins()
    contacts()
    profile_residues()
    two_point_m0()
    two_point_m_nonzero()
    controls()
    elapsed = time.monotonic()-START
    print(f'SUMMARY: {PASSES} PASS, {len(FAILURES)} FAIL, {elapsed:.3f} seconds')
    if FAILURES:
        raise SystemExit(1)
    if elapsed >= 60:
        raise SystemExit('Runtime contract exceeded')

if __name__ == '__main__':
    main()
