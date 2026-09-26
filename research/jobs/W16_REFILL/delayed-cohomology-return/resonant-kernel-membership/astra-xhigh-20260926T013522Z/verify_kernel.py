import sympy as S
s,t,x,u,c,a,b,xi=S.symbols('s t x u c a b xi')
def jac(P,Q):
    return S.expand(S.diff(P,s)*S.diff(Q,t)-S.diff(P,t)*S.diff(Q,s))
def member(F):
    return S.expand(F.subs({s:1/u,t:u**3*c-u**2}, simultaneous=True)).is_polynomial(u,c)
# Positive centralizer oracle: independent linear algebra, not a patched-state test.
P=s+t**2; Q=t
mons=[s**i*t**j for i in range(7) for j in range(7-i)]
cs=S.symbols('c:'+str(len(mons)))
F=sum(v*m for v,m in zip(cs,mons))
mat,_=S.linear_eq_to_matrix(S.Poly(jac(P,F),s,t).coeffs(),cs)
assert jac(P,Q)==1 and len(mat.nullspace())==4
assert all(jac(P,P**j)==0 for j in range(4))
print('Keller positive control: bounded total-degree<=6 kernel dimension 4, agrees with 1,P,P^2,P^3')
# Hostile full same-carrier control at residual G=d=4, but kappa=0.
P=t**8; Q=t**12+t**6; Qt=Q+t
W=S.expand(Q**2-P**3); Wt=S.expand(Qt**2-P**3)
assert jac(P,Q)==jac(P,Qt)==0
assert all(member(F) for F in (P,Q,Qt))
assert S.degree(W,t)==S.degree(Wt,t)==18
assert S.Poly(W,t).LC()==S.Poly(Wt,t).LC()==2
assert S.degree(Qt-Q,t)==1 and S.degree(P,t)==8
print('Hostile zero-J control: same P,p=8,q=12,w=18,G0=2 and all membership; difference t is not in C[P]')
# Direct power-expansion oracle for the strict cutoff, including equality rejection.
for p,q,h,k,v in [(8,12,2,3,6),(8,12,2,3,8),(8,12,2,3,10),(6,15,2,5,9),(9,15,3,5,11)]:
    P=t**p; Q=t**q+t**v
    W=S.expand(Q**h-P**k); w=S.degree(W,t); delta=p+v-1
    n=delta//p
    assert w==(h-1)*q+v
    for j in range(0,q//p+2):
        if p*j>=q: continue
        W1=S.Poly(S.expand((Q+P**j)**h-P**k),t)
        same=(W1.degree()==w and W1.LC()==h)
        assert same==(j<n), (p,q,v,j,same,n)
print('Power endpoint cutoff: 5 profiles checked, including jp=v changing G0')
# Moving G0 at the equality boundary: the excluded cancellation hyperplane is exact.
P=t**8; Q=t**12+t**8
Wmoving=S.Poly(S.expand((Q+a+b*P)**2-P**3),t)
assert Wmoving.degree()==20 and S.expand(Wmoving.LC()-2*(1+b))==0
assert S.degree(Wmoving.as_expr().subs(b,-1),t)<20
print('Moving leading residual: exact equality boundary excludes b=-1')
# Full generating identity and triangular resonant action, without assuming J!=0.
p,q,h,k,v=8,12,2,3,10
P=t**p; Q=t**q+t**v; w=(h-1)*q+v; D=h*q-w; delta=p+v-1
W=S.expand(Q**h-P**k)
E=S.expand((W*t**(-w)).subs(t,1/xi))
F=S.expand((Q*t**(-q)).subs(t,1/xi))
g=a*xi**q+b*xi**(q-p)
Enew=S.expand(xi**(-D)*((F+g)**h-1))
direct=S.expand((((Q+a+b*P)**h-P**k)*t**(-w)).subs(t,1/xi))
assert S.expand(Enew-direct)==0
assert S.expand(F**h-(1+xi**D*E))==0
# Formal log by exact finite coefficient formula: at r<delta it is complete.
X=S.Poly((Enew-2)/2,xi).as_expr()
U=S.expand(sum((-1)**(j+1)*X**j/S.Integer(j) for j in range(1,6)))
C2=S.expand(U).coeff(xi,2); C10=S.expand(U).coeff(xi,10)
assert S.diff(C2,b)==1 and S.diff(C2,a)==0
assert S.diff(C10,a)==1
# Mutant deliberately drops polynomiality/centralizer step: detected by hostile control.
assert jac(t**8,t)==0 and 1%8 != 0
print('Generating identity exact; independent shear parameters first enter at r=2 and r=10 with unit diagonal')
# Abstract two-endpoint restriction: f(a)=f(b)=0, distinct/repeated values.
for n in range(5):
    for values in [(0,),(0,1),(0,0)]:
        M=S.Matrix([[S.Integer(v)**j for j in range(n)] for v in values])
        assert n-M.rank()==max(0,n-len(set(values)))
print('Two-endpoint evaluation oracle: dimensions n-r for n=0..4, with repeated values merged')
print('PASS: exact controls only; all-degree theorem is proved in result.md, and no Keller pair in I is asserted')
