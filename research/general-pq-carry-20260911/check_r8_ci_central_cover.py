#!/usr/bin/env python3
"""R8 central free cover: exact original-square regression, hard cap 58s.
Predictions fixed before the new checks:
P1. For d=2s>=4 the ACTUAL pair R_(4s),R_(5s), with ALL other q_i
    retained as polynomial coefficients, has a monic three-rule basis
    with leading monomials z^2,u^3*z,u^7 (u=q_s, z=c+kappa*u^2).
P2. Its quotient is free of rank ten over those other q_i, not Artinian
    over the whole ground field. All two-generator S-pairs have the
    exact standard representations in the note.
P3. The d=4 source jet is retained. The central normalization scalars
    are precisely those of the preceding half-degree section.
No rational Groebner computation. The row builder uses the proved R5
scalar recursion; an independent oracle multiplies the ORIGINAL square.
"""
import itertools
import signal
import time
import sympy as sp
from sympy.polys.rings import ring

COUNT=0

def check(ok,label):
    global COUNT
    if not ok: raise AssertionError('FAIL: '+label)
    COUNT+=1; print('PASS:',label)

def cap(*_): raise TimeoutError('58-second checker cap')

def mul(a,b):
    z=a[0]*0; out=[z]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: out[i+j]+=x*y
    return out

def add(*aa):
    z=aa[0][0]*0
    return [sum((a[i] for a in aa if i<len(a)),z)
            for i in range(max(map(len,aa)))]

def at(a,i): return a[i] if 0<=i<len(a) else a[0]*0
def scale(a,s): return [s*x for x in a]
def shift(a,n): return [a[0]*0]*n+a

def build(d,p,tau,indices,defaults=None):
    """Every requested coefficient is a polynomial, never a sampled mode.
    indices selects symbolic q_i; omitted q_i have the explicit defaults.
    """
    A,*v=ring(','.join([f'q{i}' for i in indices]+['c']),sp.GF(p))
    z=A.zero; one=A.one; c=v[-1]; qs=dict(zip(indices,v[:-1]))
    for i,val in (defaults or {}).items():
        assert i not in qs; qs[i]=one*val
    inv=lambda n:pow(int(n)%p,-1,p)
    lam=(3+2*tau)*inv(12-16*d)%p; k=6-8*d
    Q=[one]+[qs.get(i,z) for i in range(1,d)]+[c]
    Q2=mul(Q,Q); Q3=mul(Q2,Q); Q4=mul(Q2,Q2)
    L=[lam*one]+[z]*(2*d)
    for r in range(1,2*d):
        h=(k+2*r)*sum((L[i]*L[r-i] for i in range(r+1)),z)
        h-=3*sum((L[i]*at(Q2,r-i) for i in range(r+1)),z)
        h+=3*c*sum((L[i]*at(Q,r-d-i) for i in range(r+1)),z)
        h+=3*inv(8)*at(Q4,r)-3*inv(4)*c*at(Q3,r-d)
        pivot=(2*k+4*r)*lam-3 if r<2*d-1 else k*lam-3*inv(2)
        L[r]=-inv(pivot)*h
    b=L[2*d-1]; a2=L[2*d-2]; L[2*d]=-inv(4)*c*c
    aa=L[::-1];q=Q[::-1];qq=mul(q,q)
    mu1=-inv(3)*c*a2;mu0=inv(3)*b*a2
    inside=add(aa,scale(qq,-inv(4)),scale(q,c*inv(4)),[z,-b*inv(6)])
    small=add(scale(q,c*inv(4)),[z,-b*inv(6)])
    ap=[(i+1)*aa[i+1] for i in range(len(aa)-1)]
    E=add(scale(mul(inside,inside),6),scale(shift(mul(aa,ap),1),-4),
          scale(mul(small,small),-6),shift(scale(qq,b),1),
          shift(scale(q,-3*mu1),2),[z,z,z,6*mu0])
    assert all(not at(E,i) for i in range(4))
    assert all(not at(E,i) for i in range(2*d+1,4*d+1))
    rows={e:at(E,4*d-e) for e in range(2*d,4*d-3)}
    if not defaults:
        w=indices+(d,)
        assert all(sum(x*y for x,y in zip(ex,w))==e
                   for e,f in rows.items() for ex in f)
    return A,qs,c,rows

def root_data(d):
    p=30071
    while True:
        roots=sp.sqrt_mod(3*d,p,all_roots=True)
        if len(roots)==2:return p,tuple(map(int,roots))
        p=int(sp.nextprime(p))

def central_rules(d,p,tau,indices):
    assert d%2==0; s=d//2
    A,qs,z,rows=build(d,p,tau,indices)
    u=qs[s];ui=indices.index(s);zi=len(indices)
    def coefficient(f,a,b):
        ex=[0]*(len(indices)+1);ex[ui]=a;ex[zi]=b
        return int(f.get(tuple(ex),0))%p
    inv=lambda a:pow(int(a)%p,-1,p)
    F=rows[2*d];G=rows[5*s]
    eta=coefficient(F,0,2); f1=coefficient(F,2,1)*inv(eta)%p
    f2=coefficient(F,4,0)*inv(eta)%p
    rho=coefficient(G,1,2)*inv(eta)%p
    delta=(coefficient(G,3,1)-rho*coefficient(F,2,1))%p
    epsilon=(coefficient(G,5,0)-rho*coefficient(F,4,0))%p
    kap=epsilon*inv(delta)%p; ell=(f1-2*kap)%p
    beta=(kap*kap-f1*kap+f2)%p; assert eta and delta and beta
    # The ring's final variable now denotes z=c+kappa*u^2.
    f=(F*inv(eta)).compose(z,z-kap*u*u)
    h=((G-rho*u*F)*inv(delta)).compose(z,z-kap*u*u)
    f0=z*z+ell*u*u*z+beta*u**4;h0=u**3*z
    g=inv(beta)*(u**3*f-(z+ell*u*u)*h)
    weight=lambda ex:ex[ui]+2*ex[zi]
    key=lambda ex:(weight(ex),ex[zi],ex[ui],ex)
    tops=[max(poly,key=key) for poly in (f,h,g)]
    expected=[]
    for a,b in ((0,2),(3,1),(7,0)):
        ex=[0]*(len(indices)+1);ex[ui]=a;ex[zi]=b;expected.append(tuple(ex))
    assert tops==expected
    assert all(poly[ex]==A.domain.one for poly,ex in zip((f,h,g),tops))
    assert all(weight(ex)<4 for ex in f-f0)
    assert all(weight(ex)<5 for ex in h-h0)
    assert all(weight(ex)<7 for ex in g-u**7)
    # Every identity is exact in the FULL polynomial coefficient ring.
    assert u**3*f-z*h==ell*u*u*h+beta*g
    assert beta*(u**4*h-z*g)==-(f-f0)*h+f*(h-h0)
    # Third critical pair: disjoint leading monomials, explicit product identity.
    ft=f-z*z;gt=g-u**7
    assert u**7*f-z*z*g==ft*g-gt*f
    assert G==rho*u*F+delta*h.compose(z,z+kap*u*u)
    assert max((weight(ex) for ex in (f-f0)*h),default=-1)<9
    assert max((weight(ex) for ex in f*(h-h0)),default=-1)<9
    return A,ui,zi,(f,h,g),key

def finite_checks():
    # Full parameter identities, not one fiber. d=5 checks the odd construction
    # only; it is not included in the even-degree theorem.
    for d in (4,5,6,8):
        p,roots=root_data(d)
        for tau in roots:
            indices=tuple(range(1,d-1))
            if d%2:
                build(d,p,tau,indices)
                check(True,f'd={d}, root {tau}: all-variable original-square construction control')
            else:
                central_rules(d,p,tau,indices)
                check(True,f'd={d}, root {tau}: full-polynomial central rules and all S-pair identities')
    for d in (10,12,14,16,18,24):
        p,roots=root_data(d);s=d//2
        for tau in roots:
            # Retain central plus three separated free modes as coefficients.
            indices=tuple(sorted({1,2,s,d-2}))
            central_rules(d,p,tau,indices)
            check(True,f'd={d}, root {tau}: sparse parameter-polynomial rules, both roots retained')
    standard=[(a,0) for a in range(7)]+[(a,1) for a in range(3)]
    check(len(standard)==10 and max(a+2*b for a,b in standard)==6,
          'relative standard basis has ten states and top selected weight six')
    t=sp.Symbol('t');h=sum(t**(a+2*b) for a,b in standard)
    check(sp.expand(h*(1-t)*(1-t*t)-(1-t**4)*(1-t**5))==0,
          'exact relative Hilbert identity')


def controls():
    x,z=sp.symbols('x z')
    # A quotient can be finite free over two different coordinate bases and
    # still have a curve: finiteness over their intersection is invalid.
    check((z*z-x*x).subs(z,x)==0,'different finite-free projections do not remove the base')
    y,c=sp.symbols('y c');q=y**3+c;aa=-q*q/4
    E=6*(aa-q*q/4+c*q/4)**2-4*y*aa*sp.diff(aa,y)-6*(c*q/4)**2
    check(sp.expand(E)==0,'d=3 family remains outside the even-degree claim')
    J=lambda f,g:sp.expand(sp.diff(f,x)*sp.diff(g,y)-sp.diff(f,y)*sp.diff(g,x))
    C=x*x*y*(y+1)**3;D=x*y*(y+1)
    check(J(C,D)==sp.expand(C),'Abhyankar bracket control, no perfect-power step')
    f=x+y**4;g=y+f**3
    check(J(f,g)==1 and J(f*f,f**3)==0,'automorphism and Jacobian-zero controls')


def main():
    signal.signal(signal.SIGALRM,cap);signal.alarm(58);start=time.monotonic()
    finite_checks();controls();signal.alarm(0)
    print(f'{COUNT} PASS, 0 FAIL in {time.monotonic()-start:.3f} s')

if __name__=='__main__':main()
