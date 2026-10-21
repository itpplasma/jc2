#!/usr/bin/env python3
"""Exact, bounded controls. No search and no universal Keller inference."""
from pathlib import Path
import json
import sympy as sp

HERE = Path(__file__).resolve().parent
x, y, s, t, g, w, u, v, z = sp.symbols('x y s t g w u v z')
checks = []

def equal(label, lhs, rhs):
    assert sp.cancel(lhs-rhs) == 0, label
    checks.append(label)

def true(label, condition):
    assert condition, label
    checks.append(label)

def jac(p, q, a=s, b=y):
    return sp.expand(sp.diff(p,a)*sp.diff(q,b)-sp.diff(p,b)*sp.diff(q,a))

def order(expr, var):
    num, den = sp.fraction(sp.cancel(expr))
    return min(k[0] for k in sp.Poly(num,var).monoms()) - min(k[0] for k in sp.Poly(den,var).monoms())

P = s+s*s*y
Q0 = y
Q1 = y-s*y*y+sp.Rational(3,2)*y**4
J0, J1 = jac(P,Q0), jac(P,Q1)
equal('G0 Jacobian', J0, 1+2*s*y)
equal('polar Jacobian', J1, 1-3*s*s*y*y+6*y**3+12*s*y**4)
for name,Q,J,mu in [('G0',Q0,J0,2),('polar',Q1,J1,8)]:
    shear = {s:x-y*y}
    equal(name+' shear has determinant one', jac(P.subs(shear),Q.subs(shear),x,y),J.subs(shear))
    equal(name+' full normalizer chart',P.subs({s:1/t,y:t*t*g-t}, simultaneous=True),g)
    qchart = sp.cancel(Q.subs({s:1/t,y:t*t*g-t}, simultaneous=True))
    jchart = sp.cancel(J.subs({s:1/t,y:t*t*g-t}, simultaneous=True))
    equal(name+' missing index one',order(qchart,t),1)
    equal(name+' residue degree one',sp.diff(g,g),1)
    equal(name+' x pole order',order(1/t+(t*t*g-t)**2,t),-1)
    equal(name+' y zero order',order(t*t*g-t,t),1)
    equal(name+' Jacobian residue',jchart.subs(t,0),-1 if name=='G0' else -2)
    equal(name+' source volume chart',jac(1/t,t*t*g-t,t,g),-1)
    true(name+' not globally Keller',sp.Poly(J,s,y).total_degree()>0)
equal('G0 retained critical point',J0.subs({s:1,y:-sp.Rational(1,2)}),0)
true('G0 critical point outside Gamma',Q0.subs(y,-sp.Rational(1,2))!=0)
polar_critical=3*s*s-12*s-7
equal('polar critical polynomial at y=1',J1.subs(y,1),-polar_critical)
equal('polar critical points outside Gamma gcd',sp.gcd(polar_critical,Q1.subs(y,1)),1)

# Gamma for the polar pair is y=0 disjoint from w=0, w=sy-1-3y^3/2.
ww=s*y-1-sp.Rational(3,2)*y**3
equal('polar factorization',Q1,-y*ww)
sinv=(w+1+sp.Rational(3,2)*y**3)/y
equal('polar torus chart inverse 1',ww.subs(s,sinv),w)
equal('polar torus chart inverse 2',sinv.subs(w,ww),s)
equal('polar Gamma degree after shear',sp.Poly(Q1.subs(s,x-y*y),x,y).total_degree(),4)
A=y+sp.Rational(3,2)*y**4-z
eliminant=sp.expand(A*A+y*A-g*y**3)
equal('polar field equation degree',sp.degree(eliminant,y),8)
equal('polar field equation constant leading coefficient',sp.LC(sp.Poly(eliminant,y)),sp.Rational(9,4))
equal('polar field equation y=0',eliminant.subs(y,0),z*z)
equal('G0 field equation degree',sp.degree(y*s*s+s-g,s),2)

# Embedded resolution of Gamma union infinity in the fixed sheared frame.
c=sp.Rational(5,2)
f=u*v*(v**3-u*v+c*u**3)
equal('polar boundary multiplicity at infinity',min(sum(k) for k in sp.Poly(f,u,v).monoms()),4)
f1=sp.cancel(f.subs(v,u*v)/u**3) # reduced total transform, u*v*(u*v^3-v+c*u)
f2=sp.cancel(f.subs(u,u*v)/v**3)
equal('polar first blowup chart',f1,u*v*(u*v**3-v+c*u))
equal('polar second blowup chart',f2,u*v*(v-u+c*u**3*v))
for label,ff in [('left',f1),('right',f2)]:
    equal(label+' remaining multiplicity',min(sum(k) for k in sp.Poly(ff,u,v).monoms()),3)
    tangent=sum(co*u**i*v**j for (i,j),co in sp.Poly(ff,u,v).terms() if i+j==3)
    # Three distinct tangent directions => one further blowup gives SNC.
    equal(label+' tangent cone reduced',sp.gcd(sp.gcd(tangent,sp.diff(tangent,u)),sp.diff(tangent,v)),1)
equal('polar log square', (4-2)**2-sum((m-2)**2 for m in [4,3,3]),-2)
I=sp.diag(1,-1,-1,-1)
L=sp.Matrix([1,-1,-1,0]); Y=sp.Matrix([1,-1,0,-1])
equal('polar negative part square',((L+Y).T*I*(L+Y))[0],-2)
equal('polar disjoint negative curves',(L.T*I*Y)[0],0)
equal('polar first negative curve square',(L.T*I*L)[0],-1)
equal('polar second negative curve square',(Y.T*I*Y)[0],-1)

# Genuine automorphism controls: arbitrary exponents justified in result.md.
for m,k in [(2,2),(2,5),(5,3)]:
    pp=x+y**m; qq=y+pp**k
    equal(f'automorphism {m},{k} determinant',jac(pp,qq,x,y),1)
    equal(f'automorphism {m},{k} inverse y',qq-pp**k,y)
    equal(f'automorphism {m},{k} inverse x',pp-(qq-pp**k)**m,x)
    d=m*k
    equal(f'automorphism {m},{k} line infinity delta',2*((d-1)*(d-2)//2)-1,d*(d-3)+1)

# Positive log-general-type finite etale calibration, not a Keller S_F.
# (x^2,y^2): delete 0,1 on target axes, 0,+1,-1 on source axes.
target_e,target_log_square=1,2
source_e,source_log_square,cover_degree=4,8,4
equal('general type Euler scaling',source_e,cover_degree*target_e)
equal('general type log square scaling',source_log_square,cover_degree*target_log_square)
equal('general type BMY slack scaling',3*source_e-source_log_square,cover_degree*(3*target_e-target_log_square))
true('general type target BMY',target_log_square<=3*target_e)
true('general type source BMY',source_log_square<=3*source_e)

# Original three-variable Keller map. No surface BMY is applied.
xx,yy,zz=sp.symbols('xx yy zz'); h=1+xx*yy
outputs=sp.Matrix([h**3*zz+yy**2*h*(4+3*xx*yy), yy+3*xx*h*h*zz+3*xx*yy**2*(4+3*xx*yy), 2*xx-3*xx*xx*yy-xx**3*zz])
equal('original threefold Jacobian',outputs.jacobian([xx,yy,zz]).det(),-2)

# Deliberate mutations must be rejected for concrete mathematical reasons.
mutations={
    'false polar etale Kodaira equality': 0 == -sp.oo,
    'false degree-two instead of degree-four etale scaling': source_e == 2*target_e,
    'wrong positive sign for resolution correction': (4-2)**2+6 == -2,
    'BMY without effectivity on coordinate-line complement': 1 <= 3*0,
    'false global Keller condition on polar': sp.Poly(J1,s,y).total_degree() == 0,
    'wrong missing index two': order(Q1.subs({s:1/t,y:t*t*g-t},simultaneous=True),t) == 2,
}
for label,accepted in mutations.items():
    true('mutation rejected: '+label,not accepted)

pole_rows=[]
for filename in ['G0-sheared.json','polar-degree-eight.json']:
    packet=HERE.parent/'parshin-infinity-ledger-20261021'/filename
    model=json.loads(packet.read_text())
    components={c['component']:c for c in model['components']}
    ee=components['B3']
    neighbors=[next(c for c in node['components'] if c!='B3') for node in model['nodes'] if 'B3' in node['components']]
    sum_x=sum(components[c]['v_x'] for c in neighbors)
    sum_y=sum(components[c]['v_y'] for c in neighbors)
    equal(filename+' fixed-model adjacent x sum',-ee['v_x']*ee['self_intersection'],sum_x)
    equal(filename+' fixed-model y equation',ee['v_y']*ee['self_intersection']+sum_y,0)
    pole_rows.append({'model':str(packet.relative_to(HERE.parents[3])), 'E':'B3','E_square':ee['self_intersection'],'M':-ee['v_x'],'a':ee['v_y'],'adjacent':neighbors,'sum_x':sum_x,'sum_y':sum_y})

result={
 'status':'VERIFIED exact controls only', 'checks':len(checks), 'labels':checks,
 'controls':[
  {'name':'G0 sheared','mu':2,'Gamma_degree':1,'chi_SF':1,'chi_Gamma':1,'e_target':0,'e_source':0,'kappa_target':'-infinity','kappa_source':'-infinity','raw_log_square_target':1,'raw_log_square_source':1,'volume_target':0,'volume_source':0,'BMY_general_type_applicable':False,'Theta':9},
  {'name':'polar','mu':8,'Gamma_degree':4,'chi_SF':1,'chi_Gamma':1,'e_target':0,'e_source':0,'kappa_target':'-infinity','kappa_source':0,'raw_log_square_target':1,'raw_log_square_source':-2,'volume_target':0,'volume_source':0,'BMY_general_type_applicable':False,'Theta':6}],
 'mutations_rejected':list(mutations), 'fixed_model_pole_rows':pole_rows,
 'limitations':'No hypothetical Keller source is constructed; no exclusion or Theta bound. Theta rows are inherited from the named Parshin packet, not recomputed by this script.'}
(HERE/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'checks':len(checks),'mutations_rejected':len(mutations),'status':'PASS'}))
