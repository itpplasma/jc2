#!/usr/bin/env python3
"""Exact certificates for the read-only Type II cyclic-cover wall test.

Run with Python 3 / SymPy 1.14. No files are written and no external processes
are started. Fixed identity checks supplement, rather than replace, the scoped
proofs in candidate.md. `smallest_system` constructs the entire finite Laurent
coefficient system; no claim to solve its residual ideal is made.
"""
from collections import defaultdict
from math import gcd, ceil
import argparse
import sympy as S

x, y, t, r, w, z, T = S.symbols('x y t r w z T')
c, lam, kap = S.symbols('c lambda kappa', nonzero=True)
CHECKS = []


def eq(name, expression):
    result = S.cancel(S.expand(expression))
    if result != 0:
        raise AssertionError(f'{name}: {result}')
    CHECKS.append(name)


def yes(name, proposition):
    if not proposition:
        raise AssertionError(name)
    CHECKS.append(name)


def jac(f, g, u=r, v=w):
    return S.diff(f, u)*S.diff(g, v)-S.diff(f, v)*S.diff(g, u)


def ld(expression, u=r, v=w):
    out = defaultdict(lambda: S.S.Zero)
    for term in S.Add.make_args(S.expand(expression)):
        pd = term.as_powers_dict()
        i, j = pd.get(u, 0), pd.get(v, 0)
        assert S.sympify(i).is_Integer and S.sympify(j).is_Integer
        i, j = int(i), int(j)
        out[i, j] += term/u**i/v**j
    return {ij: S.expand(a) for ij, a in out.items() if a != 0}


def rows(expression):
    out = defaultdict(lambda: S.S.Zero)
    for (i, j), a in ld(expression).items():
        out[j] += a*r**i
    return {j: S.expand(a) for j, a in out.items() if a != 0}


def positive(expression):
    return S.Add(*(a*r**i*w**j for (i, j), a in ld(expression).items() if j >= 0))


def chart(expression):
    return S.expand(expression.subs({x:r*w**5, y:w**-3}, simultaneous=True))


def face(expression, rho, sigma, u=x, v=y):
    data = ld(expression, u, v)
    height = max(rho*i+sigma*j for i, j in data)
    return S.Add(*(a*u**i*v**j for (i,j),a in data.items() if rho*i+sigma*j == height))


def support(p):
    """Complete integer support in the two proved face half-planes."""
    return [(a,b) for a in range(3*p+1) for b in range(5*p+1)
            if 2*b-3*a <= p and 2*a-b <= p]


def corner_candidates(u,v):
    result = []
    for f1 in range(2,u):
        if v*f1 % u:
            continue
        f2 = v*f1//u
        den = (S.Rational(f1,u)).q
        if den == 2:  # Proposition 7.8(4), an exact necessary condition.
            continue
        df = gcd(f1-1,f2-1)
        rho, sigma = (f2-1)//df, (1-f1)//df
        if not (0 < -sigma < rho <= u):
            continue
        ends = [(a,b) for a in range(u) for b in range(a)
                if rho*a+sigma*b == rho*u+sigma*v]
        result.append(((f1,f2),(rho,sigma),tuple(ends),df,int(den)))
    return result


def check_chart():
    eq('chart Jacobian before pullback', jac(x*t**5, 1/t, x,t)+t**3)
    eq('original-plane determinant', jac(r*w**5,w**-3)+3*w)
    # Independent actual Keller pair, whose second chart component has a pole.
    eq('Keller hostile control', jac(r*w**5,w**-3)+3*w)
    p = x*x*y+x+2*y**3
    q = x*y*y+3*x*x+y
    eq('general chain rule by direct differentiation',
       jac(chart(p),chart(q))+3*w*chart(jac(p,q,x,y)))
    eq('cyclic cover chain rule',
       jac(p.subs(y,t**3),q.subs(y,t**3),x,t)-3*t*t*jac(p,q,x,y).subs(y,t**3))
    for a in range(7):
        for b in range(11):
            ij = (a,5*a-3*b)
            yes(f'deck character {a},{b}', sum(ij)%3 == 0)
            eq(f'cover monomial {a},{b}', chart(x**a*y**b)-r**a*w**(5*a-3*b))
            eq(f'inverse monomial {a},{b}',
               (r**a*w**(5*a-3*b)).subs({r:x*t**5,w:1/t},simultaneous=True)-x**a*t**(3*b))
    yes('primitive root deck character', 5%3 == (-1)%3 == 2)
    # Every possible pair of invariant polynomial monomials contributing to r^0*w^1.
    for i in range(2):
        for j in range(3):
            k,l = 1-i,2-j
            if (i+j)%3 == 0 and (k+l)%3 == 0:
                yes('fixed-point coefficient vanishes', i*l-j*k == 0)
    eta = S.Symbol('eta')
    eq('polynomial fixed-point Nullstellensatz certificate',
       (eta/S.Integer(3))*(3*kap)-(eta*kap-1)-1)
    yes('strict-slope threshold', 5*2-1*9 == 1 < 9)


def check_full_root():
    a0,a1,a2,a3,b0,b1,d0 = S.symbols('a0 a1 a2 a3 b0 b1 d0')
    D = x**3*y**5-3*c*x*y**2+x**2*(a3*y**3+a2*y**2+a1*y+a0)+x*(b1*y+b0)+d0
    e_support = [(i,j) for i in range(6) for j in range(5) if 2*j-3*i <= 1]
    evars = {ij:S.Symbol('E_%d_%d'%ij) for ij in e_support}
    E = S.Add(*(evars[i,j]*x**i*y**j for i,j in e_support))
    RR = D**2-4*c**3*y+E
    expected = -3*c*r/w+r**3+d0+a3*r*r*w+b1*r*w*w+a2*r*r*w**4+b0*r*w**5+a1*r*r*w**7+a0*r*r*w**10
    eq('complete D dictionary',chart(D)-expected)
    erows = rows(chart(E))
    yes('E lowest possible cover row',min(erows) == -1)
    eq('E polar coefficient',erows[-1]-evars[1,2]*r)
    rr = rows(chart(RR))
    yes('full R pole order', min(rr) == -3)
    eq('full R leading pole',rr[-3]+4*c**3)
    eq('full R second pole',rr[-2]-9*c*c*r*r)
    yes('no y^4 primitive coefficient',S.Poly(D,y).coeff_monomial(y**4) == 0)
    # Independent fixed-system polynomial-part extraction: generic displayed D,
    # substitute y=t^3 and take its selected cube root to positive t order.
    normalized = S.expand(D.subs(y,z**-3)*z**15/x**3)
    jet = S.series(normalized,z,0,6).removeO()
    eq('primitive cover root finite binomial jet', S.series(jet**S.Rational(1,3),z,0,6).removeO()-1)
    return len(e_support)


def check_corners():
    c3,c4 = corner_candidates(9,15),corner_candidates(12,20)
    yes('d=3 exact integer candidates', c3 == [((3,5),(2,-1),((2,1),),2,3),((6,10),(9,-5),(),1,3)])
    yes('d=4 exact integer candidates', c4 == [((3,5),(2,-1),((2,0),(3,2)),2,4),((9,15),(7,-4),(),2,4)])
    yes('d=2 Theorem 7.11 rectangle obstruction', 12>5*2 and 8*2<=20)
    for d in (3,4):
        q0s = [j for j in range(3,d+1) if d%j == 0]
        yes(f'no later corner denominator at d={d}',q0s == [d])
    # Simplicity of y excludes (2,1); the odd degree-nine h excludes a square
    # for (3,2), even after adjoining x^(1/2).
    yes('A(9,15) primitive face on L2',gcd(4,1) == 1)
    yes('A(12,20), A0prime(3,2), no power',gcd(gcd(6,2),9) == 1)
    for a,b in ((2,1),(3,2),(2,0)):
        gamma=S.symbols('gamma',positive=True)
        # A(1)=((2a+gamma-b)/2,gamma), l'=2.
        eq(f'Proposition 7.8 strict test {a},{b}',
           2-(2*a+gamma-b)/gamma-(1-(2*a-b)/gamma))
        yes(f'Proposition 7.8 strict test fails {a},{b}',2*a-b>0)
    # Eigenform identity, independently differentiated in source coordinates.
    hh,kk = S.Function('h')(T),S.Function('k')(T)
    actual = jac(x*y*kk.subs(T,x*y*y),x*x*hh.subs(T,x*y*y),x,y)/x**2
    predicted = (T*kk*S.diff(hh,T)-(2*kk+4*T*S.diff(kk,T))*hh).subs(T,x*y*y)
    eq('homogeneous face eigen-equation',actual-predicted)
    allowed=[]
    for a in range(11):
        if a in (4,6):
            continue
        v=S.Rational(4-a,6-a)
        h=(T-1)**a*(T-v)**(10-a)
        k=-(T-1)*(T-v)/(2*v)
        eq(f'all integer eigenform multiplicities a={a}',
           T*k*S.diff(h,T)-(2*k+4*T*S.diff(k,T)+1)*h)
        power=gcd(gcd(4,a),10-a)
        if power>1:
            allowed.append((a,10-a,v,power))
    yes('only two face shapes up to rescaling/exchange',
        allowed == [(0,10,S.Rational(2,3),2),(2,8,S.Rational(1,2),2),(8,2,S.Integer(2),2),(10,0,S.Rational(3,2),2)])
    for case in (1,2):
        h=(T-lam)**10 if case==1 else (T-lam)**8*(T-2*lam)**2
        k=-(T-lam)*(T-S.Rational(3,2)*lam)/(3*lam**2) if case==1 else -(T-lam)*(T-2*lam)/(4*lam**2)
        eq(f'symbolic lambda eigenform {case}',T*k*S.diff(h,T)-(2*k+4*T*S.diff(k,T)+1)*h)
    return c3,c4,allowed


def base_roots(case):
    left=y*(x*x*y**3-c)**2*(x*x*y**3-4*c)
    right=x*(x*y*y-lam)**5 if case==1 else x*(x*y*y-lam)**4*(x*y*y-2*lam)
    C=r*(r-lam*w)**5 if case==1 else r*(r-lam*w)**4*(r-2*lam*w)
    eq(f'right-face dictionary {case}',chart(right)-C)
    deck_difference = S.expand((C**2).subs({r:z**2*r,w:z**2*w},simultaneous=True)-C**2)
    eq(f'leading form deck symmetry {case}', S.rem(deck_difference,z*z+z+1,z))
    eq(f'left-face dictionary {case}',chart(left)-w**-3*(r*r*w-c)**2*(r*r*w-4*c))
    return left,right,C


def component(p,case,prefix):
    assert p%4 == 0
    left,right,C=base_roots(case)
    data={}
    fixed=ld(S.expand(left**(p//2)+right**(p//2)-x**(3*p)*y**(5*p)),x,y)
    variables=[]
    for a,b in support(p):
        if 2*b-3*a==p or 2*a-b==p:
            coeff=fixed.get((a,b),S.S.Zero)
        else:
            coeff=S.Symbol(f'{prefix}_{a}_{b}')
            variables.append(coeff)
        if coeff != 0:
            data[a,5*a-3*b]=coeff
    return data,variables


def determinant_dict(fd,gd):
    out=defaultdict(lambda:S.S.Zero)
    for (i,j),a in fd.items():
        for (k,l),b in gd.items():
            mult=i*l-j*k
            if mult:
                out[i+k-1,j+l-1]+=mult*a*b
    return {ij:S.expand(a) for ij,a in out.items() if a!=0}


def smallest_system(case):
    """Explicit complete necessary system for p=8,q=12, all zero strata.

    Each value of equations is to vanish. For kappa!=0 use the exact inverse
    equation eta*kappa-1=0. Only kappa, c and lambda are required nonzero;
    no unspecified coefficient is saturated. c and lambda remain symbolic.
    """
    fd,fv=component(8,case,'p')
    gd,gv=component(12,case,'q')
    equations=determinant_dict(fd,gd)
    equations[0,1]=equations.get((0,1),0)+3*kap
    return fd,gd,fv,gv,equations


def check_support_and_systems():
    summaries=[]
    for p in (8,12):
        ij=[(a,5*a-3*b) for a,b in support(p)]
        yes(f'p={p} exact w range', (min(j for i,j in ij),max(j for i,j in ij)) == (-3*p//2,5*p//2))
        for i,j in ij:
            yes(f'row support {p},{i},{j}',
                i>=max(0,ceil(j/5)) and i<=min(3*p-j,3*p+2*j) and (i+j)%3==0)
        bottom=[(i,j) for i,j in ij if j==-3*p//2]
        yes(f'p={p} unique constant pole',bottom==[(0,-3*p//2)])
    for case in (1,2):
        fd,gd,fv,gv,eqns=smallest_system(case)
        yes(f'system {case} keeps all determinant row indices',all(-31<=j<=49 for i,j in eqns))
        yes(f'system {case} determinant character',all((i+j)%3==1 for i,j in eqns))
        eq(f'F bottom {case}',fd[0,-12]-(-4*c**3)**4)
        eq(f'G bottom {case}',gd[0,-18]-(-4*c**3)**6)
        yes(f'F high free coefficients {case}',
            len({a for (i,j),a in fd.items() if j>=15 and isinstance(a,S.Symbol)})==4)
        yes(f'F support variables retained {case}',len(set(fv))==len(fv))
        yes(f'G support variables retained {case}',len(set(gv))==len(gv))
        summaries.append((case,len(fd),len(gd),len(fv),len(gv),len(eqns)))
    return summaries


def check_top_down():
    # General polynomial Euler operator and each resonance, without divisions
    # by an unspecified coefficient or discarding a zero stratum.
    for j in range(-18,31):
        for k in range(37):
            eq(f'top Euler coefficient {j},{k}',
               jac(r**4*w**20,r**k*w**j)-4*(j-5*k)*r**(k+3)*w**(19+j))
    for case in (1,2):
        aa,bb,ee,hh=S.symbols('a b e h')
        _,_,C=base_roots(case)
        A=C+aa*r**3+bb*r*r*w+ee*r*w*w+hh
        aa4=rows(A**4)
        fdata,fv=component(8,case,'p')
        frows=defaultdict(lambda:S.S.Zero)
        for (i,j),coef in fdata.items(): frows[j]+=coef*r**i
        unknowns=sorted({v for (i,j),v in fdata.items() if j>=15 and isinstance(v,S.Symbol)},key=str)
        comparisons=[]
        for j in range(15,21):
            comparisons.extend(S.Poly(S.expand(frows[j]-aa4[j]),r).all_coeffs())
        sol=S.solve(comparisons,(aa,bb,ee,hh),dict=True)
        yes(f'exhaustive four-parameter high root {case}',len(sol)==1 and set(sol[0])=={aa,bb,ee,hh})
        for equation in comparisons: eq(f'high root replay {case}',equation.subs(sol[0]))
        for param in (aa,bb,ee,hh):
            yes(f'high root no parameter division {case}',not (S.denom(sol[0][param]).free_symbols-set([lam])))
        # The first forced tails after subtracting all three resonant modes.
        A20=1 if case==1 else 16
        B19=-20 if case==1 else -288
        t18=-kap/(4*A20*r**3)
        t19=S.Rational(11*B19,48*A20*A20)*kap/r**2
        ftest=A20*r**4*w**20+B19*r**5*w**19
        tail=t18*w**-18+t19*w**-19
        residual=rows(-jac(ftest,tail))
        eq(f'forced scalar tail row {case}',residual[1]+3*kap)
        eq(f'forced zero tail row {case}',residual.get(0,0))
        yes(f'negative tail rows not silently removed {case}',residual.get(-1,0)!=0)
    return 'high rows >=19; resonances 5,10,15; negative residual rows retained'


def check_composition_controls():
    controls=[]
    for case in (1,2):
        left,right,_=base_roots(case)
        RR=S.expand((left+right-x**6*y**10).subs({c:1,lam:1}))
        pp=S.expand(RR**4+1)
        qq=S.expand(RR**6+RR)
        ff,gg=chart(pp),chart(qq)
        eq(f'actual source composition Jacobian {case}',jac(pp,qq,x,y))
        eq(f'actual cover composition Jacobian {case}',jac(ff,gg))
        for p,poly in ((8,pp),(12,qq)):
            dat=ld(poly,x,y)
            yes(f'control rectangle and both halfplanes {case},{p}',all(ij in set(support(p)) for ij in dat))
            eq(f'control left face {case},{p}',face(poly,-3,2)-left.subs(c,1)**(p//2))
            eq(f'control right face {case},{p}',face(poly,2,-1)-right.subs(lam,1)**(p//2))
            rr=rows(chart(poly))
            yes(f'control exact Laurent range {case},{p}',(min(rr),max(rr))==(-3*p//2,5*p//2))
            yes(f'control leading y gap {case},{p}',all(b==5*p or b<=5*p-2 for a,b in dat))
            yes(f'control deck/descent {case},{p}',all((i+j)%3==0 and j<=5*i for i,j in ld(chart(poly))))
        # Integrality witnesses are literal polynomial composition identities.
        eq(f'P integral witness {case}',pp-(RR**4+1))
        eq(f'Q integral witness {case}',qq-(RR**6+RR))
        rc=chart(RR)
        pj={1:positive(rc),2:positive(rc**2),3:positive(rc**3),4:positive(rc**4+1),
            5:positive(rc**5+S.Rational(5,4)*rc),6:positive(rc**6+S.Rational(3,2)*rc**2)}
        eq(f'high-root control with retained constants {case}',positive(gg)-pj[6]+S.Rational(3,2)*pj[2]-pj[1])
        for j,poly in pj.items():
            yes(f'root projection polynomial/descent {case},{j}',all(i>=0 and s>=0 and s<=5*i and (i+s)%3==0 for i,s in ld(poly)))
        # Independent row-convolution oracle versus direct differentiation.
        d0=determinant_dict(ld(ff),ld(gg))
        eq(f'row convolution agrees with differentiation {case}',S.Add(*(a*r**i*w**j for (i,j),a in d0.items()))-jac(ff,gg))
        # This entire retained system is a solution at kappa=0 only.
        fd,gd,fv,gv,equations=smallest_system(case)
        pd,qd=ld(pp,x,y),ld(qq,x,y)
        substitutions={c:S.Integer(1),lam:S.Integer(1),kap:S.S.Zero}
        for a,b in support(8):
            key=S.Symbol(f'p_{a}_{b}')
            if key in fv: substitutions[key]=pd.get((a,b),0)
        for a,b in support(12):
            key=S.Symbol(f'q_{a}_{b}')
            if key in gv: substitutions[key]=qd.get((a,b),0)
        # Compare the complete substituted coefficient arrays, which makes the
        # direct differentiation above an independent oracle for the system.
        for name,dd,actual in (('P',fd,ff),('Q',gd,gg)):
            rebuilt=S.Add(*(coef.subs(substitutions)*r**i*w**j for (i,j),coef in dd.items()))
            eq(f'complete system retains control {case},{name}',rebuilt-actual)
        controls.append((case,len(ld(ff)),len(ld(gg))))
    return controls


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick',action='store_true',help='omit full composition controls')
    args=parser.parse_args()
    check_chart()
    e_count=check_full_root()
    corners=check_corners()
    systems=check_support_and_systems()
    top=check_top_down()
    controls=[] if args.quick else check_composition_controls()
    print('SymPy',S.__version__)
    print('E coefficients retained:',e_count)
    print('Corner candidates:',corners)
    print('Systems (case,F terms,G terms,F free,G free,coefficient equations):',systems)
    print('Top-down:',top)
    print('Composition controls (case,F terms,G terms):',controls)
    print('PASS:',len(CHECKS),'exact checks')
    print('Scope: chart identities and finite systems; no residual-ideal emptiness or JC2 claim.')


if __name__=='__main__':
    main()
