import json
from pathlib import Path
import sympy as S
x,y=S.symbols('x y')
s=x*y+1
p=x*s+1
u=S.expand(p**2*(s**2+y)-S.Rational(5,3)*p*s-s/S.Integer(3))
h=S.expand(6*p**2*s-8*p+4)
maps=[('identity',x,y),('swap',y,x),('x_plus_y2',x+y**2,y),('x_minus_y2',x-y**2,y),('y_plus_x2',x,y+x**2),('y_minus_x2',x,y-x**2),('two_shears',x+y**2,y+(x+y**2)**2),('inverse_two_shears',x-(y-x**2)**2,y-x**2),('affine_mixed',x+y+1,x+2*y-1)]
deg=lambda f:S.Poly(f,x,y).total_degree()
rows=[]
for name,X,Y in maps:
    det=S.expand(S.diff(X,x)*S.diff(Y,y)-S.diff(X,y)*S.diff(Y,x))
    assert det in (1,-1)
    # Expand the original source, independently of factor-degree prediction.
    vals=[S.Poly(f,x,y).as_expr().subs({x:X,y:Y}, simultaneous=True).expand() for f in (u,p,h)]
    du,dp,dh=map(deg,vals)
    a,b=deg(X),deg(Y)
    assert (du,dp,dh)==(6*a+4*b,2*a+b,5*a+3*b)
    assert max(dp,dh)<=du-2
    # Behavioral normalization oracle: transported full-space differential identity.
    U,P,H=vals
    J=S.diff(U,x)*S.diff(P,y)-S.diff(U,y)*S.diff(P,x)
    assert S.Poly(3*J+det*(P*H+1),x,y).is_zero
    assert not S.Poly(3*J-det*(P*H+1),x,y).is_zero
    rows.append(dict(name=name,X=str(X),Y=str(Y),coordinate_degrees=[a,b],degrees_u_p_h=[du,dp,dh],cutoff=du-2,jacobian=int(det),constant_rank=3))
# Deliberate incorrect degree mutation is rejected by original identity instance.
assert deg(h)!=deg(u)-1
out=dict(coefficient_field='Q (embedded in C); no denominators except 3',maps=rows,result='All named maps preserve full rank-three constant span; no division needed.')
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
for row in rows: print(row['name'], row['degrees_u_p_h'], 'cutoff',row['cutoff'])
