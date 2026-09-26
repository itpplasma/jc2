"""Explicit tangential realisation of the D-level of survivor (a): two cuspidal (2,3) cubics,
C1 = (t^2, t^3) with end [0:1:0], C2 = (u^3 - 5/6 u^2 + 5/6, u^2) with end [1:0:0],
tangent at (1,1). Prints the intersection partition i_p and checks cusps are off the other curve."""
import sympy as sp
t,u,x,y=sp.symbols('t u x y')
c=sp.Rational(-5,6); e=1-1-c
f1=sp.expand(sp.resultant(x-t**2, y-t**3, t))
f2=sp.expand(sp.resultant(x-(u**3+c*u**2+e), y-u**2, u))
print('f1 =', f1); print('f2 =', f2)
# intersection multiplicities: substitute the parametrisation of C1 into f2
g=sp.Poly(sp.expand(f2.subs({x:t**2,y:t**3})), t)
print('deg in t', g.degree())
fl=sp.factor_list(g.as_expr())
print('factor list', fl)
print('cusp of C1 (0,0) on C2?', f2.subs({x:0,y:0})==0, '| cusp of C2 (5/6,0) on C1?', f1.subs({x:e,y:0})==0)
# multiplicities of roots (t parametrises C1 bijectively): partition of 9
roots=sp.roots(g, multiple=False) if g.degree()<=4 else None
sqf=sp.sqf_list(g.as_expr()); print('sqf', [(sp.degree(p,t),m) for p,m in sqf[1]])
