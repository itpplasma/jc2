#!/usr/bin/env python3
"""Exact regression for the G0 Keller normal-jet obstruction.

Finite checks only.  The universal statements are proved in
`g0-keller-normal-jet-obstruction.md`.
"""
import sympy as sp

z,t,x,y,w=sp.symbols('z t x y w')
K=sp.QQ.frac_field(z)
checks=0


def ok(cond,msg):
    global checks
    if not cond:
        raise AssertionError(msg)
    checks+=1


def zero(e,msg):
    ok(sp.cancel(e)==0,msg)


def pol(e):
    return sp.Poly(sp.cancel(e),t,domain=K)


def critical_case(name,A,B,c_expected):
    A=sp.expand(A); B=sp.expand(B)
    f=pol(sp.diff(A,t)); g=sp.diff(B,t); h=sp.diff(A,z); k=sp.diff(B,z)
    c=sp.cancel(h*g-f.as_expr()*k)
    zero(c-c_expected,name+': flux')
    ok(c!=0 and not c.has(t),name+': base-field flux')
    a=f.degree(); ok(a>=1,name+': critical degree')
    rem=lambda v: pol(v).rem(f).as_expr()
    DB=lambda v: sp.cancel((-f.as_expr()*sp.diff(v,z)+h*sp.diff(v,t))/c)
    DA=lambda v: sp.cancel((g*sp.diff(v,z)-k*sp.diff(v,t))/c)
    zero(DA(A)-1,name+': DA(A)')
    zero(DA(B),name+': DA(B)')
    zero(DB(A),name+': DB(A)')
    zero(DB(B)-1,name+': DB(B)')
    zero(f.as_expr()*(-k/c)+g*h/c-1,name+': Bezout')

    invg=sp.invert(pol(g),f).as_expr()
    theta=rem(DB(f.as_expr()))
    zero(theta-rem(invg*f.diff().as_expr()),name+': leakage')
    ok(theta!=0,name+': leakage nonzero')

    # Exact rank-one Weyl correction for the projected operator g D_B.
    def matrix(v):
        return sp.Matrix(a,a,lambda i,j: pol(rem(v*t**j)).nth(i))
    E=sp.Matrix(a,a,lambda i,j: pol(sp.diff(t**j,t)).nth(i))
    Mt=matrix(t)
    Fprime=f.monic().diff()
    col=sp.Matrix([Fprime.nth(i) for i in range(a)])
    top=sp.zeros(1,a); top[0,a-1]=1
    anomaly=col*top
    zero((E*Mt-Mt*E-sp.eye(a)+anomaly).norm(),name+': Weyl correction')
    ok(anomaly.rank()==1,name+': correction rank')
    zero(sp.trace(anomaly)-a,name+': correction trace')

    # Projected transverse operator has the Euclidean carry defect.
    for j in range(a):
        zero(rem(g*DB(t**j))-sp.diff(t**j,t),name+f': gDB d/dt {j}')
    U=sum(t**j for j in range(a)); V=t**(a-1)
    carry=pol(U*V).div(f)[0].as_expr()
    defect=rem(DB(rem(U*V)))-rem(DB(U)*V+U*DB(V))
    zero(rem(defect+theta*carry),name+': Leibniz carry')

    # Normal derivative ideals become the unit ideal by order a.
    generated=f
    derivative=f.as_expr()
    for _ in range(a):
        derivative=DB(derivative)
        generated=sp.gcd(generated,pol(derivative))
    ok(generated.degree()==0,name+': normal jet unit ideal')

    # The obstruction persists after free Kummer extension blockwise.
    Mtheta=matrix(theta)
    defect_dim=sp.gcd(f,f.diff()).degree()
    ok(Mtheta.rank()==a-defect_dim,name+': conormal rank')
    for d in (2,3):
        blocks=sp.diag(*([Mtheta]*d))
        ok(blocks.rank()==d*(a-defect_dim),name+f': Kummer block {d}')


def global_certificate():
    A=(t*t+z)**2+t
    B=t*t+z
    f=sp.diff(A,t); g=sp.diff(B,t); h=sp.diff(A,z); k=sp.diff(B,z)
    c=sp.expand(h*g-f*k)
    DB=lambda v: sp.expand((-f*sp.diff(v,z)+h*sp.diff(v,t))/c)
    D=[f]
    for _ in range(3): D.append(DB(D[-1]))
    C=[1-4*t**3-4*t*z, 2*t*t,
       -sp.Rational(4,3)*t*t*(t*t+z), sp.Rational(1,3)*t**3]
    zero(sum(ci*di for ci,di in zip(C,D))-1,'global polynomial unit certificate')


def completion_control(d):
    p=sp.degree(d,t)+1; q=p+1
    A=sp.integrate(p*d,t)+z
    B=sp.integrate(q*t*d,t)+sp.Rational(q,p)*t*z
    critical_case('completion '+str(d),A,B,sp.Rational(q,p)*z)
    r=x*y**3-y
    original=A.subs({t:r,z:1/y},simultaneous=True)
    zero(sp.expand(original).coeff(y,-1)-1,'completion pole survives')


def max_control(N):
    p=N+3; q=p+1; aN=(-1)**N
    S=z+aN*t**(N+1)*z**(N+2)
    A=t**p+S
    B=t**q+sp.Rational(q,p)*t*S
    flux=sp.expand(sp.diff(A,z)*sp.diff(B,t)-sp.diff(A,t)*sp.diff(B,z))
    kappa=sp.Rational(q,p)
    predicted=kappa*(z+(N+3)*aN*t**(N+1)*z**(N+2)
                     +(N+2)*aN**2*t**(2*N+2)*z**(2*N+3))
    zero(flux-predicted,f'max N={N}: full determinant')
    ok(flux.has(t),f'max N={N}: not base-field flux')
    defect=sp.expand(flux-kappa*z)
    for j in range(N+2):
        zero(defect.coeff(z,j),f'max N={N}: low row {j}')
    r=x*y**3-y
    original_S=x*y*sum((1-x*y*y)**j for j in range(N+1))
    zero(S.subs({t:r,z:1/y},simultaneous=True)-original_S,
         f'max N={N}: descent')


def zero_j_control():
    D=t**3+t/z
    A=sp.expand(D**4+D**3); B=sp.expand(D**6)
    zero(sp.diff(A,z)*sp.diff(B,t)-sp.diff(A,t)*sp.diff(B,z),'zero-J flux')
    f=pol(sp.diff(A,t))
    T=-12*pol(A*sp.diff(B,t)).rem(f).as_expr()
    zero(T+sp.Rational(6561,2048)*D**2*(3*t*t+1/z),'zero-J nonconstant forcing')
    ok(pol(T).degree()==8,'zero-J forcing degree')
    Rhat=w**3+x*w
    Ah=sp.Poly(Rhat**4+x*x*Rhat**3,x,w)
    Bh=sp.Poly(Rhat**6,x,w)
    for F,bound,mark in ((Ah,12,8),(Bh,18,12)):
        ok(F.total_degree()<=bound,'zero-J degree')
        ok(all(sum(deg)>=mark for deg,coef in F.terms() if coef),'zero-J marked')
        zero(F.as_expr().subs(x,0)-w**bound,'zero-J endpoint')


def abhyankar_control():
    P=x+y**3; Q=y+P**2
    A=P.subs({x:z**3,y:t/z},simultaneous=True)
    B=Q.subs({x:z**3,y:t/z},simultaneous=True)
    critical_case('Abhyankar automorphism chart',A,B,3*z)


def main():
    # Automorphism controls, including repeated critical roots.
    for n in (2,3,5,6):
        A=t**n+z; B=t+A**2
        critical_case(f'automorphism n={n}',A,B,1)
        for r in (1,2,3):
            f=n*t**(n-1)
            v=f**r; common=pol(v); depth=None
            for j in range(1,r*(n-1)+1):
                v=sp.diff(v,t); common=sp.gcd(common,pol(v))
                if common.degree()==0:
                    depth=j; break
            ok(depth==r*(n-1),f'sharp thickening n={n} r={r}')

    critical_case('nonlinear automorphism',(t*t+z)**2+t,t*t+z,-1)
    global_certificate()
    zero_j_control()
    completion_control(t**3)
    completion_control(t*t-1)
    for N in range(4): max_control(N)
    abhyankar_control()

    print(f'PASS: {checks} exact assertions; 0 failures')
    print('Finite controls only; universal statements are proved in the note.')


if __name__=='__main__':
    main()
