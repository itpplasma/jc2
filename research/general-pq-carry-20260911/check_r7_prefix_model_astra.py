#!/usr/bin/env python3
"""R7 prefix continuation; predictions before computation.
P1 d=5: R10,R11,R12,R13 span weights36..40 at both embeddings of sqrt(15).
   Fixed minors below are nonzero; the CI Hilbert series has length572/top35.
P2 The original-square constructor agrees with an independent Poly-in-y
   oracle at d=4..6, including c=0, c!=0, and the zero point.
P3 The power-tail comparison model is a CI for all d (paper proof);
   d=3..6 replay the entire Wronskian identity and an independent binomial oracle.
P4 CI Hilbert polynomial/nonnegative coefficients and finite Froberg cutoff.
P5 ATTEMPTED identification of actual J4 with the power-tail model:
   REFUTED by the exact affine invariant below; both roots are checked.
No rational Groebner bases. SymPy builds the exact original equations;
NumPy performs INTEGER modular elimination (p=30071, products <2**31).
Imports the definition-checked previous checkpoint from this same branch.
"""
import signal
from time import perf_counter
import numpy as np
import sympy as S
from check_r7_finite_colength_astra import build, columns, original_poly_oracle

P = 30071
RANGES5 = {
 36: ((0,280),(328,397),(469,512)),
 37: ((0,306),(361,433),(517,560)),
 38: ((0,333),(396,472),(568,611)),
 39: ((0,361),(433,513),(622,665)),
 40: ((0,392),(473,556),(680,723)),
}
DETS5 = {3131:(11186,7508,805,23699,15934),
         26940:(15311,23039,6223,682,14600)}
COUNT=0

def require(name, condition):
    global COUNT
    if not condition: raise AssertionError('FAIL: '+name)
    COUNT += 1
    print('PASS: '+name, flush=True)

def determinant_mod(a, p=P):
    a=np.asarray(a,dtype=np.int64).copy()
    n,m=a.shape
    if n!=m: raise ValueError('Square minor required')
    det=1
    for k in range(n):
        nz=np.flatnonzero(a[k:,k])
        if not len(nz):return 0
        i=k+int(nz[0])
        if i!=k:
            a[[i,k]]=a[[k,i]]
            det=-det
        z=int(a[k,k]); det=det*z%p
        a[k,k:]=a[k,k:]*pow(z,-1,p)%p
        a[k+1:,k:]=(a[k+1:,k:]-a[k+1:,k:k+1]*a[k:k+1,k:])%p
    return det%p

def check_prefix5(data):
    R,vs,rows,*_=data
    for root,expected in DETS5.items():
        require(f'd5 embedding {root}',(root*root-15)%P==0)
        for i,t in enumerate(range(36,41)):
            mon,cc=columns((1,2,3,5),{e:rows[e] for e in range(10,14)},t,root,P)
            ids=[j for lo,hi in RANGES5[t] for j in range(lo,hi+1)]
            mat=np.asarray(cc,dtype=np.int64)[ids].T
            require(f'd5 weight {t}: prescribed size',len(ids)==len(mon))
            require(f'd5 root {root}, weight {t}: determinant',
                    determinant_mod(mat)==expected[i] and expected[i]!=0)
    t=S.Symbol('t')
    h=S.Poly(S.cancel(S.prod(1-t**e for e in range(10,14))/
                       S.prod(1-t**e for e in (1,2,3,5))),t)
    require('CI5 Hilbert length572 and top35',h.eval(1)==572 and h.degree()==35)

def tail_coefficients(d, cap):
    """Q B' = nu Q' B, exact polynomial-ring recurrence."""
    from sympy.polys.rings import ring
    rr=ring(','.join([f'q{i}' for i in range(1,d-1)]+['c']),S.QQ)
    R,vs=rr[0],rr[1:]
    q=[R.zero]*(d+1);q[0]=R.one;q[d]=vs[-1]
    for i,v in enumerate(vs[:-1],1):q[i]=v
    nu=S.Rational(2*d-1,d)
    out=[R.one]
    for r in range(1,cap+1):
        z=sum((((nu+1)*i-r)*q[i]*out[r-i]
               for i in range(1,min(r,d)+1)),R.zero)
        out.append(z/r)
    return R,vs,q,out

def check_power_model(d):
    R,vs,q,bb=tail_coefficients(d,3*d-2)
    nu=S.Rational(2*d-1,d);t=S.Symbol('t');y=S.Symbol('y')
    vals=tuple((-1)**i*(i+1) for i in range(d-2))+(2,)
    sub=dict(zip(R.symbols,vals))
    v=S.Poly(sum(q[i].as_expr().subs(sub)*t**i for i in range(1,d+1)),t)
    # Independent ordinary polynomial binomial multiplication, truncated.
    pol=S.Poly(0,t);power=S.Poly(1,t);cap=3*d-2
    for k in range(cap+1):
        pol+=power*S.binomial(nu,k)
        power=power*v
        power=S.Poly.from_dict({m:a for m,a in power.terms() if m[0]<=cap},t)
    require(f'power-model d={d}: independent binomial coefficients',
        all(S.expand(bb[i].as_expr().subs(sub)-pol.nth(i))==0 for i in range(cap+1)))
    require(f'power-model d={d}: every tail weight',
        all(all(sum(a*w for a,w in zip(mon,tuple(range(1,d-1))+(d,)))==i
                for mon in bb[i]) for i in range(2*d,3*d-1)))
    # Entire free-parameter Wronskian identity: its nonnegative powers
    # involve only the d-1 stated tail coefficients, not later tails.
    qy=sum(q[i].as_expr()*y**(d-i) for i in range(d+1))
    gy=sum(bb[i].as_expr()*y**(2*d-1-i) for i in range(2*d))
    lhs=S.Poly(S.expand(qy*S.diff(gy,y)-nu*S.diff(qy,y)*gy),y)
    rhs={}
    for i in range(d+1):
        for e in range(2*d,3*d-1):
            n=3*d-2-i-e
            if n>=0:
                rhs[n]=rhs.get(n,R.zero)+((e-(2*d-1))+nu*(d-i))*q[i]*bb[e]
    require(f'power-model d={d}: complete Wronskian/tail identity',
        all(S.expand(lhs.nth(i)-rhs.get(i,R.zero).as_expr())==0
            for i in range(max(lhs.degree(),d-2)+1)))
    # Unmarked translated powers survive, so the marking really matters.
    a=S.Symbol('a');qq=(y-a)**d;gg=(y-a)**(2*d-1)
    require(f'power-model d={d}: translation hostile control',
        S.expand(qq*S.diff(gg,y)-nu*S.diff(qq,y)*gg)==0
        and S.diff(qq,y).subs(y,0)==d*(-a)**(d-1))

def check_series(d):
    t=S.Symbol('t');weights=tuple(range(1,d-1))+(d,)
    h=S.Poly(S.cancel(S.prod(1-t**e for e in range(2*d,3*d-1))/
                       S.prod(1-t**e for e in weights)),t)
    top=2*d*d-3*d
    length=S.prod(range(2*d,3*d-1))/(d*S.factorial(d-2))
    require(f'CI model d={d}: nonnegative integral polynomial and size',
        h.degree()==top and h.eval(1)==length
        and all(a.is_Integer and a>=0 for a in h.all_coeffs()))
    f=S.Poly(h.as_expr()*S.prod(1-t**e for e in range(3*d-1,4*d-3)),t)
    cut=next(i for i in range(1,top+2) if f.nth(i)<=0)
    require(f'Froberg d={d}: finite cutoff and coefficientwise bound',
        cut<=top+1 and all(0<f.nth(i)<=h.nth(i) for i in range(cut)))
    if d in (3,4,5,6):
        expected={3:(7,12),4:(14,66),5:(21,338),6:(30,1709)}
        require(f'Froberg d={d}: formal-series calibration',
            (cut-1,sum(f.nth(i) for i in range(cut)))==expected[d])

def binary_invariant(f,g,c):
    f=S.Poly(f,c,extension=S.sqrt(3));g=S.Poly(g,c,extension=S.sqrt(3))
    rem=g.rem(f)
    assert f.degree()==2 and rem.degree()==1
    z0=S.cancel(-rem.nth(0)/rem.nth(1));v=f.eval(z0)
    assert v!=0
    return S.simplify(f.discriminant()/(f.LC()*v))

def check_failed_identification(data):
    R,vs,rows,*_=data;q1,q2,c=R.symbols
    f=rows[8].as_expr().subs({q1:0,q2:1})
    g=rows[10].as_expr().subs({q1:0,q2:1})
    _,_,_,bb=tail_coefficients(4,10)
    f0=bb[8].as_expr().subs({q1:0,q2:1})
    g0=bb[10].as_expr().subs({q1:0,q2:1})
    sf=(-329852336+502275148*S.sqrt(3))*c**2+(-508775160-277901524*S.sqrt(3))*c+41580798+20715939*S.sqrt(3)
    sg=(-13838804824+15105737660*S.sqrt(3))*c**2+(-10995046836-6036709544*S.sqrt(3))*c+919836630+466281537*S.sqrt(3)
    require('binary slice: displayed actual polynomials',
            S.expand(sf+1559301952*f)==0 and S.expand(sg+28847086112*g)==0)
    require('binary slice: displayed model polynomials',
            S.expand(f0-7*(192*c*c-48*c+5)/2048)==0
            and S.expand(g0+7*(192*c*c-80*c+9)/8192)==0)
    model=binary_invariant(f0,g0,c);actual=binary_invariant(f,g,c)
    expected=(S.Integer(166604268334943113639200)+
              S.Integer(93702781968805352332125)*S.sqrt(3))/S.Integer(9466868983723873695506)
    require('binary slice: model invariant is exactly -4',model==-4)
    require('binary slice: actual invariant from ORIGINAL square',S.simplify(actual-expected)==0)
    require('graded identification REFUTED at BOTH roots',
            S.simplify((actual-model)*(actual.xreplace({S.sqrt(3):-S.sqrt(3)})-model))!=0)
    # Independent direct transformation control, allowing each operation
    # forced by a hypothetical graded automorphism and row-basis change.
    ft=5*f0.subs(c,2*c+3);gt=7*g0.subs(c,2*c+3)+11*ft
    require('binary invariant: affine/scalar/row-addition oracle',
            binary_invariant(ft,gt,c)==model)


def main():
    start=perf_counter()
    require('certificate modulus is prime', S.isprime(P))
    for n in (3,5,7):
        a=S.Matrix(n,n,lambda i,j:(i+2)**j+(3 if i==j else 0))
        require(f'independent determinant oracle n={n}',
                determinant_mod(np.array(a.tolist(),dtype=np.int64)%P)==int(a.det())%P)
    for d in range(4,7):
        data=build(d)
        dense=tuple((-1)**i*(i+1) for i in range(d-2))
        pts=(dense+(0,),dense+(2,),(0,)*(d-1),(0,)*(d-2)+(1,))
        require(f'original-square oracle d={d}',all(original_poly_oracle(data,v) for v in pts))
        if d==5:check_prefix5(data)
        if d==4:check_failed_identification(data)
    for d in range(3,7):
        check_power_model(d)
        check_series(d)
    print(f'{COUNT} PASS, 0 FAIL; {perf_counter()-start:.3f} seconds')

if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('58 second cap')))
    signal.alarm(58)
    main()
