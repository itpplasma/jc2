#!/usr/bin/env python3
import sympy as s
x,y,t,z,v=s.symbols('x y t z v')
checks=[]
def ck(name,expr):
    ok=bool(expr)
    checks.append((name,ok))
    if not ok: print('FAIL',name)

def J(f,g,a=x,b=y): return s.expand(s.diff(f,a)*s.diff(g,b)-s.diff(f,b)*s.diff(g,a))

def key(P,Q,m,n,c,k): return s.expand((m*P*s.diff(Q,x)-n*Q*s.diff(P,x))/(c*k)-y)

# 1. Legal target covariance on actual Keller automorphisms.
for j,(P,Q,k) in enumerate([
    (x+y**2, y+(x+y**2)**3, s.Integer(1)),
    (y+x**2, x, s.Integer(-1)),
    (2*x+y**2, 3*y+(2*x+y**2)**2, s.Integer(6)),
]):
    m,n,c=2,5,s.Rational(3,2)
    b=s.Rational(j-1,2); g=2-s.Symbol('T')+3*s.Symbol('T')**2
    T=s.Symbol('T'); gP=s.expand(g.subs(T,P)); gp=s.diff(g,T).subs(T,P)
    P1=s.expand(P+b); Q1=s.expand(Q+gP)
    K=key(P,Q,m,n,c,k); K1=key(P1,Q1,m,n,c,k)
    corr=s.expand((m*b*s.diff(Q,x)+(m*(P+b)*gp-n*gP)*s.diff(P,x))/(c*k))
    ck(f'covariance-{j}',s.expand(K1-K-corr)==0)
    ck(f'jacobian-{j}',J(P1,Q1)==k)

# 2. Triangular target operator really has no zero pivots for i<=floor(n/m).
for m,n in [(2,3),(2,5),(3,5),(3,7),(4,9)]:
    ck(f'pivots-{m}-{n}',all(m*i-n!=0 for i in range(n//m+1)))

# 3. Resonant top coefficient cancellation: purely leading algebra.
R=y*(y+1); m,n,U=2,5,1; c=s.Integer(2); k=s.Integer(3); aa=s.Integer(2)
Plead=aa*R**m*x**(m*U)
eta=s.Integer(7)
for r in range(n//m+1):
    d=(r+1)*m*U-1
    Ktop=eta*R**(m*(r+1))*x**d
    lam=-c*k*eta/((m*r-n)*m*U*aa**(r+1))
    corr=s.expand((m*r-n)*lam*Plead**r*s.diff(Plead,x)/(c*k))
    ck(f'resonant-{r}',s.Poly(s.expand(Ktop+corr),x).degree()<d)

# 4. Newton scalar-formula counterexample and repaired maximum face.
X=t**6+t**3+z*t; Y=t**-3
h=x*y**2-1-y
f=s.expand(x*h**2+x**3*y*h**3)
out=s.expand(f.subs({x:X,y:Y}))
ck('newton-h',s.expand(h.subs({x:X,y:Y})-z*t**-5)==0)
ck('newton-residue',s.expand(out.coeff(t,0)-z**3)==0)
ck('newton-t6-zero',s.expand(out.coeff(t,6))==0)
Pxy=s.Poly(f,x,y)
M=max(6*i-3*j for (i,j),co in Pxy.terms())
facesum=sum(co for (i,j),co in Pxy.terms() if 6*i-3*j==M)
ck('newton-max-weight',M==15)
ck('newton-face-cancels',s.expand(facesum)==0)

# 5. Newton area can increase under legal source shear.
def hull_area(points):
    pts=sorted(set(points)|{(0,0)})
    def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[]
    for p in pts:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    up=[]
    for p in reversed(pts):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    H=lo[:-1]+up[:-1]
    return abs(sum(H[i][0]*H[(i+1)%len(H)][1]-H[i][1]*H[(i+1)%len(H)][0] for i in range(len(H))))/2
P=y+x**2; Q=x; K=key(P,Q,2,3,1,-1)
ck('area-base',hull_area(s.Poly(K,x,y).monoms())==1)
for N in range(1,6):
    K1=s.expand(K.subs(x,x+y**N))
    ck(f'area-{N}',hull_area(s.Poly(K1,x,y).monoms())==2*N)

# 6. High-centre face and exact centre removal.
u=s.symbols('u')
ell0=2; ff0=(u+1)**2; gg0=(u+1)**3; MF,MG=6,9
F0=s.expand(t**MF*ff0.subs(u,z*t**-ell0)); G0=s.expand(t**MG*gg0.subs(u,z*t**-ell0))
br=s.expand(MG*s.diff(ff0,u)*gg0-MF*ff0*s.diff(gg0,u))
ck('face-bracket-zero',br==0)
ck('face-J-zero',J(F0,G0,z,t)==0)
Xs=t**8+z*t**6; Ys=t**-1
ck('face-source-F',s.expand((x**2*y**10).subs({x:Xs,y:Ys})-F0)==0)
ck('face-source-G',s.expand((x**3*y**15).subs({x:Xs,y:Ys})-G0)==0)
Fnew=s.expand(F0.subs(z,-t**2+v)); Gnew=s.expand(G0.subs(z,-t**2+v))
ck('centre-removal-F',s.expand(Fnew-v**2*t**2)==0)
ck('centre-removal-G',s.expand(Gnew-v**3*t**3)==0)

failed=[n for n,ok in checks if not ok]
print(f'R12-07 compact exact checks: {len(checks)}; failures: {len(failed)}')
if failed:
    print('\n'.join(failed)); raise SystemExit(1)
print('PASS')
