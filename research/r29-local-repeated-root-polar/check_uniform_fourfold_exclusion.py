#!/usr/bin/env python3
"""Exact scoped replay for R29 note 04. Not a JC2 proof."""
import sympy as s

S,V,Z,q=s.symbols('S V Z q')
a,d,e,b,C0,C1,C2,D0=s.symbols('a d e b C0 C1 C2 D0')
A,T,E=s.symbols('A T E')

# Literal packet-13 local fourfold family.
Af=V**4*(V**2+d*V+e)
Bf=b*V**2
Cf=(C0+C1*V+C2*V**2+(-2*a**2+2*a*d-2*e)*V**3
    +(2*a-2*d)*V**4-2*V**5)
Df=D0-b*V
Ef=((-C1+a*C2+a**4-a**2*e)+(-C2-2*a**3+a**2*d)*V
    +(3*a**2-2*a*d+e)*V**2+(-2*a+d)*V**3+V**4)
Psi=s.expand(Af+S*Bf+S**2*Cf+S**3*Df+S**4*Ef)
F=s.diff(Psi,V)
G=s.expand(4*Psi-S*s.diff(Psi,S))
K=s.cancel(F.subs(S,V**2*Z)/V**3)
H=s.cancel(G.subs(S,V**2*Z)/V**4)
assert s.expand(K.subs(V,0)-2*(b*Z+2*e))==0
assert s.expand(H.subs(V,0)-(4*e+3*b*Z+2*C0*Z**2))==0

# Exceptional b!=0 contact: C0=b^2/(4e).
K=s.factor(K.subs(C0,b**2/(4*e)))
H=s.factor(H.subs(C0,b**2/(4*e)))
assert s.factor(H.subs(V,0)-(b*Z+2*e)*(b*Z+4*e)/(2*e))==0

# Tiny truncated-series engine: H(v,q(v))=0 at q=bz+2e, q(0)=0.
def conv(x,y,N):
    out=[s.S.Zero]*(N+1)
    for i,xi in enumerate(x):
        if xi==0: continue
        for j,yj in enumerate(y):
            if i+j>N: break
            if yj!=0: out[i+j]+=xi*yj
    return out

def pows(qc,j,N):
    out=[s.S.Zero]*(N+1); out[0]=1
    for _ in range(j): out=conv(out,qc,N)
    return out

def compose(polyq,qc,N):
    out=[s.S.Zero]*(N+1)
    for (j,),coef in polyq.terms():
        arr=pows(qc,j,N)
        for n in range(N+1): out[n]+=coef*arr[n]
    return out

def total_coeff(plist,qc,n):
    z=s.S.Zero
    for i,p in enumerate(plist):
        if i>n: break
        z += compose(p,qc,n-i)[n-i]
    return s.cancel(z)

def branch_coeffs(Kexpr,Hexpr,N):
    Kn=s.together(Kexpr).as_numer_denom()[0]
    Hn=s.together(Hexpr).as_numer_denom()[0]
    kp=[s.Poly(s.Poly(s.expand(Kn),V).coeff_monomial(V**i),q)
        for i in range(s.degree(Kn,V)+1)]
    hp=[s.Poly(s.Poly(s.expand(Hn),V).coeff_monomial(V**i),q)
        for i in range(s.degree(Hn,V)+1)]
    hlin=s.diff(s.Poly(s.expand(Hn),V).coeff_monomial(V**0),q).subs(q,0)
    qc=[s.S.Zero]
    out=[]
    for n in range(1,N+1):
        qc.append(s.S.Zero)
        rest=total_coeff(hp,qc,n)
        qc[n]=s.factor(-rest/hlin)
        out.append(s.factor(total_coeff(kp,qc,n)))
    return out

# d=0: first contact equations force a=0, C1=0 and the displayed C2.
C2d0=2*D0*e/b-b**2/(4*e**2)
Kd=s.factor(K.subs({d:0,a:0,C1:0,C2:C2d0,Z:(q-2*e)/b}))
Hd=s.factor(H.subs({d:0,a:0,C1:0,C2:C2d0,Z:(q-2*e)/b}))
kd=branch_coeffs(Kd,Hd,5)
assert all(x==0 for x in kd[:4])
assert s.factor(kd[4]-16*b**3*e**4)==0

# d!=0: weighted normalization d=1 and the first three independent
# contact equations.
B=s.symbols('B')
subn={
    a:A,d:1,e:E,b:B,
    C1:-B**2/(4*E**2),
    D0:-A**2*B+A*B+B**3*(1-2*E)/(8*E**4),
    C2:s.factor(2*(-A**2*B+A*B+B**3*(1-2*E)/(8*E**4))*E/B
                +B**2*(1-E)/(4*E**3)),
}
Kn=s.factor(K.subs(subn).subs(Z,(q-2*E)/B))
Hn=s.factor(H.subs(subn).subs(Z,(q-2*E)/B))
kb=branch_coeffs(Kn,Hn,8)
assert all(x==0 for x in kb[:4])

# Convert primitive numerators F5..F8 from B^2 to T.
def evenB_to_T(expr):
    num=s.together(expr).as_numer_denom()[0]
    P=s.Poly(s.expand(num),A,B,E,domain=s.QQ)
    out=s.S.Zero
    for (ia,ib,ie),coef in P.terms():
        assert ib % 2 == 0
        out += coef*A**ia*T**(ib//2)*E**ie
    return s.Poly(s.expand(out),A,T,E,domain=s.QQ).primitive()[1].as_expr()

Fs=[None]*9
for n in range(5,9): Fs[n]=evenB_to_T(kb[n-1])
F5,F6,F7,F8=(Fs[n] for n in range(5,9))

# A=0 branch: legal T,E are nonzero, but F5=F6=F7=0 forces both zero.
p5=s.Poly(s.expand(F5.subs(A,0)),T,E,domain=s.QQ).primitive()[1].as_expr()/T
p6=s.Poly(s.expand(F6.subs(A,0)),T,E,domain=s.QQ).primitive()[1].as_expr()/T
p7=s.Poly(s.expand(F7.subs(A,0)),T,E,domain=s.QQ).primitive()[1].as_expr()/T**2
g0=s.groebner([s.cancel(p5),s.cancel(p6),s.cancel(p7)],T,E,order='lex',domain=s.QQ)
g0expr=[s.factor(p.as_expr()) for p in g0.polys]
assert g0expr==[T,E**5]

# A!=0 branch: pairwise T-resultants have explicit A,E monomial factors.
R56=s.resultant(F5,F6,T)
R57=s.resultant(F5,F7,T)
R58=s.resultant(F5,F8,T)
G56=s.cancel(R56/(-16384*A**3*E**16))
G57=s.cancel(R57/(131072*A**6*E**24))
G58=s.cancel(R58/(-4194304*A**4*E**24))
assert all(s.denom(x)==1 for x in (G56,G57,G58))
RE1=s.resultant(G56,G57,A)
RE2=s.resultant(G56,G58,A)
gE=s.gcd(s.Poly(RE1,E),s.Poly(RE2,E)).monic().as_expr()
assert s.factor(gE-E**12*(E-1))==0

# Legal E!=0 gives E=1; there the contact ideal forces T=0.
g1=s.groebner([s.expand(F.subs(E,1)) for F in (F5,F6,F7,F8)],A,T,order='lex',domain=s.QQ)
g1expr=[s.factor(p.as_expr()) for p in g1.polys]
target=[(8*A**3+T)/8,A*T,T**2]
assert len(g1expr)==3 and all(s.expand(x-y)==0 for x,y in zip(g1expr,target))

print('PASS uniform multiplicity-four exclusion')
print('d=0 has nonzero fifth contact; d!=0 cannot have F5=F6=F7=F8=0 with b*e!=0')
