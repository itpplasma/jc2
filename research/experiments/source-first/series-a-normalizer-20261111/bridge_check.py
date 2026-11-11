# Dictionary between the normal form of Guccione-Guccione-Valqui (GGV 2017, Thm 8.12)
#     [P6,Q6] = j := x^4 y + mu3 x^3 + mu2 x^2 + mu1 x + mu0   (mu0 != 0)
# and Wright's rings W(a1,a2) = C[y, xy, x^2 y + a1 x, x^3 y + a1 x^2 + a2 x].
# Claim: (xt, yt) := (x/j, -j^3/x^4 + G(j/x)) with
#     G(I) = I^4/mu0 - (mu1/mu0) I^3 - mu2 I^2 - (mu0 mu3 + mu1 mu2) I
# is polynomial in (x,y) for the second entry, has Jacobian j, and along E = {j = 0}
#     yt = g1 t + g2 t^2 + (g3 - 1/x) t^3 + g4 t^4,   t = 1/xt = j/x,
# so E is a prime with v(xt) = -1 in position (alpha2, alpha3) = (g1, g2) = (-(mu0 mu3 + mu1 mu2), -mu2).
import sympy as sp
x,y,m0,m1,m2,m3=sp.symbols('x y mu0 mu1 mu2 mu3')
j=x**4*y+m3*x**3+m2*x**2+m1*x+m0
I=j/x
g4=1/m0; g3=-m1/m0; g2=-m2; g1=-(m0*m3+m1*m2)
yt=sp.simplify(-j**3/x**4+g4*I**4+g3*I**3+g2*I**2+g1*I)
num,den=sp.fraction(sp.cancel(sp.together(yt)))
print('yt polynomial in x,y:', not (den.has(x) or den.has(y)), ' denominator:', sp.factor(den))
xt=x/j
J=sp.simplify(sp.diff(xt,x)*sp.diff(yt,y)-sp.diff(xt,y)*sp.diff(yt,x))
print('Jacobian of (xt,yt) minus j:', sp.simplify(J-j))
# case mu=(mu0,mu1,mu2,mu3)=(-1,0,1,0): compare with the packet's chart (x,y)=(v,r)
v,r=sp.symbols('v r')
sub={x:v,y:r,m0:-1,m1:0,m2:1,m3:0}
print('packet case: xt =',sp.simplify(xt.subs(sub)),'  yt =',sp.factor(yt.subs(sub)))
# position of the complement E'' of the chart in the bundle x: with w = x^3 y + a1 x^2 + a2 x,
# the curve E (y = -m(x)/x^4) has w finite at x = infinity iff (a1,a2) = (mu3,mu2):
a1,a2=sp.symbols('a1 a2')
w=sp.expand((x**3*y+a1*x**2+a2*x).subs(y,-(m3*x**3+m2*x**2+m1*x+m0)/x**4))
print('w on E:', sp.collect(w,x))
