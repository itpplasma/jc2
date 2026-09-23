# bl1: double points of W_b=(t^3-3t, t^5+b t^4-2b t^2-5t) via e1=s+t, e2=st=e1^2-3.
import sympy as sp
s,t,b,e1,e2=sp.symbols('s t b e1 e2')
q=lambda u: u**5+b*u**4-2*b*u**2-5*u
dd=sp.cancel((q(s)-q(t))/(s-t))
# express symmetric dd in e1,e2
poly=sp.Poly(sp.expand(dd),s,t)
sym=sp.polys.polyfuncs.symmetrize(sp.expand(dd),[s,t],formal=True)
expr=sym[0].subs({sym[2][0][0]:e1, sym[2][1][0]:e2}) if sym[2] else sym[0]
g=sp.factor(sp.expand(expr.subs(e2,e1**2-3)))
print("node/cusp polynomial in e1:", g)
h=sp.factor(sp.cancel(sp.expand(expr.subs(e2,e1**2-3))/((e1-2)*(e1+2))))
print("after removing cusp roots e1=+-2:", h)
hp=sp.Poly(h,e1)
print("discriminant in b (tacnode / node on cusp):", sp.factor(sp.discriminant(hp)), " h(2)=",sp.factor(h.subs(e1,2))," h(-2)=",sp.factor(h.subs(e1,-2)))
