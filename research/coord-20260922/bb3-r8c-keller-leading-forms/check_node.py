"""bb3 row 8c (N) leaf: node valuation checks. Two independent paths.
Path T (toric): rays in (f,u) exponent space, kappa = <ray,(1,1)> - 1, v = min <ray,(i,j)>.
Path C (chart): substitute bb2 explicit charts (x'=z1^4 z2, y'=q0+z1 for N; x'=z1, y'=z2 for E3)
with f=x', u=(y'-beta(x'))/(c x'^5), random beta, c, generic z2, and take ord_z1.
Checks: (1) monomiality of v_N, v_E3 for random P and random beta; (2) kappa_N=-16, kappa_E3=-5;
(3) model P=g^2, Q=g^3 has (p_N,q_N)=(6,9), (p_3,q_3)=(2,3); (4) random Keller automorphisms
(tame compositions) satisfy max(p_N,q_N)>=19 and max(p_3,q_3)>=5 (Lemma Q consequence).
"""
import random, sympy as sp
random.seed(20260923)
f,u,z1,z2=sp.symbols('f u z1 z2')
R=lambda: sp.Rational(random.randint(-9,9) or 1, random.randint(1,5))

def ordz1(expr):
    e=sp.together(sp.expand(expr)); n,d=sp.fraction(e)
    def o(p):
        p=sp.Poly(sp.expand(p),z1); return min(m[0] for m in p.monoms())
    return o(n)-o(d)

def chart_N(beta,c,q0):
    zz=R()+3
    xp=z1**4*zz; yp=q0+z1
    return {f:xp, u:(yp-beta(xp))/(c*xp**5)}, (xp,yp)
def chart_E3(beta,c):
    zz=R()+2
    xp=z1; yp=zz
    return {f:xp, u:(yp-beta(xp))/(c*xp**5)}, (xp,yp)

def v_chart(P,sub): return ordz1(P.subs(sub, simultaneous=True))
def v_toric(P,ray):
    return min(ray[0]*i+ray[1]*j for (i,j) in sp.Poly(P,f,u).monoms())

fails=0
# (1) monomiality, random beta
for trial in range(12):
    q0=R(); b1,b2,b3=R(),R(),R(); c=R()
    beta=lambda x,q0=q0,b1=b1,b2=b2,b3=b3: q0+b1*x+b2*x**2+b3*x**7
    P=sum(R()*f**i*u**j for i in range(0,9) for j in range(0,4) if random.random()<0.35)+f
    subN,_=chart_N(beta,c,q0); subE,_=chart_E3(beta,c)
    a,b=v_chart(P,subN),v_toric(P,(4,-19)); a3,b3_=v_chart(P,subE),v_toric(P,(1,-5))
    if (a,a3)!=(b,b3_): fails+=1; print('MONO FAIL',trial,a,b,a3,b3_)
print('monomiality trials done, fails',fails)
# (2) kappa via chart: ord_z1 of det d(f,u)/d(z1,z2) with symbolic z2
for name,(rx,ry) in {'N':(z1**4*z2, sp.Rational(2,3)+z1),'E3':(z1,z2)}.items():
    beta=lambda x: sp.Rational(2,3)+5*x+x**3; c=sp.Rational(7,2)
    F=rx; U=(ry-beta(rx))/(c*rx**5)
    jac=sp.simplify(sp.diff(F,z1)*sp.diff(U,z2)-sp.diff(F,z2)*sp.diff(U,z1))
    n,d=sp.fraction(sp.together(jac))
    o=lambda p: min(m[0] for m in sp.Poly(sp.expand(p),z1).monoms())
    print('kappa',name,o(n)-o(d),'toric',{'N':4-19-1,'E3':1-5-1}[name])
# (3) model
l0=sp.Rational(3,2); g=f**4*u-l0*f; P,Q=g**2,g**3
print('model (pN,qN)=',(-v_toric(P,(4,-19)),-v_toric(Q,(4,-19))),'(p3,q3)=',(-v_toric(P,(1,-5)),-v_toric(Q,(1,-5))),
      'chart N:',(-v_chart(P,chart_N(lambda x:0,1,0)[0]),-v_chart(Q,chart_N(lambda x:0,1,0)[0])),
      'J=',sp.expand(sp.diff(P,f)*sp.diff(Q,u)-sp.diff(P,u)*sp.diff(Q,f)))
# (4) random tame automorphisms
bad=0
for t in range(40):
    A,B=f,u
    for s in range(random.randint(1,3)):
        if random.random()<0.5:
            A=sp.expand(A+R()*B**random.randint(1,3)+R()*B)
        else:
            B=sp.expand(B+R()*A**random.randint(1,3)+R()*A)
        if random.random()<0.3: A,B=B,-A
    A=sp.expand(A+R()); B=sp.expand(B+R())
    J=sp.expand(sp.diff(A,f)*sp.diff(B,u)-sp.diff(A,u)*sp.diff(B,f)); assert J.is_number and J!=0
    pN,qN=-v_toric(A,(4,-19)),-v_toric(B,(4,-19)); p3,q3=-v_toric(A,(1,-5)),-v_toric(B,(1,-5))
    if max(pN,qN)<19 or max(p3,q3)<5 or pN+qN<15: bad+=1; print('KELLER BOUND FAIL',A,B)
print('tame automorphism bound checks: 40, fails',bad)
