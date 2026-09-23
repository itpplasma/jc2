import sympy as S
f,u,z,L,s,v,l=S.symbols('f u z L s v l', nonzero=True)
def jac(a,b,x,y): return S.expand(S.diff(a,x)*S.diff(b,y)-S.diff(a,y)*S.diff(b,x))
def order(expr,var):
    expr=S.cancel(expr)
    num,den=S.fraction(expr)
    return min(m[0] for m,c in S.Poly(num,var).terms())-min(m[0] for m,c in S.Poly(den,var).terms())
# Direct generic E1 chart.
F=1/z; Y=L/z**2; U=S.cancel((Y-F**4)/F**5)
assert U==-z+L*z**3
assert order(U,z)==1
assert S.cancel(F**3*U+F**2)==L
assert S.cancel(jac(F,U,z,L))==-z
# Independent chart from the actual two blow-ups at L cap Gamma.
a=s; tau=s*s*v
Fb=a/tau; Yb=1/tau; Ub=S.cancel((Yb-Fb**4)/Fb**5)
assert Ub==s**3*v**4-s*v
assert order(Ub,s)==1
assert S.cancel(Yb/Fb**2)==v
# E2 chart and a coefficient-parametric beta up to degree four.
beta=S.symbols('b0:5'); B=sum(beta[i]*f**i for i in range(5))
FE=1/v; YE=1/(s*v)
UE=S.cancel((YE-B.subs(f,FE))/FE**5)
assert S.cancel(UE-(v**4/s-v**5*B.subs(f,1/v)))==0
assert order(UE,s)==-1
# beta=0 corner-defect control, independent monomial valuations.
T=f*(f**3*u-l); P=S.expand(T**2+u**3); Q=S.expand(T**3)
def val(poly,w): return min(w[0]*a+w[1]*b for (a,b),c in S.Poly(poly,f,u).terms())
assert val(P,(-1,3))==-2 and val(Q,(-1,3))==-3
assert val(P,(0,-1))==-3 and val(Q,(0,-1))==-3
ps=S.expand(P.subs({f:1/z,u:z**3*L}, simultaneous=True))
qs=S.expand(Q.subs({f:1/z,u:z**3*L}, simultaneous=True))
assert S.expand(ps.coeff(z,-2)-(L-l)**2)==0
assert S.expand(qs.coeff(z,-3)-(L-l)**3)==0
w=S.symbols('w')
assert order(ps.subs(L,l+z*w),z)>=0
assert order(qs.subs(L,l+z*w),z)>=0
assert jac(P,Q,f,u)!=0 and jac(P,Q,f,u).subs(f,0)==0
assert jac(f,u,f,u)==1
R=S.expand(T**2+u)
assert [-val(R,wgt) for wgt in [(-1,3),(0,-1),(1,-5),(4,-19)]]==[2,2,5,19]
print('PASS: beta=f^4 E1 mismatch, independent blow-up oracle, E2 formula, corner defect, (0,3,1) control')
