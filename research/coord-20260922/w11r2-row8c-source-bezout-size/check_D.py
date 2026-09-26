"""Explicit target D for the survivor: C1 nodal (x,y)=(t^2+1,t^3-t), end [0:1:0];
C2 cuspidal (x,y)=(u^3+2,u^2+3), end [1:0:0]. Check: 9 distinct transverse
intersection points (squarefree degree-9 resultant), node/cusp off the other curve."""
import sympy as sp
t,u,x,y=sp.symbols('t u x y')
f1=sp.resultant(x-(t**2+1), y-(t**3-t), t)   # implicit C1
f2=sp.resultant(x-(u**3+2), y-(u**2+3), u)   # implicit C2
r=sp.resultant(f1,f2,y); r=sp.Poly(sp.expand(r),x)
print('deg Res_y', r.degree(), 'squarefree', sp.degree(sp.gcd(r.as_expr(), sp.diff(r.as_expr(),x)),x)==0)
G=sp.groebner([f1,f2],x,y,order='lex'); print('groebner lex last deg', sp.Poly(G.exprs[-1],y).degree())
print('node (2,0) on C2?', f2.subs({x:2,y:0})!=0 and 'off' or 'ON', '| cusp (2,3) on C1?', f1.subs({x:2,y:3})!=0 and 'off' or 'ON')
# transversality: Jacobian det nonzero at every common point (numeric)
sols=sp.Poly(G.exprs[-1],y).nroots(n=30); bad=0
for yy in sols:
    xs=[sp.nsimplify(0)]
    px=sp.Poly(G.exprs[0].subs(y,yy),x).nroots(n=30) if sp.Poly(G.exprs[0],x).degree()>0 else []
    for xx in px:
        if abs(complex(f1.subs({x:xx,y:yy})))<1e-8 and abs(complex(f2.subs({x:xx,y:yy})))<1e-8:
            J=sp.Matrix([[sp.diff(f1,x),sp.diff(f1,y)],[sp.diff(f2,x),sp.diff(f2,y)]]).subs({x:xx,y:yy}).det()
            if abs(complex(J))<1e-8: bad+=1
print('common roots', len(sols), 'non-transverse', bad)
