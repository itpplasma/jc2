#!/usr/bin/env python3
"""Exact identities over QQ(a); complete marked valuations specialize a=1."""
from pathlib import Path
import json
import sympy as s
x,y,a,t,u,v,b,c,j=s.symbols('x y a t u v b c j')
checks={}
def eq(name,expression):
    value=s.cancel(expression)
    assert value==0,(name,value)
    checks[name]=True
def test(name,condition):
    assert condition,name
    checks[name]=True
def jac(P,Q):
    return s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)
def order(f,point):
    n,d=map(lambda z:s.Poly(z,t),s.fraction(s.cancel(f)))
    if point==s.oo:return d.degree()-n.degree()
    def mult(poly):
        k=0
        while s.simplify(poly.eval(point))==0:
            poly=poly.diff();k+=1
        return k
    return mult(n)-mult(d)
def differential_order(f,point):
    return order(f,point)-(2 if point==s.oo else 0)
P=x*x-a; B=x*x*y-1; Q=B/(2*x**3)
h=B**2-4*x**6*P**3
eq('repaired_J1',jac(P,Q)-1)
eq('repaired_full_carrier',Q**2-P**3-h/(4*x**6))
eq('no_deleted_finite_carrier_points',h.subs(x,0)-1)
xx=(t+a/t)/2;zz=(t-a/t)/2;yy=2*xx*zz**3+xx**-2
eq('normalization_conic',xx**2-zz**2-a)
eq('normalization_carrier',h.subs({x:xx,y:yy}))
eq('normalization_P',P.subs({x:xx,y:yy})-zz**2)
eq('normalization_Q',Q.subs({x:xx,y:yy})-zz**3)
eta=s.diff(xx,t)/(4*xx**5*zz**3)
eq('full_adjunction_form',eta/(1/(4*xx**6))-s.diff(zz,t)/zz**2)
H=s.Rational(8,5)*zz**5+2*a*zz**3+2/xx
eq('common_primitive',s.diff(H,t)-xx*s.diff(yy,t))
Hamb=s.Rational(2,5)*(4*P+5*a)*Q+2/x
eq('primitive_restricts',Hamb.subs({x:xx,y:yy})-H)
eq('primitive_field_recovers_x',2/(Hamb-s.Rational(2,5)*(4*P+5*a)*Q)-x)
for point,expected,delta in [(0,(-1,-4,-2,-3),0),(s.oo,(-1,-4,-2,-3),0),(s.I,(1,-2,0,0),1),(-s.I,(1,-2,0,0),1),(1,(0,0,2,3),-2),(-1,(0,0,2,3),-2)]:
    fs=[f.subs(a,1) for f in (xx,yy,zz**2,zz**3)]
    test('repaired_orders_'+str(point),tuple(order(f,point) for f in fs)==expected)
    test('repaired_delta_'+str(point),differential_order((s.diff(zz,t)/zz**2).subs(a,1),point)==delta)
for point in [s.I,-s.I]:
    test('finite_ramification_'+str(point),order(zz.subs(a,1)-point,point)==2)
# Common-resolution charts; coefficients are rational functions, not degree guesses.
charts=[('E11',x,v,1/v,(x*x-v)/(2*x**3*v),v,-1),
        ('E21',x,b,1/(x*b),(x-b)/(2*x**3*b),x,-3),
        ('E32',x,c,1/(x*x*c),(1-c)/(2*x**3*c),x,-3)]
volume_expected={'E11':-2,'E21':-1,'E32':-2}
for name,X,V,Y,Qchart,uniformizer,qord in charts:
    eq(name+'_Q_chart',Q.subs(y,Y)-Qchart)
    eq(name+'_J_volume',s.diff(P,x)*s.diff(Qchart,V)-s.diff(Y,V))
    test(name+'_Q_order',order(Qchart.subs(uniformizer,t).subs({x:2,b:3,c:5}),0)==qord)
    test(name+'_volume_order',order(s.diff(Y,V).subs(uniformizer,t).subs({x:2,b:3,c:5}),0)==volume_expected[name])
for k in (1,2,3):
    Y=(1+x**k*c)/x**2;Qc=c/(2*x**(3-k))
    eq('F'+str(k)+'_Q_chart',Q.subs(y,Y)-Qc)
    eq('F'+str(k)+'_volume',s.diff(Y,c)-x**(k-2))
    eq('F'+str(k)+'_J_volume',s.diff(P,x)*s.diff(Qc,c)-x**(k-2))
eq('strict_L_chart_Q',Q.subs({x:1/v,y:u/v})-(u-v**3)/2)
eq('strict_A_Q_pole_coefficient',(x**3*Q).subs(x,0)+s.Rational(1,2))
# Polynomial carrier lifts and normal Jacobian jets: m=1,2,3, exact a=1.
h1=s.expand(h.subs(a,1));B1=B
for m in (1,2,3):
    vm,rem=s.div(1-h1**m,x,x,y,domain=s.QQ)
    eq('lift_polynomial_m'+str(m),rem)
    Qm=B1*vm**3/2
    formula=(1-h1**m)**3-6*m*B1**2*h1**(m-1)*(1-h1**m)**2
    eq('lift_J_formula_m'+str(m),jac(x*x-1,Qm)-formula)
    eq('lift_agrees_m'+str(m),Qm-Q*(1-h1**m)**3)
    if m>1:eq('lift_J_jet_m'+str(m),s.rem(s.expand(formula-1),h1**(m-1),x,y,domain=s.QQ))
    eq('ambient_J_obstruction_m'+str(m),s.cancel(jac(x*x-1,Qm)).subs(x,0))
# Separate two-factor source; no branch is dropped or borrowed by repair.
w=x*x+1;P2=w*w;Q2=w**3+(y-x**-2)/(4*x*w)
fp=x*x*y-1;fm=fp+8*x**3*w**4
eq('two_factor_J1',jac(P2,Q2)-1)
eq('two_factor_complete_factorization',Q2**2-P2**3-fp*fm/(16*x**6*w*w))
for sign,Y in [(1,x**-2),(-1,x**-2-8*x*w**4)]:
    eq('two_factor_Q_'+str(sign),Q2.subs(y,Y)-sign*w**3)
    Z=sign*(t*t+1)
    for point,delta in [(0,1),(s.I,-2),(-s.I,-2),(s.oo,1)]:
        test('two_factor_delta_'+str(sign)+'_'+str(point),differential_order(s.diff(Z,t)/Z**2,point)==delta)
    test('two_factor_both_poles_'+str(sign),(order(Z**2,s.oo),order(Z**3,s.oo))==(-4,-6))
    test('two_factor_genuine_escape_'+str(sign),order(Y.subs(x,t),0)==-2)
for point in (s.I,-s.I):
    test('two_factor_finite_contact_'+str(point),order((fm-fp).subs(x,t),point)==4)
# Independent positive calibration and deliberate failed-J mutation.
eq('polynomial_Keller_calibration',jac(x,y+x*x)-1)
test('mutated_J_rejected',s.cancel(jac(P,Q+x*y)-1)==2*x*x)
output={'status':'PASS','count':len(checks),'checks':checks,'field':'QQ(a), a!=0; valuations and finite jet checks a=1','scope':'Exact localized controls and pole resolution; no polynomial Keller counterexample.'}
Path(__file__).with_name('certificate-output.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({k:output[k] for k in ('status','count','scope')}))
