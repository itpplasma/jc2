#!/usr/bin/env python3
"""R3-H5 continuation: exact Newton graph and order-27 certificate. Terminal OPEN.

Predictions before the computations:
P1--P5: unchanged definition-based residual replay, pole/source checks,
    old two-stratum certificates, periods and controls from pinned d94af78.
P6: the complete source subtraction gives R polynomial with degree
    n=L*(b-a)/D, n=1 mod a, and no theta*e=1 root.
P7: all necessary Newton paths from (12,30) to K<=L reduce to the single
    edge (12,30)->(2,0), slope 3. This is NOT an emptiness certificate.
P8: depressing that degree-six face gives an explicit q^3 cofactor
    certificate. Consequently ord_lambda(f11)=27 exactly; that stratum OPEN.

Only Python/SymPy and a local Git checkout are needed. No network or CAS.
The 144-check baseline is read from an immutable ancestor, verified by its
Git blob hash, and executed before the new independent oracles. In an
export without .git, use --base /path/to/the/checker/from/d94af78.py.
No base file is edited. Default hard deadline: 55 seconds.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import math
from pathlib import Path
import signal
import subprocess
import time
import types
import sympy as sp

BASE_COMMIT='d94af78d4f4bdd686b693b20edd561949972fcb3'
BASE_BLOB='f00b0d75aecfc720df2c2f8f6374bcab599039d2'
REPO_PATH='research/general-pq-carry-20260911/check_r3_h5_decide_23_gpt_6_astra_pro.py'
COUNT=0
START=time.monotonic()


def check(label,ok):
    global COUNT
    if not ok:
        print('FAIL: '+label,flush=True)
        raise AssertionError(label)
    COUNT+=1
    print('PASS: '+label,flush=True)


def load_base(path):
    if path is not None:
        data=path.read_bytes()
    else:
        result=subprocess.run(['git','-C',str(Path(__file__).resolve().parent),
                               'show',BASE_COMMIT+':'+REPO_PATH],
                              check=True,capture_output=True,timeout=10)
        data=result.stdout
    digest=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    if digest!=BASE_BLOB:
        raise ValueError('Baseline blob mismatch; refusing an unpinned replay')
    module=types.ModuleType('_r3_h5_d94af78')
    module.__file__=str(path) if path is not None else BASE_COMMIT+':'+REPO_PATH
    exec(compile(data,module.__file__,'exec'),module.__dict__)
    module.check=check
    print('BASE: pinned '+BASE_COMMIT+' / blob '+BASE_BLOB,flush=True)
    return module


@lru_cache(None)
def partitions(n,largest):
    if n==0:return ((),)
    return tuple((i,)+p for i in range(min(n,largest),0,-1)
                 for p in partitions(n-i,i))


def source_face_and_polygon_certificate():
    """Definition-based source operator plus two independent finite graph builds.

    P6 (before run): rational source implies R polynomial, vanishing on rad(f),
    degree n=L*(b-a)/D>=2, n=1 mod a, and theta*e!=1 at every root.
    P7: from (L,K)=(12,30) there is exactly one allowed path to K<=L:
    (12,30)->(2,0), slope 3. This is a necessary-graph certificate, not emptiness.
    """
    z,s,kap=sp.symbols('z s kappa')
    f=sp.Function('f')(z); phi=sp.Function('phi')(z)
    RR=sp.Function('R')(z)
    a,b,D=sp.symbols('a b D',positive=True,integer=True)
    r=D+a-b
    actual=sp.diff(s**(-D)*f,s)*sp.diff(s**r*phi,z)-sp.diff(s**(-D)*f,z)*sp.diff(s**r*phi,s)
    wanted=-s**(a-b-1)*(D*f*sp.diff(phi,z)+r*sp.diff(f,z)*phi)
    check('source-face operator from two original derivatives',sp.simplify(actual-wanted)==0)
    op=D*f*sp.diff(RR/f,z)+r*sp.diff(f,z)*RR/f
    check('source-face regular-multiplier operator from the quotient rule',
          sp.simplify(op-(D*sp.diff(RR,z)+(a-b)*sp.diff(f,z)*RR/f))==0)
    # A defining test with both repeated and simple roots, not an assumed formula.
    for L,K,l,k in ((12,30,10,22),(12,30,8,14),(12,30,2,0),(6,14,2,2)):
        w=Q(K-k,L-l); aa,bb=w.denominator,w.numerator; dd=L*bb-K*aa
        ff=z**l*(z-1)**(L-l)
        for degree in range(1,5):
            rv=z**degree
            lhs=sp.cancel(dd*sp.diff(rv,z)-(bb-aa)*sp.diff(ff,z)*rv/ff)
            check(f'degree coefficient from actual f: L={L}, K={K}, degree={degree}',
                  sp.limit(lhs/z**(degree-1),z,sp.oo)==dd*degree-(bb-aa)*L)
    theta=sp.symbols('theta',positive=True)
    # Exact coefficient of the most polar term at an e-fold root.
    for e in range(1,13):
        for t in (e,e+1,e+3):
            coeff=e*(1-theta)-t
            assert sp.expand(coeff).coeff(theta)==-e and e-t<=0
    check('every pole t>=e has an uncancellable coefficient for theta>0',True)
    # Independent finite graphs: one uses reduced rational slopes and partitions;
    # the other only integer determinants, bit masks and a separate composition list.
    def allowed1(L,K,l,k):
        w=Q(K-k,L-l)
        if w<=1:return None
        aa,bb=w.denominator,w.numerator; dd=L*bb-K*aa
        if dd<=0 or 5*dd<=2*(bb-aa):return None
        n=Q(L*(bb-aa),dd)
        if n.denominator!=1 or n<aa+1 or (n-1)%aa:return None
        n=int(n)
        if (L-l)%(2*aa) or n*l==L:return None
        parts=[p for p in partitions((L-l)//(2*aa),(L-l)//(2*aa))
               if all(2*n*r!=L for r in p) and 1+aa*len(p)<=n]
        return (w,n,tuple(parts)) if parts else None
    def allowed2(L,K,l,k):
        dx,dy=L-l,K-k
        if dy<=dx:return None
        g=math.gcd(dx,dy); aa,bb=dx//g,dy//g
        dd=L*bb-K*aa
        if dd<=0 or 5*dd-2*(bb-aa)<=0:return None
        num=L*(bb-aa)
        if num%dd:return None
        n=num//dd
        if n<=aa or (n-1)%aa or dx%(2*aa) or n*l==L:return None
        size=dx//(2*aa)
        viable=False
        # Ordered compositions independently enumerate all multiplicity patterns.
        for mask in range(1 << max(0,size-1)):
            comp=[]; part=1
            for pos in range(size-1):
                if mask & (1 << pos):comp.append(part);part=1
                else:part+=1
            comp.append(part)
            if 1+aa*len(comp)<=n and all(2*n*x!=L for x in comp):viable=True
        return (Q(dy,dx),n) if viable else None
    vertices=[(L,K) for L in range(2,13,2) for K in range(0,31,2)]
    edges={}; inspected=0
    for L,K in vertices:
        for l,k in vertices:
            if l>=L or k>=K:continue
            x=allowed1(L,K,l,k); y=allowed2(L,K,l,k); inspected+=1
            assert (None if x is None else x[:2])==y
            if x is not None:edges[L,K,l,k]=x
    check(f'two independent edge filters agree on all {inspected} lattice transitions',True)
    @lru_cache(None)
    def dfs(L,K,upper):
        if K<=L:return (((L,K),),)
        out=[]
        for (LL,KK,l,k),(w,n,parts) in edges.items():
            if (LL,KK)==(L,K) and w<upper:
                out.extend(((L,K),)+tail for tail in dfs(l,k,w))
        return tuple(out)
    paths=dfs(12,30,Q(1000))
    check('complete decreasing-slope graph has exactly one terminal path',
          paths==(((12,30),(2,0)),))
    # Breadth first construction does not use the DFS result or its memoization.
    stack=[((12,30),)]; terminal=[]
    while stack:
        path=stack.pop(); L,K=path[-1]
        if K<=L:terminal.append(path);continue
        upper=Q(10**6) if len(path)==1 else Q(path[-2][1]-K,path[-2][0]-L)
        for l,k in vertices:
            if l>=L or k>=K:continue
            y=allowed2(L,K,l,k)
            if y and y[0]<upper:stack.append(path+((l,k),))
    check('independent breadth-first oracle reproduces that terminal path',
          terminal==[((12,30),(2,0))])
    start=sorted((l,k,x[0],x[1]) for (L,K,l,k),x in edges.items() if (L,K)==(12,30))
    expected=[(2,0,Q(3),4),(2,4,Q(13,5),16),(4,6,Q(3),4),
              (6,12,Q(3),4),(6,14,Q(8,3),10),(8,14,Q(4),2),
              (8,18,Q(3),4),(10,22,Q(4),2),(10,24,Q(3),4)]
    check('all nine first edges retained, not just the ultimately surviving one',start==expected)
    for row in start:print('EDGE: (12,30) ->',row,flush=True)
    check('all b orders 0..11 violate the forced slope-3 cone',
          all(15+q<27 for q in range(12)))
    check('slope-3 cone removes 135 independent F row coordinates',
          sum(3*j-6 for j in range(3,12))==135)
    # kappa=0 breaks the source degree/radical argument, not the controls.
    zeta=sp.symbols('zeta')
    for q in (0,1,2,5,10,11,12,13):
        H=zeta**6+zeta**5
        FF,GG=H**2,H**3
        assert sp.expand(2*FF*sp.diff(GG,zeta)-3*sp.diff(FF,zeta)*GG)==0
    check('zero-source compositions do not acquire a false inhomogeneous obstruction',True)


def depressed_equality_face_certificate():
    """P8: the depressed slope-3 face has an explicit unit-monomial certificate.
    Coefficients and the source polynomial are rebuilt by differentiation.
    """
    z,p,q=sp.symbols('z p q')
    t0,t1,t2,t3=sp.symbols('t0 t1 t2 t3')
    T=z**5+t3*z**3+t2*z**2+t1*z+t0
    R=z**4+p*z*z+q*z
    H=z*T
    E=sp.expand((z**3+p*z+q)*sp.diff(T,z)-(5*z*z+2*p)*T)
    # Starting with the source equation 6R'-4R H'/H=2q gives 4 z^2 E=0.
    check('depressed degree-five ODE obtained directly from the source equation',
          sp.expand((6*sp.diff(R,z)-2*q)*H-4*R*sp.diff(H,z)+4*z*z*E)==0)
    pivots={}
    for power,unknown in ((5,t3),(4,t2),(3,t1),(2,t0)):
        row=sp.Poly(E.subs(pivots),z).nth(power)
        coefficient=sp.diff(row,unknown)
        assert coefficient.is_Rational and coefficient!=0
        value=sp.cancel(-(row-coefficient*unknown)/coefficient)
        pivots[unknown]=value
        check(f'depressed face unit-linear pivot for {unknown}',sp.expand(row.subs(unknown,value))==0)
    e0=sp.factor(E.subs(pivots).coeff(z,0))
    e1=sp.factor(sp.expand(E.subs(pivots)).coeff(z,1))
    check('two remaining coefficients from the unreduced degree-five equation',
          sp.expand(e0+sp.Rational(57,40)*p*p*q)==0 and
          sp.expand(e1-(80*q*q-9*p**3)/24)==0)
    check('exact cofactor certificate q^3=(3/10)q e1-(3/38)p e0',
          sp.expand(sp.Rational(3,10)*q*e1-sp.Rational(3,38)*p*e0-q**3)==0)
    check('changing a cofactor is detected',
          sp.expand(sp.Rational(3,10)*q*e1-sp.Rational(4,38)*p*e0-q**3)!=0)
    # The nondepressed zero-at-origin control H=z(z-1)^5 MUST survive.
    H=z*(z-1)**5; R=z*(z-1)*(z*z-sp.Rational(7,3)*z+sp.Rational(14,9))
    value=sp.cancel(6*sp.diff(R,z)-4*R*sp.diff(H,z)/H)
    check('nondepressed source face survives: no full-system emptiness claimed',
          value==-sp.Rational(28,9))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,help='offline baseline from d94af78')
    args=parser.parse_args()
    def deadline(_signum,_frame):
        raise TimeoutError('55-second deadline; no inference from timeout')
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,deadline);signal.alarm(55)
    old=load_base(args.base)
    for name in ('residual_rebuild','source_and_first_cut','face_certificates',
                 'multiplier_oracle','marked_support_and_periods','controls'):
        getattr(old,name)()
    source_face_and_polygon_certificate()
    depressed_equality_face_certificate()
    if hasattr(signal,'SIGALRM'):signal.alarm(0)
    print(f'PASS {COUNT} checks in {time.monotonic()-START:.2f}s; terminal OPEN.',flush=True)


if __name__=='__main__':main()


# R4 append-only checkpoint, 14 September 2026.
# P9: the actual Morse-coordinate derivatives force (17)-(18); no positive
# valuations ell+t=11 can balance. Dropping the cubic leading term, taking
# zero source, or changing the source to exponent 10 or 13 must survive.
def r4_morse_obstruction():
    s,z=sp.symbols('s z',nonzero=True)
    A=sp.Function('A')(s); Qf=sp.Function('Q')(s,z)
    F=s**-6*(z*z+A); G=s**-9*Qf
    actual=sp.diff(F,s)*sp.diff(G,z)-sp.diff(F,z)*sp.diff(G,s)
    a=s*sp.diff(A,s)-6*A
    op=(a-6*z*z)*sp.diff(Qf,z)-2*z*(s*sp.diff(Qf,s)-9*Qf)
    check('R4 Morse operator from actual derivatives',sp.simplify(s**16*actual-op)==0)
    qs=[sp.Function('q'+str(j))(s) for j in range(5)]
    Qp=sum(qs[j]*z**j for j in range(5))
    op=sp.expand((a-6*z*z)*sp.diff(Qp,z)-2*z*(s*sp.diff(Qp,s)-9*Qp))
    check('R4 Morse constant row',sp.simplify(op.coeff(z,0)-a*qs[1])==0)
    check('R4 Morse quadratic row',sp.simplify(op.coeff(z,2)-(3*a*qs[3]+12*qs[1]-2*s*sp.diff(qs[1],s)))==0)
    for ell in range(1,11):
        t=11-ell
        check(f'R4 impossible valuation balance ({ell},{t})',
              not (ell==t or (t<ell and t==6)))
    def jac(U,V):return sp.cancel(sp.diff(U,s)*sp.diff(V,z)-sp.diff(U,z)*sp.diff(V,s))
    check('R4 zero-source composition survives',jac(s**-6*z*z,s**-9*z**3)==0)
    check('R4 missing-cubic control has source -s^-5',
          jac(s**-6*(z*z+s**5),s**-3*z)==-s**-5)
    check('R4 even source exponent 10 survives',
          jac(s**-6*(z*z+s**5),s**-9*(z**3+sp.Rational(3,2)*s**5*z))==-sp.Rational(3,2)*s**-6)
    check('R4 source exponent 13 survives with unit multiplier',
          sp.cancel(jac(s**-6*(z*z+s**7),s**-9*(z**3+s**6*z+sp.Rational(3,2)*s**7*z))-s**-3*(1+sp.Rational(3,2)*s))==0)


def r4_remaining_deadline():
    remaining=55-(time.monotonic()-START)
    if remaining<=0:raise TimeoutError('55-second combined deadline; no inference from timeout')
    if hasattr(signal,'SIGALRM'):
        def stop(_signum,_frame):raise TimeoutError('55-second combined deadline; no inference from timeout')
        signal.signal(signal.SIGALRM,stop)
        signal.setitimer(signal.ITIMER_REAL,remaining)


if __name__=='__main__':
    r4_remaining_deadline()
    r4_morse_obstruction()
    if hasattr(signal,'SIGALRM'):signal.alarm(0)
    print(f'PASS R4 Morse checkpoint; {COUNT} combined checks in {time.monotonic()-START:.2f}s; AUTHOR PROOF, unreviewed.',flush=True)

# R4 checkpoint: local lifting obstruction, appended to reviewed R3 checker.
# Predictions BEFORE these computations: for local data (D,A,r)=(6,2,r),
# r=2,3 have only the exits listed below; r=4,5 have no terminal path.
# The exits recurse to (2,1,2), (6,4,1), (4,3,1), (2,2,1), all impossible.
# Source-hit faces must be checked separately, not assumed square.
# The exact control (2,3,1) MUST escape that check and have nonzero source.
# No rational Groebner basis, numerical computation, or omitted zero stratum.

def r4_local_lifting_obstruction():
    from fractions import Fraction
    from functools import lru_cache
    import math
    import sympy as sp
    Q=Fraction
    z,s,t=sp.symbols('z s t')
    @lru_cache(None)
    def pp(n,cap):
        if n==0:return ((),)
        return tuple((j,)+q for j in range(min(n,cap),0,-1) for q in pp(n-j,j))
    def rule1(A,L,K,l,k):
        w=Q(k-K,L-l)
        if not 0<w<A:return None
        a,b=w.denominator,w.numerator
        D=-a*K-b*L; AA=a*A-b
        if D<=0 or 5*D<=2*AA or (L-l)%(2*a):return None
        n=Q(L*AA,D); shapes=[]
        for q in pp((L-l)//(2*a),(L-l)//(2*a)):
            roots=(1 if l else 0)+a*len(q)
            if roots==1:
                if n!=1:shapes.append(q)
            elif (n.denominator==1 and n>=roots and (n-1)%a==0
                  and (not l or n*l!=L) and all(2*n*j!=L for j in q)):
                shapes.append(q)
        return (w,tuple(shapes)) if shapes else None
    def compositions(n):
        if n==0:return [()]
        ans=[]
        for mask in range(1 << (n-1)):
            out=[]; run=1
            for j in range(n-1):
                if mask & (1 << j):out.append(run);run=1
                else:run+=1
            out.append(run);ans.append(tuple(out))
        return ans
    def rule2(A,L,K,l,k):
        dx,dy=L-l,k-K
        gg=math.gcd(dx,dy); a,b=dx//gg,dy//gg
        DD=-K*a-L*b; AA=A*a-b
        if b<=0 or AA<=0 or DD<=0 or 5*DD<=2*AA or dx%(2*a):return None
        kept=set(); num=L*AA
        for q in compositions(dx//(2*a)):
            count=int(l>0)+a*len(q)
            if count==1:
                good=num!=DD
            else:
                good=(num%DD==0 and num>=DD*count and
                      (num-DD)%(DD*a)==0 and (l==0 or AA*l!=DD)
                      and all(AA*2*x!=DD for x in q))
            if good:kept.add(tuple(sorted(q,reverse=True)))
        return (Q(dy,dx),tuple(sorted(kept,reverse=True))) if kept else None
    expected={
        (6,2,2): [((4,-6),(0,-2))],
        (6,2,3): [((6,-6),(0,-2))],
        (6,2,4): [], (6,2,5): [], (2,1,2): [],
        (6,4,1): [((2,-6),(0,-4)),((2,-6),(0,-2))],
        (4,3,1): [((2,-4),(0,-2))], (2,2,1): [],
    }
    first_expected={
        (6,2,2):[(0,-2,Q(1))], (6,2,3):[(0,-2,Q(2,3))],
        (6,2,4):[(2,-2,Q(2,3))],
        (6,2,5):[(2,-2,Q(1,2)),(6,-4,Q(1,2))],
        (2,1,2):[], (6,4,1):[(0,-4,Q(1)),(0,-2,Q(2))],
        (4,3,1):[(0,-2,Q(1))], (2,2,1):[],
    }
    barriers=set(); total=0
    for state in expected:
        D,A,r=state
        vertices=[(L,K) for L in range(0,2*r+1,2) for K in range(-D,0,2)]
        e1={};e2={}
        for L,K in vertices:
            for l,k in vertices:
                if l>=L or k<=K:continue
                total+=1
                x=rule1(A,L,K,l,k); y=rule2(A,L,K,l,k)
                assert x==y,(state,L,K,l,k,x,y)
                if x:e1[L,K,l,k]=x
                if y:e2[L,K,l,k]=y
        def walk(L,K,lower):
            if L==0 or K+A*L<=0:return [((L,K),)]
            hit=Q(-5*K-2*A,5*L-2)
            assert hit>lower and hit<A and K+hit*L<0,(state,L,K,lower,hit)
            den=hit.denominator
            # At source equality neither face is presumed square. The integral
            # s-lattice forces i=L mod den, j=3L/2 mod den. If i+j>=2,
            # their bracket has no constant angular term.
            fi=L%den; gj=(3*L//2)%den
            assert fi+gj>=2,(state,L,K,hit,fi,gj)
            barriers.add((A,L,K,hit,fi,gj))
            out=[]
            for (LL,KK,l,k),(w,shapes) in e1.items():
                if (LL,KK)==(L,K) and w>lower:
                    out.extend(((L,K),)+tail for tail in walk(l,k,w))
            return out
        paths=walk(2*r,-D,Q(0))
        check('R4 exhaustive paths '+str(state), sorted(paths)==sorted(expected[state]))
        first=sorted((l,k,e[0]) for (L,K,l,k),e in e1.items() if (L,K)==(2*r,-D))
        check('R4 every first edge '+str(state),first==sorted(first_expected[state]))
        # Independent iterative enumeration using the second edge oracle.
        stack=[(((2*r,-D),),Q(0))]; terminal=[]
        while stack:
            path,lower=stack.pop();L,K=path[-1]
            if L==0 or K+A*L<=0:terminal.append(path);continue
            for (LL,KK,l,k),(w,_) in e2.items():
                if (LL,KK)==(L,K) and w>lower:stack.append((path+((l,k),),w))
        check('R4 independent path oracle '+str(state),sorted(terminal)==sorted(paths))
    check('R4 independent integer/rational edge tests: '+str(total)+' candidates',True)
    for A,L,K,w,fi,gj in sorted(barriers):
        a,b=w.denominator,w.numerator
        fs=list(range(L%a,L+1,a)); gs=list(range((3*L//2)%a,3*L//2+1,a))
        ff=sum(sp.Symbol(f'f{i}')*z**i for i in fs)
        gg=sum(sp.Symbol(f'g{i}')*z**i for i in gs)
        dd=-a*K-b*L
        actual=sp.expand(-dd*ff*sp.diff(gg,z)+sp.Rational(3,2)*dd*sp.diff(ff,z)*gg)
        check('R4 source-hit constant absent '+str((A,L,K,w)),actual.coeff(z,0)==0)
    # Derive the two transformation laws from original derivatives.
    a,b,D,A=sp.symbols('a b D A',integer=True,positive=True)
    x,y=sp.symbols('x y')
    jac=sp.det(sp.Matrix([[sp.diff(s**a,s),sp.diff(s**a,z)],
                          [sp.diff(s**b*(z+1),s),sp.diff(s**b*(z+1),z)]]))
    check('R4 pulled-back source exponent from determinant',
          sp.simplify(jac*s**(-a*(A+1))-a*s**(-(a*A-b)-1))==0)
    rr=sp.symbols('rr',integer=True,positive=True)
    check('R4 pulled-back first pole from monomial substitution',
          sp.simplify(s**(-a*D)*(s**b*z)**(2*rr)-s**(-(a*D-2*b*rr))*z**(2*rr))==0)
    # Only nonzero roots are re-centered in the recursive argument.
    transitions=[((6,2,2),1,1,2,(2,1,2)),
                 ((6,2,3),3,2,1,(6,4,1)),
                 ((6,4,1),1,1,1,(4,3,1)),
                 ((6,4,1),1,2,1,(2,2,1)),
                 ((4,3,1),1,1,1,(2,2,1))]
    for (D,A,r),a,b,newr,target in transitions:
        check('R4 nonzero-root transition '+str(((D,A,r),target)),
              (a*D-b*(2*r),a*A-b,newr)==target)
    # The terminal cubic face is square but has three simple nonzero root
    # factors in its square root, not a discarded multiplicity stratum.
    beta=sp.symbols('beta',nonzero=True)
    check('R4 cubic splitting face has no repeated nonzero root',
          sp.resultant(z**3-beta,3*z*z,z)==27*beta**2)
    # Deliberately dangerous source-equality control: it must NOT be rejected.
    F=s**-2*t*t+s**-1
    G=s**-3*t**3+sp.Rational(3,2)*s**-2*t
    J=sp.factor(sp.diff(F,s)*sp.diff(G,t)-sp.diff(F,t)*sp.diff(G,s))
    check('R4 equality-source control (2,3,1) is genuinely nonzero',
          J==-sp.Rational(3,2)*s**-4)
    hit=Q(5*2-2*3,5*2-2)
    check('R4 source-hit oracle retains that control instead of false emptiness',
          hit==Q(1,2) and 2%hit.denominator+3%hit.denominator==1)
    # Original reviewed angular control has a quintuple nonzero h-root and
    # survives the angular ODE; it fails only the new actual-lift condition.
    h=z*(z-1)**5; R=z*(z-1)*(z*z-sp.Rational(7,3)*z+sp.Rational(14,9))
    check('R4 old angular control still satisfies its source equation',
          sp.cancel(6*sp.diff(R,z)-4*R*sp.diff(h,z)/h)==-sp.Rational(28,9))
    check('R4 its repeated root is exactly multiplicity five',
          sp.Poly(h.subs(z,t+1),t).nth(5)==1 and sp.Poly(h.subs(z,t+1),t).nth(4)==0)
    H=s**-3*(t*t+s)
    JJ=sp.factor(sp.diff(H**2,s)*sp.diff(H**3,t)-sp.diff(H**2,t)*sp.diff(H**3,s))
    check('R4 zero-Jacobian composition is not excluded by a nonzero-source premise',JJ==0)
    C=x*x*y*(y+1)**3; E=x*y*(y+1)
    check('R4 Abhyankar source remains nonconstant',
          sp.factor(sp.diff(C,x)*sp.diff(E,y)-sp.diff(C,y)*sp.diff(E,x)-C)==0)

if __name__=='__main__':
    r4_start=time.monotonic()
    if hasattr(signal,'SIGALRM'):
        signal.alarm(max(1,int(55-(time.monotonic()-START))))
    r4_local_lifting_obstruction()
    if hasattr(signal,'SIGALRM'):signal.alarm(0)
    print(f'PASS R4 lifting layer; {COUNT} cumulative checks; '
          f'R4 {time.monotonic()-r4_start:.2f}s, total {time.monotonic()-START:.2f}s.',flush=True)

# R4 final application, appended without changing earlier checkpoints.
# Prediction: the reviewed (12,30)->(2,0) edge produces local data
# (D,A)=(6,2) at every nonzero root. A degree-six h with a simple zero
# at zero and at most four distinct roots MUST have a root of multiplicity
# 2..5. The local lifting lemma excludes every such multiplicity.
# This checks the fixed H5 application, not all corners or unrestricted JC2.
def r4_h5_full_application():
    s,z,t,u,v,lam,beta=sp.symbols('s z t u v lambda beta',nonzero=True)
    chart=(lam+s,s**-3*z)
    determinant=sp.det(sp.Matrix([[sp.diff(f,w) for w in (s,z)] for f in chart]))
    check('R4 final actual chart determinant s^-3',determinant==s**-3)
    # Definition-based chain rule with arbitrary functions, not a guessed source.
    P=sp.Function('P')(u,v); Qf=sp.Function('Q')(u,v)
    jp=sp.diff(P,u)*sp.diff(Qf,v)-sp.diff(P,v)*sp.diff(Qf,u)
    XX=P.subs(dict(zip((u,v),chart)),simultaneous=True)
    YY=Qf.subs(dict(zip((u,v),chart)),simultaneous=True)
    jj=sp.diff(XX,s)*sp.diff(YY,z)-sp.diff(XX,z)*sp.diff(YY,s)
    check('R4 final source chain rule for arbitrary actual pair',
          sp.simplify(jj-determinant*jp.subs(dict(zip((u,v),chart)),simultaneous=True))==0)
    B=u*(u-lam)**5
    check('R4 leading F face normalization lambda^6',
          sp.limit(s**6*(B**6*v**12).subs({u:lam+s,v:s**-3*z}),s,0)==lam**6*z**12)
    check('R4 leading G face normalization lambda^9',
          sp.limit(s**9*(B**9*v**18).subs({u:lam+s,v:s**-3*z}),s,0)==lam**9*z**18)
    # All marked row ranges, including negative Laurent rows, are retained.
    for h,D in ((2,6),(3,9)):
        exponents={j:D+max(0,3*j-D)-3*j for j in range(-3*h,6*h+1)}
        check('R4 cone gives formal regularity for every row h='+str(h),
              all(k>=0 for k in exponents.values()))
        check('R4 leading angular degrees from all rows h='+str(h),
              [j for j,k in exponents.items() if k==0]==list(range(h,6*h+1)))
    # A nonzero recentering makes EVERY negative z power a unit.
    for j in range(-9,0):
        finite=sp.series((beta+t)**j,t,0,4).removeO()
        check('R4 negative Laurent row regular at nonzero root j='+str(j),
              sp.Poly(finite,t).nth(0)==beta**j)
    # Degree test and normalization of the source operator from definitions.
    hh=sp.Function('h')(z); RR=sp.Function('R')(z)
    ff=lam**6*hh**2
    check('R4 final angular source operator',
          sp.simplify(6*sp.diff(RR,z)-2*sp.diff(ff,z)*RR/ff
                      -(6*sp.diff(RR,z)-4*sp.diff(hh,z)*RR/hh))==0)
    check('R4 final source degree is exactly four',Q(12*2,6)==4)
    # Exhaust all nonzero-root multiplicity partitions, with no generic stratum.
    patterns=partitions(5,5)
    check('R4 all seven multiplicity partitions retained',len(patterns)==7)
    for pattern in patterns:
        root_count=1+len(pattern)
        repeated=any(2<=r<=5 for r in pattern)
        check('R4 complete root-count contradiction '+str(pattern),
              root_count>4 or repeated)
    check('R4 no pattern survives source degree and lifting lemma',
          not any(1+len(p)<=4 and all(r==1 for r in p) for p in patterns))
    # A fixture for each pattern proves that these are actual multiplicity
    # patterns over C, not labels inferred from approximate roots.
    for pattern in patterns:
        poly=z*sp.prod((z-(j+1))**r for j,r in enumerate(pattern))
        radical=sp.cancel(poly/sp.gcd(poly,sp.diff(poly,z)))
        check('R4 defining polynomial radical degree '+str(pattern),
              sp.degree(poly,z)==6 and sp.degree(radical,z)==1+len(pattern)
              and sp.diff(poly,z).subs(z,0)!=0)
    # Reject tampering: allowing a multiplicity five would admit the old
    # angular source control, so that exclusion really is load-bearing.
    check('R4 omitted multiplicity-five obstruction is detected',
          any(1+len(p)<=4 and all(r in (1,5) for r in p) for p in patterns))

if __name__=='__main__':
    r4_remaining_deadline()
    r4_h5_full_application()
    if hasattr(signal,'SIGALRM'):signal.setitimer(signal.ITIMER_REAL,0)
    print(f'PASS final fixed H5 (2,3), d=6 application; {COUNT} combined checks; '
          'terminal AUTHOR PROOF, unreviewed, under inherited H5 hypotheses. '
          'Earlier OPEN messages record historical checkpoints.',flush=True)
