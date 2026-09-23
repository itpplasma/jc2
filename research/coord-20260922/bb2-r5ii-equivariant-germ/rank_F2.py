# For P = c(u^2+B u c^q+A c^{2q}) (general weight-gp invariant P up to scaling), compute the image
# of D=Jac(P,.) on the weight-gq space; test whether u^(e-1) is in it and what Q(0,c) must be.
import sympy as sp, sys
u,c,A,B=sp.symbols('u c A B')
g,p=int(sys.argv[1]),int(sys.argv[2]); e=g+2; q=(g*p-1)//2
P=c*(u**2+B*u*c**q+A*c**(2*q))
MQ=[(a,g*q-q*a) for a in range(g+1)]
wJ=g*q+g*p-q-1; MJ=[(a,wJ-q*a) for a in range(wJ//q+1) if wJ-q*a>=0]
cols=[]
for (a,b) in MQ:
    m=u**a*c**b; d=sp.Poly(sp.expand(sp.diff(P,u)*sp.diff(m,c)-sp.diff(P,c)*sp.diff(m,u)),u,c)
    cols.append([d.coeff_monomial(u**aa*c**bb) for (aa,bb) in MJ])
M=sp.Matrix(cols).T
tgt=sp.Matrix([1 if (aa,bb)==(e-1,0) else 0 for (aa,bb) in MJ])
print("J monomials:",MJ[:3],"... count",len(MJ),"; Q unknowns",len(MQ))
Aug=M.row_join(tgt)
print("rank M (generic A,B):",M.subs({A:sp.Rational(3,7),B:sp.Rational(2,5)}).rank(),
      " rank [M|u^(e-1)]:",Aug.subs({A:sp.Rational(3,7),B:sp.Rational(2,5)}).rank())
# which monomials of weight wJ are divisible by c only? list MJ with b=0
print("pure-u J monomials:",[m for m in MJ if m[1]==0])
Dt=sp.factor(Aug.det())
print("det[M|u^(e-1)] =",str(Dt)[:300])
