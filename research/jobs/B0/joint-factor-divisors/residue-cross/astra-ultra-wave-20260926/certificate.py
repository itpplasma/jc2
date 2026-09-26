#!/usr/bin/env python3
"""Exact Q(i)(a) identities; no degree search or source theorem inferred."""
import json
from pathlib import Path
import sympy as s

x,y,a,z,u,v=s.symbols('x y a z u v')
R=s.Rational
checks=[]

def zero(name, expression):
    value=s.factor(s.cancel(expression))
    assert value == 0, (name,value)
    checks.append(name)

def equal(name, left, right):
    zero(name,left-right)

def J(P,Q):
    return s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)

def residue(form,point):
    if point == s.oo:
        return s.simplify(s.residue(-form.subs(u,1/v)/v**2,v,0))
    return s.simplify(s.residue(form,u,point))

def order(function,variable,point):
    if point == s.oo:
        function=function.subs(variable,1/v)
        variable=v
        point=0
    n,d=s.fraction(s.cancel(function))
    def multiplicity(poly):
        k=0
        while s.simplify(poly.subs(variable,point)) == 0:
            poly=s.diff(poly,variable)
            k+=1
        return k
    return multiplicity(n)-multiplicity(d)

# Positive polynomial calibration independently parametrized by z.
P0,Q0=x,y
H0=R(3,5)*x*y
equal('polynomial_positive_J',J(P0,Q0),1)
equal('polynomial_positive_area',s.diff(H0.subs({x:z**2,y:z**3}),z),
      z**2*s.diff(z**3,z))

# A: all factors of ONE localized source; both signed target parameters.
zA=x*x+1
PA=zA**2
QA=zA**3+y/(4*x*zA)
GA=R(3,5)*zA**5+y*(1-3*x*x)/(4*x)
HA=y*(9*x*x-1)/(10*x)
equal('A_J',J(PA,QA),1)
equal('A_factorization',QA**2-PA**3,
      y*(y+8*x*zA**4)/(16*x*x*zA**2))
equal('A_G_dx',s.diff(GA,x),PA*s.diff(QA,x))
equal('A_G_dy',s.diff(GA,y),PA*s.diff(QA,y)-x)
equal('A_H',HA,R(3,5)*PA*QA-GA)
for name,yy,t in [('plus',0,zA),('minus',-8*x*zA**4,-zA)]:
    equal('A_'+name+'_P',PA,t**2)
    equal('A_'+name+'_Q',QA.subs(y,yy),t**3)
    equal('A_'+name+'_area',s.diff(HA.subs(y,yy),x),x*s.diff(yy,x))
    assert order(t-t.subs(x,0),x,0)==2
    for root in [s.I,-s.I]:
        assert order(t,x,root)==1
    assert order(t,x,s.oo)==-2
checks.append('A_all_boundary_indices')
equal('A_deleted_gluing_mismatch',s.cancel(HA.subs(y,-8*x*zA**4)).subs(x,0),R(4,5))

# B0: generic centre with finite-source omissions.
PB=x*x-a
QB=y/(2*x)
FB=R(8,5)*z**5+2*a*z**3
equal('B0_J',J(PB,QB),1)
# Differentiate on x^2=z^2+a using dx/dz=z/x, then reduce.
base_area=x*(2*(z/x)*z**3+6*x*z*z)
equal('B0_area',s.expand(base_area).subs(x*x,z*z+a),s.diff(FB,z))

# Repaired Bm: entire affine carrier for m=1,2 and exact J.
for m in [1,2]:
    Qm=(x**m*y-1)/(2*x**(m+1))
    hm=(x**m*y-1)**2-4*x**(2*m+2)*(x*x-a)**3
    equal('B'+str(m)+'_J',J(PB,Qm),1)
    equal('B'+str(m)+'_factor',Qm**2-PB**3,hm/(4*x**(2*m+2)))
    equal('B'+str(m)+'_no_affine_x0',hm.subs(x,0),1)
    # Polynomial remainder oracle for the normalized carrier.
    sub=s.together(hm.subs(y,2*x*z**3+x**(-m)))
    numerator=s.fraction(sub)[0]
    zero('B'+str(m)+'_normalization',s.rem(numerator,x*x-z*z-a,x))

Q2=(x*x*y-1)/(2*x**3)
H2=R(2,5)*(4*PB+5*a)*Q2+2/x
G2=-(x*x+a)*Q2-2/x
equal('B2_G_dx',s.diff(G2,x),PB*s.diff(Q2,x))
equal('B2_G_dy',s.diff(G2,y),PB*s.diff(Q2,y)-x)
equal('B2_H_canonical',H2,R(3,5)*PB*Q2-G2)
equal('B2_recover_x',2/(H2-R(2,5)*(4*PB+5*a)*Q2),x)
equal('B2_recover_y',2*x*Q2+x**(-2),y)
B=2*y-x*x*y*y+4*x**4*(x*x-a)**3
h2=(x*x*y-1)**2-4*x**6*(x*x-a)**3
equal('B2_inverse_identity',1-x*x*B,h2)
Hlift=(4*x*x+a)*(x*x*y-1)*x*B**2/5+2*x*B
lift_num=s.fraction(s.together(Hlift-H2))[0]
zero('B2_polynomial_lift',s.rem(lift_num,h2,y))

# Complete P1 parameter for a=1, no missing points suppressed.
xx=(u+1/u)/2
zz=(u-1/u)/2
F=FB.subs({a:1,z:zz})
points=[s.I,-s.I,0,s.oo]
names=['finite_missing_i','finite_missing_minus_i','infinity_u0','infinity_uinf']
residues={}
for m in [0,1,2]:
    yy=2*xx*zz**3+(xx**(-m) if m else 0)
    form=s.factor(xx*s.diff(yy,u))
    if m==0:
        equal('B0_complete_area',form,s.diff(F,u))
    if m==1:
        equal('B1_log_area',form,s.diff(F,u)-s.diff(xx,u)/xx)
    if m==2:
        equal('B2_complete_area',form,s.diff(F+2/xx,u))
    residues['B'+str(m)]=[str(residue(form,p)) for p in points]
assert residues['B0']==['0','0','0','0']
assert residues['B1']==['-1','-1','1','1']
assert residues['B2']==['0','0','0','0']
checks.append('complete_unweighted_residues_all_controls')
form=s.factor(xx*s.diff(2*xx*zz**3+xx**(-2),u))
weighted={}
for name,weight,expected in [
    ('1/(z-i)',1/(zz-s.I),[4,0,-2,-2]),
    ('z',zz,[0,0,-2,2])]:
    values=[residue(s.factor(weight*form),p) for p in points]
    assert values == expected, (name,values)
    assert sum(values)==0
    for retained in [1,-1]:
        equal('retained_'+name+'_'+str(retained),residue(weight*form,retained),0)
    weighted[name]=dict(zip(names,[str(q) for q in values]))
checks.append('B2_complete_weighted_residues')
for p in [s.I,-s.I]:
    assert order(zz-zz.subs(u,p),u,p)==2
    assert order(xx,u,p)==1
    assert order(2*xx*zz**3+xx**(-2),u,p)==-2
for p in [0,s.oo]:
    assert order(zz,u,p)==-1
    assert order(xx,u,p)==-1
for p in [1,-1]:
    assert order(zz,u,p)==1
checks.append('B2_all_marks_and_ramification')

# Deliberate mutations rejected by the independent differential oracle.
assert s.simplify(J(PB,(1+x)*Q2)-1) != 0
assert s.factor(form-s.diff(F+2*xx,u)) != 0
checks.extend(['mutated_J_rejected','mutated_primitive_rejected'])
report={'field':'Q(i)(a), a nonzero; residues specialized to a=1',
        'localizations':{'A':'D(x*(x^2+1))','B0,B1,B2':'D(x)'},
        'variables':['x','y','a','z','u','v'],
        'check_count':len(checks),'checks':checks,
        'point_order':names,'unweighted_residues':residues,
        'B2_weighted_residues':weighted,
        'scope':'Exact controls and identities; no polynomial Keller counterexample.'}
Path(__file__).with_name('certificate-output.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'check_count':len(checks),'unweighted':residues,'weighted':weighted},indent=2))
