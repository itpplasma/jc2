#!/usr/bin/env python3
"""Exact independent identities and source controls, not degree enumeration."""
import sympy as s
x,y=s.symbols('x y')
lam,K=s.symbols('lambda K',nonzero=True)
c=s.Function('c')(y); d=s.Function('d')(y)
a=s.diff(c,y)+lam
H=d*d+c*a*a
E=s.Matrix([a*x+d,-x*x-c]); DE=E.jacobian([x,y])
def zero(f):
    assert s.expand(f)==0, f
zero(s.trace(DE)-lam)
zero(s.together(DE.det().subs(x,-d/a)+s.diff(H,y)/a-2*s.diff(a,y)*H/a**2).expand())
# Actual sharp quadratic-W automorphism: n=2 is essential to exclusion.
p=x*x+y; q=p*p+x
n,m=2,4
J=s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x)
w=s.expand(n*p*s.diff(q,x)-m*s.diff(p,x)*q)
v=s.expand(n*p*s.diff(q,y)-m*s.diff(p,y)*q)
zero(J+1); zero(w-(2*y-6*x*x)); zero(v+4*x)
field=s.Matrix([v,-w]); DF=s.Matrix([p,q]).jacobian([x,y])
zero((DF*field-s.diag(-n,-m)*s.Matrix([p,q]))[0])
zero((DF*field-s.diag(-n,-m)*s.Matrix([p,q]))[1])
D0=field.jacobian([x,y]).subs({x:0,y:0})
T0=DF.subs({x:0,y:0})
assert T0.det()!=0 and T0*D0==s.diag(-n,-m)*T0
# Normalized c=2y, alpha=-4, d=0; H=32y and K=8.
assert s.diff(32*y,y)+8*(-4)==0
assert s.residue(-4/(32*y),y,0)==-s.Rational(1,8)
# Universal vertical determinant check at the two distinct roots +/-v.
v0,ap,dp=s.symbols('v0 alpha_prime d_prime',nonzero=True)
Dp=2*v0*(ap*v0+dp); Dm=2*(-v0)*(ap*(-v0)+dp)
zero(Dp-Dm-4*v0*dp)
zero((Dp+Dm)/2-2*v0*v0*ap)
# Degree-two identity checked by direct expansion, not the stated equations.
r,t,e=s.symbols('r t e',nonzero=True)
c2=-r*r*y*y+t; a2=s.diff(c2,y)+lam
d2=-2*r**3*y*y+r*lam*y+e
h2=s.expand(d2*d2+c2*a2*a2)
expected=(-4*e*r**3+4*r**4*t)*y*y+(2*lam*e*r-4*lam*r*r*t)*y+lam*lam*t+e*e
zero(h2-expected)
# False log-derivative control: full vertical determinants detect the gap.
cs=c2.subs(t,K/(4*r*r)); ds=d2.subs(e,0)
hs=s.expand(ds*ds+cs*a2*a2)
zero(hs-K*r*r*(y-lam/(2*r*r))**2)
zero(s.diff(hs,y)+K*a2)
beta=lam/(2*r*r)
zero(a2.subs(y,beta)); zero(ds.subs(y,beta))
zero(s.diff(ds,y).subs(y,beta)+lam*r)
assert s.diff(ds,y).subs(y,beta)!=0
# If double-fiber terms were discarded, this control would falsely pass.
# Degree-one H case: exact divisibility remainder forces K=-2lambda^2.
h1=h2.subs(e,r*t).expand()
g1=s.diff(h1,y)+K*a2
zero((g1-K*h1/(lam*t)).expand()+r*r*t*(K+2*lam*lam)/lam)
# Degree-four identity from the original norm, with every coefficient free.
A,B,C=s.symbols('A B C'); L=B+lam; Delta=A*A+4*C
c4=-y**4+A*y*y+B*y+C; a4=s.diff(c4,y)+lam
d4=4*y**5-4*A*y**3-(2*B+L)*y*y+(A*A/s.Integer(2)-2*C)*y+A*L/2
h4=s.expand(d4*d4+c4*a4*a4)
expected4=(-4*lam*B)*y**4+(B-lam)*Delta*y**3+(Delta**2/4+2*A*B*L)*y*y+L*(A*Delta+2*B*L)*y/2+L*L*Delta/4
zero(h4-expected4)
# Universal high-coefficient cancellation specification has a unique solution
# once the sign of d's leading coefficient is selected.
u=s.symbols('u0:5'); trial=4*y**5+sum(u[i]*y**i for i in range(5))
poly=s.Poly(s.expand(trial*trial+c4*a4*a4),y)
sol=s.solve([poly.coeff_monomial(y**i) for i in range(5,10)],u,dict=True)
assert len(sol)==1; zero(trial.subs(sol[0])-d4)
# Degree-four G=0 comparisons after eliminating its leading equation.
g4=s.Poly(s.expand(s.diff(h4,y)+K*a4).subs(K,-4*lam*B),y)
zero(g4.coeff_monomial(y*y)-3*(B-lam)*Delta)
zero(g4.coeff_monomial(y).subs(C,-A*A/4)-4*A*B*(B-lam))
zero(g4.coeff_monomial(1).subs({A:0,C:0})-B*(B+lam)*(B-3*lam))
# The B=0 residual division is verified without sampling A,C.
h3=h4.subs(B,0); a3=a4.subs(B,0)
g3=s.expand(s.diff(h3,y)+K*a3-4*K*h3/(lam*Delta))
zero(s.Poly(g3,y).coeff_monomial(y*y)+Delta*(3*lam*lam+K)/lam)
# Resonant affine field: an eigenfunction of weight 2 lacks the eta term.
eta=s.symbols('eta'); coeff=s.symbols('b0:6')
basis=[1,x,eta,x*x,x*eta,eta*eta]
f=sum(a*b for a,b in zip(coeff,basis))
Df=x*s.diff(f,x)+(2*eta-x*x)*s.diff(f,eta)-2*f
zero(s.Poly(Df,x,eta).coeff_monomial(x*x)+coeff[2])
print('PASS: actual Keller boundary; all-root and double-fiber formulas.')
print('PASS: independent quadratic/quartic norm and cancellation identities.')
print('PASS: false scalar-index control fails individual vertical conditions.')
print('PASS: source eigenfunction resonance control; no finite-degree theorem inferred.')
