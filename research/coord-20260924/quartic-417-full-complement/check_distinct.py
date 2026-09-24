import sympy as S
from pathlib import Path
import json,time
x,y,t=S.symbols('x y t'); e=S.Rational(1,100)
p=t**4+4*e*t**3/3-2*(1+e)*t**2
q=S.integrate(S.diff(p,t)*(t**3+t**13),t)
r=S.rem(q,p-x,t)
f=S.resultant(p-x,r-y,t)
d=S.Poly(S.discriminant(f,y),x)
print('discriminant degree',d.degree(),flush=True)
cusp=S.prod((x-p.subs(t,c))**m for c,m in [(0,5),(1,3),(-1-e,3)])
rem=S.div(d,S.Poly(cusp,x)); assert rem[1].is_zero
coeff,factors=S.sqf_list(rem[0]);print('remaining factors',[(g.degree(),m) for g,m in factors],flush=True)
assert len(factors)==1 and factors[0][1]==2 and factors[0][0].degree()==20
N=factors[0][0];assert S.gcd(N,S.Poly(cusp,x)).degree()==0
out={'epsilon':str(e),'p':str(p),'q':str(q),'implicit_equation':str(f),'node_x_polynomial':str(N.as_expr()),'discriminant_degree':d.degree(),'node_degree':N.degree(),'node_squarefree':True,'cusp_disjoint':True}
Path('research/coord-20260924/quartic-417-full-complement/distinct-anchor.json').write_text(json.dumps(out,indent=2)+'\n')
