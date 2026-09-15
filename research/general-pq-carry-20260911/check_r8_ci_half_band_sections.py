#!/usr/bin/env python3
"""R8 CI half-band sections: predictions fixed before checks.
P1: for d/2<r<=d-2, R_2d and a specified second actual PREFIX row
    generate an origin-supported complete intersection on the (q_r,c) plane.
P2: lengths of these two-row subideals are 6,8,7 in the high, middle,
    and 3r=2d boundary cases. The b-resonance 3r=2d-1 is retained.
P3: the ordinary quartic kernel is nonzero at both roots, using exact
    Bernstein positivity for |theta|>=2 and four exact small cases.
Finite checks are regression, not proofs of the all-d claims.
No Groebner computation. Original-square oracle, hard cap 58 seconds.
"""
import signal,time,itertools
from functools import lru_cache
import sympy as s
from sympy.polys.rings import ring
COUNT=0

def check(ok,label):
    global COUNT
    if not ok: raise AssertionError('FAIL: '+label)
    COUNT+=1; print('PASS:',label)

def cap(*_): raise TimeoutError('58-second cap')
def mul(a,b):
    out=[a[0]*0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: out[i+j]+=x*y
    return out

def add(*aa):
    return [sum((a[i] for a in aa if i<len(a)),aa[0][0]*0)
            for i in range(max(map(len,aa)))]
def scale(a,b): return [x*b for x in a]
def at(a,i): return a[i] if 0<=i<len(a) else a[0]*0
def shift(a,i):return [a[0]*0]*i+a

def axis(d,r,p,tau):
    R,u,c=ring('u,c',s.GF(p)); z=R.zero; one=R.one
    iv=lambda x:pow(int(x)%p,-1,p)
    lam=(3+2*tau)*iv(12-16*d)%p; k=6-8*d
    Q=[one]+[z]*(d-1)+[c];Q[r]=u
    Q2=mul(Q,Q);Q3=mul(Q2,Q);Q4=mul(Q2,Q2)
    L=[lam*one]+[z]*(2*d)
    for j in range(1,2*d):
        h=(k+2*j)*sum((L[i]*L[j-i] for i in range(j+1)),z)
        h-=3*sum((L[i]*at(Q2,j-i) for i in range(j+1)),z)
        h+=3*c*sum((L[i]*at(Q,j-d-i) for i in range(j+1)),z)
        h+=3*iv(8)*at(Q4,j)-3*iv(4)*c*at(Q3,j-d)
        pivot=((2*k+4*j)*lam-3) if j<2*d-1 else k*lam-3*iv(2)
        L[j]=-iv(pivot)*h
    b=L[2*d-1];a2=L[2*d-2];L[2*d]=-iv(4)*c*c
    q=Q[::-1];A=L[::-1];q2=mul(q,q)
    inner=add(A,scale(q2,-iv(4)),scale(q,c*iv(4)),[z,-b*iv(6)])
    small=add(scale(q,c*iv(4)),[z,-b*iv(6)])
    Ap=[(j+1)*A[j+1] for j in range(len(A)-1)]
    # Original defining SQUARE, independently multiplied and differentiated.
    E=add(scale(mul(inner,inner),6),scale(shift(mul(A,Ap),1),-4),
          scale(mul(small,small),-6),shift(scale(q2,b),1),
          shift(scale(q,c*a2),2),[z,z,z,2*b*a2])
    assert all(not at(E,j) for j in range(4))
    assert all(not at(E,j) for j in range(2*d+1,4*d+1))
    rows={e:at(E,4*d-e) for e in range(2*d,4*d-3)}
    assert all(r*i+d*j==e for e,f in rows.items() for i,j in f)
    return R,u,c,rows,b

def F(z,r):
    return (r**4+172*r**3*z**2-138*r**3*z+26*r**3-384*r**2*z**4
            -48*r**2*z**3+468*r**2*z**2-240*r**2*z+33*r**2
            -5760*r*z**6+13824*r*z**5-12816*r*z**4+5688*r*z**3
            -1188*r*z**2+90*r*z+13824*z**8-34560*z**7+34560*z**6
            -17280*z**5+4320*z**4-432*z**3)

def gamma4(z,r):
    return -3*r**3*F(z,r)/(8*(4*z*z-2*z-r)*(6*z*z-3*z-r)**2*(12*z*z-6*z-r)**4)

def res4(z):
    P=7290*z**7-17388*z**6+17523*z**5-10206*z**4+3933*z**3-1008*z**2+147*z-8
    return -3*(6*z*z-1)**3*P/(2*z*(12*z*z-9*z+1)**2*(30*z*z-18*z+1)**4)

def cube(z,r):
    return 3*r**3*(r+12*z*z-12*z+3)/(2*(6*z*z-3*z-r)*(12*z*z-6*z-r)**3)

def boundary(z):
    return 9*z*z*(110*z**3-178*z*z+95*z-18)/(4*(3*z-2)*(4*z-3)*(5*z-3)**2*(7*z-6))

def symbolic():
    z,r,x=s.symbols('z r x'); k=6-24*z*z;lam=1/(4*(1-2*z)); L=[lam]
    for j in (1,2,3):
        h=(k+2*j*r)*sum(L[i]*L[j-i] for i in range(1,j))
        h-=3*sum(L[j-i]*s.binomial(2,i) for i in range(1,min(j,2)+1))
        h+=s.Rational(3,8)*s.binomial(4,j)
        L.append(s.factor(-h/((2*k+4*j*r)*lam-3)))
    h4=(k+8*r)*(2*L[1]*L[3]+L[2]**2)-3*(2*L[3]+L[2])+s.Rational(3,8)
    check(s.cancel(h4-gamma4(z,r))==0,'quartic response derived from coefficient recursion')
    rr=(6*z*z-1)/3
    h3=(k+6*r)*2*L[1]*L[2]-3*(2*L[2]+L[1])+s.Rational(3,2)
    br=s.factor(-h3.subs(r,rr)/(k*lam-s.Rational(3,2)))
    l1=L[1].subs(r,rr);l2=L[2].subs(r,rr)
    modified=(k+8*rr)*(2*l1*br+l2*l2)-3*(2*br+l2)+s.Rational(3,8)+br*(-2*l1+3)
    check(s.cancel(modified-res4(z))==0,'b-resonance: modified pivot AND source retained')
    poly=s.Poly(s.expand(F(z,(3+x)*z*z/2)),x)
    bc=[s.expand(sum(poly.nth(j)*s.binomial(i,j)/s.binomial(4,j) for j in range(i+1))) for i in range(5)]
    reconstruction=sum(s.binomial(4,i)*bc[i]*x**i*(1-x)**(4-i) for i in range(5))
    check(s.expand(reconstruction-poly.as_expr())==0,'exact Bernstein expansion of F on d/2<=r<=2d/3')
    v=s.symbols('v')
    for i,B in enumerate(bc):
        for sign in (1,-1):
            cc=s.Poly(s.expand(B.subs(z,sign*(2+v))),v).all_coeffs()
            check(all(t>0 for t in cc),f'Bernstein coefficient {i}: sign={sign}, positive shift coefficients')
    # The four ordinary small cases not covered by |theta|>=2.
    for d0,r0 in ((7,4),(9,5),(10,6),(11,6)):
        f=F(z,r0);norm=s.Poly(s.expand(f*f.subs(z,-z)),z)
        value=s.factor(sum(co*s.Rational(d0,3)**(ex[0]//2) for ex,co in norm.terms()))
        check(value!=0,f'exact ordinary quartic norm d={d0},r={r0}: {value}')
    P=7290*z**7-17388*z**6+17523*z**5-10206*z**4+3933*z**3-1008*z**2+147*z-8
    even=s.expand((P+P.subs(z,-z))/2)
    check(even==-17388*z**6-10206*z**4-1008*z*z-8,'resonant even part is strictly negative')
    # Derive the boundary coefficient using polynomial operations in z0.
    T,u,c=s.symbols('T u c');Q=1+u*T*T+c*T**3;LL=lam
    for j in (2,3,4,5):
        raw=s.expand((k+2*j*z*z)*LL**2-3*LL*Q**2+3*c*T**3*LL*Q+s.Rational(3,8)*Q**4-s.Rational(3,4)*c*T**3*Q**3).coeff(T,j)
        LL+=s.factor(-raw/((2*k+4*j*z*z)*lam-3))*T**j
    LL-=c*c*T**6/4
    raw=s.expand((k+14*z*z)*LL**2-3*LL*Q**2+3*c*T**3*LL*Q+s.Rational(3,8)*Q**4-s.Rational(3,4)*c*T**3*Q**3).coeff(T,7)
    check(s.cancel(raw-u*u*c*boundary(z))==0,'boundary response at (d,r)=(3h,2h) from definitions')
    raw6=s.expand((k+12*z*z)*LL**2-3*LL*Q**2+3*c*T**3*LL*Q+s.Rational(3,8)*Q**4-s.Rational(3,4)*c*T**3*Q**3).coeff(T,6)
    check(s.cancel(raw6.subs(c,0)-u**3*cube(z,2*z*z))==0,
          'boundary first-row cubic coefficient, including e=2d')
    PP=110*z**3-178*z*z+95*z-18
    check(all(t>0 for t in s.Poly(PP.subs(z,1+v).expand(),v).all_coeffs()),'boundary unit at positive root')
    check(all(t<0 for t in s.Poly(PP.subs(z,-1-v).expand(),v).all_coeffs()),'boundary unit at negative root')

def finite():
    z=s.symbols('z')
    for d in range(4,31):
        p=30071;roots=s.sqrt_mod(3*d,p,all_roots=True)
        while len(roots)!=2:
            p=int(s.nextprime(p));roots=s.sqrt_mod(3*d,p,all_roots=True)
        tests=0
        for r in range(d//2+1,d-1):
            for tau in roots:
                R,u,c,rows,b=axis(d,r,p,int(tau));eta=rows[2*d].get((0,2),0)
                assert eta
                def value(f):
                    a,b=s.fraction(s.cancel(f));aa=int(a.subs(z,int(tau)*pow(3,-1,p)%p))%p
                    bb=int(b.subs(z,int(tau)*pow(3,-1,p)%p))%p
                    return aa*pow(bb,-1,p)%p
                if 3*r==2*d:
                    h=d//3;g=rows[2*d].get((3,0),0);dd=rows[7*h].get((2,1),0)
                    assert g and dd and rows[2*d]==eta*c*c+g*u**3
                    assert rows[7*h]==dd*u*u*c and int(dd)%p==value(boundary(z))
                    assert c*rows[7*h]-dd/eta*u*u*rows[2*d]==-dd*g/eta*u**5
                else:
                    assert rows[2*d]==eta*c*c
                    e=3*r if 3*r>2*d else 4*r;N=e//r
                    coef=rows[e].get((N,0),0);assert coef and rows[e]==coef*u**N
                    f=cube(z,r) if N==3 else (res4(z) if 3*r==2*d-1 else gamma4(z,r))
                    assert int(coef)%p==value(f),(d,r,p,tau)
                tests+=1
        check(True,f'd={d}: {tests} full (q_r,c) sections, both roots, all defining coefficients')

def controls():
    x,y,c=s.symbols('x y c'); q=y**3+c;A=-q*q/4
    check(s.expand(6*(A-q*q/4+c*q/4)**2-4*y*A*s.diff(A,y)-6*(c*q/4)**2)==0,'genuine d=3 non-origin family retained')
    jac=lambda f,g:s.expand(s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x))
    C=x*x*y*(y+1)**3;D=x*y*(y+1)
    check(s.expand(jac(C,D)-C)==0,'Abhyankar control')
    P=x+y**4;Q=y+P**3
    check(jac(P,Q)==1 and jac(P**2,P**3)==0,'automorphism and zero-Jacobian controls')
    # Axis exclusions do not exclude mixed support: uv=0 restriction loses diagonal.
    check((x-y).subs(y,0)==x and (x-y).subs(x,0)==-y and (x-y).subs(y,x)==0,'diagonal-line hostile control: axes do NOT determine global support')

def main():
    signal.signal(signal.SIGALRM,cap);signal.alarm(58);t=time.monotonic()
    symbolic();finite();controls();signal.alarm(0)
    print(f'{COUNT} PASS, 0 FAIL in {time.monotonic()-t:.3f} seconds')
if __name__=='__main__':main()
