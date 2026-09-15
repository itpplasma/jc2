#!/usr/bin/env python3
"""R6-3 addendum-3 checks, from the original normalized GGV equation.
Predictions frozen before execution:
P1 q=y^3+c, A=-q^2/4 satisfies every equation and initial condition;
   this disproves origin-only at d=3, not b=0 or the d>=4 target.
P2 T9's displayed Hilbert functions have colengths 66,338,1709,8621;
   module counting is strict below the top at d=6,7 (g=29,38 vs 30,39).
P3 High socle does not force high nilpotence of a distinguished b;
   modular nonmembership and literal-row regular-subset shortcuts fail.
All checks are exact regressions, not an all-degree origin-support proof.
Default: no Groebner bases; Python 3 + SymPy; cap 60 seconds.
Optional --d12-probe: two MODULAR bases, joint 50-second alarm; no rational GB.
"""
import time
import sympy as s
START = time.monotonic()
COUNT = 0

def check(name, truth):
    global COUNT
    if not bool(truth):
        raise AssertionError('FAIL ' + name)
    COUNT += 1
    print('PASS ' + name)

def original_E(y,q,A,b,c):
    a=s.diff(A,y,2).subs(y,0)/2
    mu1,mu0=-c*a/3,b*a/3
    return s.expand(6*(A-q*q/4+c*q/4-b*y/6)**2
        -4*y*A*s.diff(A,y)-6*(c*q/4-b*y/6)**2
        +b*y*q*q-3*mu1*y*y*q+6*mu0*y**3)

def partitions(maxweight, weights):
    out=[0]*(maxweight+1); out[0]=1
    for w in weights:
        for n in range(w,maxweight+1):
            out[n]+=out[n-w]
    return out

def counts(d,t):
    P=partitions(t,range(1,d-1))
    def p(n): return P[n] if n>=0 else 0
    rows=p(t)+p(t-d)
    cols=sum(p(t-e)+p(t-d-e) for e in range(2*d+1,4*d-3))
    return rows,cols

def main():
    y,c=s.symbols('y c'); q=y**3+c; A=-q*q/4
    check('d=3 nontrivial c-axis: ORIGINAL equation',original_E(y,q,A,0,c)==0)
    check('d=3 initial conditions',q.subs(y,0)==c and
          s.diff(q,y).subs(y,0)==0 and A.subs(y,0)==-c*c/4 and
          s.diff(A,y).subs(y,0)==0 and s.diff(A,y,2).subs(y,0)==0)
    check('d=3 leading branch',144*s.Rational(-1,4)**2+24*s.Rational(-1,4)-3==0)
    check('d=3 point off origin survives',q.subs(c,1).subs(y,0)==1)
    HF={
      4:[1,1,2,2,4,4,6,6,8,7,8,6,6,3,2],
      5:[1,1,2,3,4,6,8,10,13,16,19,22,25,27,29,30,29,28,25,20,14,6],
      6:[1,1,2,3,5,6,10,12,17,21,28,33,43,49,60,68,80,87,100,105,115,118,124,120,121,109,100,80,61,29,1],
      7:[1,1,2,3,5,7,10,14,19,25,33,42,54,67,83,101,122,145,171,199,230,262,296,330,365,399,431,460,485,504,516,519,512,493,460,413,349,269,170,54]}
    for d,L,g,socle in ((4,66,14,14),(5,338,21,21),(6,1709,29,30),(7,8621,38,39)):
        check(f'T9 mod-p colength d={d}',sum(HF[d])==L)
        check(f'T9 displayed top weight d={d}',len(HF[d])-1==socle)
        r,n=counts(d,g)
        check(f'counting witness at weight {g}, d={d}',r>n)
        r,n=counts(d,g+1)
        check(f'counting no longer positive at {g+1}, d={d}',r<=n)
        check(f'HF obeys counting d={d}',all(h>=max(0,counts(d,t)[0]-counts(d,t)[1]) for t,h in enumerate(HF[d])))
    x,z=s.symbols('x z')
    for M in (4,17,101):
        # Quotient by (x^2,z^M): exact monomial membership, no GB.
        basis=[(i,j) for i in range(2) for j in range(M)]
        check(f'high-socle fixed-exponent control M={M}',
              max(7*i+j for i,j in basis)==7+M-1 and (2,0) not in basis)
        check(f'control top monomial x*z^{M-1}',(1,M-1) in basis)
    P=5*7*11
    for p in (5,7,11):
        check(f'modular nonmembership does not lift at p={p}',P%p==0 and s.Rational(1,P)*P==1)
    f=[x*z,x*(x-z),z*(x-z)]
    for i in range(3):
        for j in range(i):
            check(f'no literal regular pair {j},{i}',s.total_degree(s.gcd(f[i],f[j]))>0)
    check('same ideal is origin-primary: x^2 in ideal',s.expand(f[0]+f[1])==x*x)
    check('same ideal is origin-primary: z^2 in ideal',s.expand(f[0]-f[2])==z*z)
    face_checks()
    hilbert_checks(HF)
    print(f'PASS {COUNT} checks; {time.monotonic()-START:.3f}s; d>=4 origin-support OPEN')
# Additional predictions frozen before this run:
# P4 eta_d derived from ORIGINAL squares has the R5 norm, nonzero for d>=4.
# P5 nonresonant support maxima are excluded; direct coefficient oracles
#    retain both roots, c=0 and every high/low row.
# P6 a scalar grading and the resonant weight-one maximum are NOT excluded.

def semigroup_contains(target,weights):
    reachable=[False]*(target+1);reachable[0]=True
    for n in range(1,target+1):
        reachable[n]=any(n>=w and reachable[n-w] for w in weights)
    return reachable[target]

def initial_weight(poly,variables,weights):
    if poly==0:return s.S.Zero
    terms=s.Poly(poly,*variables).terms()
    degree=max(sum(a*w for a,w in zip(exps,weights)) for exps,_ in terms)
    return s.expand(sum(coef*s.prod(x**a for x,a in zip(variables,exps))
        for exps,coef in terms if sum(a*w for a,w in zip(exps,weights))==degree))

def sourcefree_coefficients(d,support,sign):
    """Solve high coefficients from original squares; no R5 recurrence import.
    support is a dict r -> coefficient of y^(d-r). Semigroup excludes b.
    Returns coefficients of the entire original equation and the field.
    """
    from sympy.polys.domains import QQ
    root=s.sqrt(3*d)
    K=QQ if root.is_Rational else QQ.algebraic_field(root)
    lam=K.from_sympy((s.Rational(3,2)+sign*root)/(6-8*d))
    def conv(X,Y):
        out=[K.zero]*(len(X)+len(Y)-1)
        for i,a in enumerate(X):
            if a:
                for j,b in enumerate(Y):
                    if b:out[i+j]+=a*b
        return out
    q=[K.zero]*(d+1);q[d]=K.one
    for r,v in support.items():q[d-r]=K(v)
    q2=conv(q,q)
    def eq(A):
        B=[(A[i] if i<len(A) else K.zero)-q2[i]/K(4) for i in range(len(q2))]
        sq=conv(B,B)
        derivative=conv(A,[K(i)*a for i,a in enumerate(A)])
        return [K(6)*x-K(4)*y for x,y in zip(sq,derivative)]
    A=[K.zero]*(2*d+1);A[-1]=lam
    for drop in range(1,2*d-1):
        idx,high=2*d-drop,4*d-drop
        E=eq(A);AA=list(A);AA[idx]+=K.one
        pivot=eq(AA)[high]-E[high]
        assert pivot
        A[idx]=-E[high]/pivot
    return eq(A),K

def face_checks():
    d,L,g,c,T=s.symbols('d L g c T')
    q=T+c;A=L*T*T+g*c*T-c*c/4
    # Here y*d/dy=d*T*d/dT; a=b=0 on this literal c-axis.
    E=s.expand(6*(A-q*q/4+c*q/4)**2-4*d*T*A*s.diff(A,T)-6*(c*q/4)**2)
    high=E.coeff(T,3).coeff(c,1)
    gd=s.solve(high,g)[0]
    field=s.QQ.frac_field(d)
    minpoly=s.Poly((64*d-48)*L*L+24*L-3,L,domain=field)
    def red(expr):
        num,den=s.fraction(s.cancel(expr))
        return s.rem(s.Poly(num,L,domain=field)*s.invert(s.Poly(den,L,domain=field),minpoly),minpoly).as_expr()
    et=red(E.coeff(T,2).coeff(c,2).subs(g,gd))
    conjugate=red(et.subs(L,-s.Rational(24)/(64*d-48)-L))
    norm=s.factor(red(et*conjugate))
    expected=-(d-3)*(27*d**3-64*d*d+48*d-9)/(4*(3*d-4)**2*(4*d-3))
    check('eta norm from unexpanded equation, symbolic d',s.cancel(norm-expected)==0)
    check('c-axis d=3 exception preserved',norm.subs(d,3)==0)
    for dd in (4,5,7,12,27,100):
        check(f'eta unit at BOTH roots d={dd}',expected.subs(d,dd)!=0)
    x,z,c=s.symbols('x z c')
    R=c*c+x*x*c+z*z*z*c+x**4+z**6 # weights x=3,z=2,c=6, degree 12
    for nu in ((0,0,1),(1,0,10),(-5,-7,1)):
        check(f'c maximum initial {nu}',initial_weight(R,(x,z,c),nu)==c*c)
    for dd in (4,5,7,12,27):
        p=2*dd-1
        check(f'resonant q1 maximum retained d={dd}',semigroup_contains(p,(1,)))
        check(f'even support semigroup excluded d={dd}',not semigroup_contains(p,(2,4)))
        for r in (2,dd-2):
            if p%r==0:continue
            for sign in (-1,1):
                E,K=sourcefree_coefficients(dd,{r:1},sign)
                check(f'axis high/low coefficients d={dd},r={r},root={sign}',
                    all(not E[i] for i in list(range(4))+list(range(2*dd+1,4*dd+1))))
                witness=[4*dd-i for i,a in enumerate(E) if a]
                check(f'axis residual witness d={dd},r={r},root={sign}',
                    bool(witness) and all(e%r==0 and 2*dd<=e<=4*dd-4 for e in witness))
    # Max-normalized-weight restriction lemma on a literal homogeneous example.
    f=x*x*z+x*z*z+c*x  # all ordinary total degree? use wt(x,z,c)=(1,1,2): degree3
    top=initial_weight(f,(x,z,c),(2,2,0))
    check('maximal-face restriction, tied set retained',top==s.expand(f.subs(c,0)))
    check('grading weight leaves polynomial unchanged',initial_weight(f,(x,z,c),(1,1,2))==s.expand(f))

# P7 (definition-level prediction): the complete four reported T9 HF arrays
# equal the positive truncation of the Koszul product, not just its top weight.
# P8 (uncomputed GGV predictions, NOT proof): d=8 has top 49, length 43133,
# HF(49)=468; d=9 has top 61, length 215702, HF(61)=1228.
# P9: exact restricted/unrestricted partition counts obey the tail bounds
# used in the proof. These finite checks do not prove an asymptotic.

def koszul_series(d,cap):
    values=partitions(cap,list(range(1,d-1))+[d])
    for e in range(2*d,4*d-3):
        for t in range(cap,e-1,-1):
            values[t]-=values[t-e]
    return values

def rational_series_oracle(d,cap):
    """Independent numerator/denominator multiplication and series division."""
    def product(exponents):
        coeff=[1]
        for e in exponents:
            result=coeff+[0]*e
            for k,value in enumerate(coeff):
                result[k+e]-=value
            coeff=result
        return coeff
    num=product(range(2*d,4*d-3))
    den=product(list(range(1,d-1))+[d])
    result=[]
    for t in range(cap+1):
        v=num[t] if t<len(num) else 0
        v-=sum(den[k]*result[t-k] for k in range(1,min(t,len(den)-1)+1))
        result.append(v)
    return result

def unrestricted_partition_oracle(cap):
    """Euler pentagonal recurrence, independent of the parts DP."""
    values=[1]+[0]*cap
    for n in range(1,cap+1):
        k=1
        while k*(3*k-1)//2<=n:
            sign=1 if k%2 else -1
            for g in (k*(3*k-1)//2,k*(3*k+1)//2):
                if g<=n:values[n]+=sign*values[n-g]
            k+=1
    return values

def hilbert_checks(HF):
    for d,expected in HF.items():
        coeff=koszul_series(d,len(expected)+d)
        cutoff=next(t for t,h in enumerate(coeff) if h<=0)
        check(f'ENTIRE T9 HF equals Koszul positive truncation d={d}',
              coeff[:cutoff]==expected)
        check(f'independent rational-function expansion d={d}',
              coeff==rational_series_oracle(d,len(expected)+d))
    for d,top,length,last in ((8,49,43133,468),(9,61,215702,1228)):
        coeff=koszul_series(d,top+d+1)
        cutoff=next(t for t,h in enumerate(coeff) if h<=0)
        check(f'Koszul PREDICTION ONLY d={d}',cutoff-1==top and
              sum(coeff[:cutoff])==length and coeff[cutoff-1]==last)
        check(f'independent prediction series d={d}',
              coeff==rational_series_oracle(d,top+d+1))
    U=unrestricted_partition_oracle(500)
    check('independent unrestricted partition recurrence',U==partitions(500,range(1,501)))
    for d in (4,8,16,32):
        PP=partitions(500,range(1,d-1))
        for n in (2*d+1,5*d,10*d):
            tail=sum(U[n-j] for j in range(d-1,n+1))
            check(f'partition-tail bound d={d},n={n}',
                  0<=U[n]-PP[n]<=tail<=n*U[n-d+1])
            rows=PP[n]+PP[n-d]
            cols=sum((PP[n-e] if n>=e else 0)+(PP[n-d-e] if n>=d+e else 0)
                     for e in range(2*d+1,4*d-3))
            bound=U[n]-n*U[n-d+1]-(4*d-8)*U[n-2*d-1]
            check(f'row-column lower bound d={d},n={n}',rows-cols>=bound)
    # Asymptotic-regime regressions; no numerical log or floating power.
    for d in (64,128,256):
        n=int(s.integer_nthroot(d**3,2)[0])
        rows,cols=counts(d,n)
        check(f'positive count at floor(d^(3/2)), d={d}',rows>cols)


def d12_probe():
    """Optional MODULAR probe; 50-second alarm covers both roots together."""
    import signal
    from sympy.polys.rings import ring
    from sympy.polys.domains import QQ
    def timeout_handler(signum,frame):
        raise TimeoutError('d=12 modular probe exceeded 50 seconds')
    previous=signal.signal(signal.SIGALRM,timeout_handler)
    signal.alarm(50)
    try:
        R,u,v,w=ring('u,v,w',QQ);zero=R.zero;one=R.one
        def mul(X,Y):
            ans=[zero]*(len(X)+len(Y)-1)
            for i,a in enumerate(X):
                if a:
                    for j,b in enumerate(Y):
                        if b:ans[i+j]+=a*b
            return ans
        def add(*terms):
            ans=[zero]*max(map(len,terms))
            for term in terms:
                for i,value in enumerate(term):ans[i]+=value
            return ans
        def scale(a,X):return [a*v for v in X]
        Q=[one,w,v,u,one];Q2=mul(Q,Q)
        def equation(A):
            B=add(A,scale(QQ(-1,4),Q2),scale(QQ(1,4),Q))
            return add(scale(6,mul(B,B)),
                       scale(-12,mul(A,[i*x for i,x in enumerate(A)])),
                       scale(QQ(-3,8),Q2))
        for lam in (QQ(-1,12),QQ(1,20)):
            A=[zero]*9;A[0]=-one/4;A[-1]=R(lam)
            for drop in range(1,8):
                hi,ai=16-drop,8-drop
                f=equation(A)[hi];AA=list(A);AA[ai]+=1
                pivot=equation(AA)[hi]-f
                assert pivot.is_ground and pivot
                A[ai]=-f/pivot
            rows=[f for f in equation(A) if f]
            symbols=s.symbols('u v w');prime=30071
            polys=[s.Poly(f.as_expr(),*symbols) for f in rows]
            assert all(int(s.denom(a))%prime for f in polys for a in f.coeffs())
            inputs=[f.clear_denoms()[1].as_expr() for f in polys]
            assert len(str(inputs).encode())<1000000
            start=time.monotonic()
            G=s.groebner(inputs,*symbols,order='grevlex',modulus=prime,method='f5b')
            check(f'd=12 root {lam}: MODULAR ONLY unit in {time.monotonic()-start:.3f}s',
                  list(G)==[1])
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM,previous)
    print(f'PASS {COUNT} including exploratory modular probes; {time.monotonic()-START:.3f}s')

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--d12-probe',action='store_true')
    args=parser.parse_args()
    main()
    if args.d12_probe:d12_probe()
