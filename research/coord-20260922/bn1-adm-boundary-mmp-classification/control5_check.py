# Exact check of Lemma T invariants on the section-5 control of
# row8c-nonmonomial-poleone-max (m=2,c=1,ell=0). Path 1: substitution + t-order.
import sympy as sp
x,y,t,s,w=sp.symbols('x y t s w')
B=x**3*y**2; W=x**2*y
G=x*(1-B); H=W**3*(B-1)**2; S=G+H
P=sp.expand(S**2-y); Q=sp.expand(S**3+S-sp.Rational(3,2)*x*y)
J=sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))
print('deg J', sp.Poly(J,x,y).total_degree(), 'J const?', J.is_number)
Bv=1+t*s
sub={x:Bv/t**2, y:t**3/Bv}
def tord(expr):
    e=sp.together(sp.expand(expr.subs(sub)))
    n,d=sp.fraction(e)
    n=sp.Poly(sp.expand(n),t); d=sp.Poly(sp.expand(d),t)
    on=min(m[0] for m in n.monoms()); od=min(m[0] for m in d.monoms())
    return on-od
print('v_E(x),v_E(y)',tord(x),tord(y))
print('v_E(P),v_E(Q)',tord(P),tord(Q))
print('v_E(J)',tord(J))
