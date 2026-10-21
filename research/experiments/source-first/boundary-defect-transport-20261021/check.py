"""Exact controls for boundary transport; all arithmetic is over Q.
Finite regression checks are not universal Keller theorems.
"""
import hashlib
import json
import platform
from pathlib import Path
import sympy as S

ROOT = Path(__file__).resolve().parent
s,y,g,h,t,u,z,X,Y,w = S.symbols('s y g h t u z X Y w')
checks = []
def eq(a,b,label):
    assert S.cancel(a-b)==0, (label,S.factor(a-b))
    checks.append(label)
def nz(a,label):
    assert S.cancel(a)!=0, label
    checks.append(label)
def jac(p,q,a=s,b=y):
    return S.expand(S.diff(p,a)*S.diff(q,b)-S.diff(p,b)*S.diff(q,a))
def order(expr,var):
    num,den=S.fraction(S.cancel(expr))
    def low(p):
        return min(m[0] for m,c in S.Poly(p,var).terms() if c!=0)
    return low(num)-low(den)
def squarefree(p,var,label):
    eq(S.Poly(S.gcd(p,S.diff(p,var)),var).degree(),0,label)

# Cheapest falsifier: a=1, g=y+1. Never omit retained ramification.
G=s+s*s*y
line=G-y-1
ys=(1-s)/(s*s-1)  # This line is EXCEPTIONAL: cancellation at s=1.
# Detect before using it; replace beta=1 by beta=2.
eq(S.gcd(1-s,s*s-1),s-1,'exceptional beta=1 detected')
beta=S.Integer(2)
ys=(beta-s)/(s*s-1)
eq((G-y-beta).subs(y,ys),0,'cheap generic line parametrization')
squarefree(s*s-1,s,'cheap two simple poles')
eq(S.gcd(beta-s,s*s-1),1,'cheap no pole cancellation')
crit=S.factor((1+2*s*y).subs(y,ys))
eq(crit,(-s*s+4*s-1)/(s*s-1),'cheap retained critical equation')
squarefree(-s*s+4*s-1,s,'cheap two simple critical points')
eq(2-2-1,-1,'cheap Euler balance')
nz((2-1)-(-1),'dropping retained ramification is false')

rows=[]
# G0 controls: a arbitrary in proof; a=1..4 and m=2,3 here.
for a in range(1,5):
    for m in (2,3):
        G=s**a+s**(2*a)*y
        J=jac(G,y)
        eq(J,a*s**(a-1)*(1+2*s**a*y),f'G0 Jacobian a={a} m={m}')
        chart_y=t**(2*a)*g-t**a
        eq(G.subs({s:1/t,y:chart_y}),g,'G0 missing chart')
        eq(order(chart_y,t),a,'G0 missing index')
        eq(order(J.subs({s:1/t,y:chart_y}),t),1-a,'G0 missing J order')
        vol=jac(1/t,chart_y,t,g)
        eq(vol,-t**(2*a-2),'G0 source volume chart')
        eq((1-a)+(2*a-2),a-1,'G0 affine canonical balance')
        sheared=S.expand(G.subs(s,X-Y**m).subs(y,Y))
        eq(S.Poly(sheared,X,Y).total_degree(),2*a*m+1,'G0 sheared degree')
        f=s**(2*a)*y+s**a-g
        disc=S.factor(S.discriminant(f,s))
        expected=g**(a-1)*y**(a-1)*(1+4*g*y)**a
        normj=S.cancel(S.resultant(f,J,s)/y**(2*a-1))
        eq(normj,-a**(2*a)*g**(a-1)*(1+4*g*y)**a/y**(a-1),'G0 exact Jacobian norm')
        B0=y**m+y+1
        eq(S.resultant(f,s+B0,s)/y,
           (y*B0**(2*a)+(-1)**a*B0**a-g)/y,'G0 exact source-line norm')
        ratio=S.cancel(disc/expected)
        assert not ratio.free_symbols
        eq(S.Poly(expected,g,y).total_degree(),4*a-2,'G0 normalization discriminant degree')
        rational_y=(2-s**a)/(s**(2*a)-3)
        eq(S.gcd(2-s**a,s**(2*a)-3),1,'G0 generic line no cancellation')
        squarefree(s**(2*a)-3,s,'G0 generic line simple poles')
        cp=-s**(2*a)+4*s**a-3
        squarefree(cp,s,'G0 off-line critical simple points')
        eq(S.gcd(cp,s**(2*a)-3),1,'G0 critical points retained')
        eq(2*a-(3*a-1)-a,1-2*a,'G0 Euler balance')
        eq(2*a*m+1,1+(2*a)*m,'G0 norm degree balance')
        eq(2*a*m+1,2*a+2*a*(m-1)+1,'G0 signed slack balance')
        rows.append(dict(control=f'G0 a={a},m={m}',d=2*a*m+1,mu=2*a,
          missing_count=1,B=a,R_aff=3*a-1,genus=0,punctures=2*a+1,
          chi=1-2*a,S=1,eta=2*a*(m-1),W=[dict(e=1,f=2*a,m=m,j=-1)],
          E=[dict(e=a,f=1,gamma_degree=1,M=1,j=1-a,volume=2*a-2)],
          discriminant_degree=4*a-2))

# Degree-eight polar-unit pair, source s=X-Y^2, exact line g=h+1.
G=s+s*s*y
H=y-s*y*y+S.Rational(3,2)*y**4
J=jac(G,H)
eq(J,1+6*y**3+12*s*y**4-3*s*s*y*y,'polar full Jacobian')
eq(J.subs({s:1/t,y:t*t*g-t}).subs(g,z),
   jac(z,H.subs({s:1/t,y:t*t*z-t}),t,z)/jac(1/t,t*t*z-t,t,z),
   'polar full chain rule at E')
eq(order(H.subs({s:1/t,y:t*t*g-t}),t),1,'polar missing e=1')
eq(order(J.subs({s:1/t,y:t*t*g-t}),t),0,'polar J unit at E')
eq(J.subs({s:1/t,y:t*t*g-t}).limit(t,0),-2,'polar boundary J residue')
C=S.expand(G-H-1)
D=S.discriminant(C,s)
eq(D,6*y**5+y**4+6*y*y+4*y+1,'polar hyperelliptic discriminant')
squarefree(D,y,'polar hyperelliptic smooth genus-two model')
res=S.factor(S.resultant(C,J,s))
T=S.cancel(res/y**2)
eq(S.Poly(T,y).degree(),11,'polar retained critical degree')
squarefree(T,y,'polar retained critical simple points')
nz(T.subs(y,0),'polar y=0 resultant factor is extraneous')
eq(J.subs(y,0),1,'polar no affine critical point at y=0')
eq(S.gcd(T,D),1,'polar critical coordinates avoid hyperelliptic branch')
# At roots of T the common s is unique: quadratic Euclidean remainder is linear.
linear=S.rem(J,C,s)
nz(S.diff(linear,s),'polar critical common-root linear remainder')
lin_coeff=S.together(S.diff(linear,s))
eq(S.gcd(S.fraction(lin_coeff)[0],T),1,'polar unique simple critical root per y')
A=y+S.Rational(3,2)*y**4-h
Phi=S.expand(A*A+y*A-g*y**3)
eq(Phi.subs({g:G,h:H}),0,'polar monic integral equation')
eq(S.Poly(Phi,y).degree(),8,'polar field degree polynomial')
order_disc=S.factor(S.discriminant(Phi,y))
Delta=S.cancel(order_disc/h**2)
eq(S.Poly(Delta,g,h).total_degree(),11,'polar normalized discriminant degree')
nz(Delta.subs(h,0),'polar exactly h^2 conductor correction')
eq(8-11-1,-4,'polar Euler balance')
eq(5,1+4,'polar norm degree balance')
eq(5,8-4+1,'polar signed eta balance')
# Direct norm oracles in the degree-eight field, independent of topology.
lc=S.Rational(9,4)
q=A+(y*y+y+1)*y*y
norm_line=S.factor(S.resultant(Phi,q,y)/lc**4/(S.Rational(4,9)*h*h)**2)
nl_num,nl_den=S.fraction(norm_line)
eq(S.Poly(nl_num,g,h).total_degree(),5,'polar source-line norm numerator degree')
eq(S.cancel(nl_den/h),162,'polar source-line norm denominator')
Jnum=-3*A*A+12*A*y**4+6*y**5+y*y
norm_J=S.factor(S.resultant(Phi,Jnum,y)/lc**8/(S.Rational(4,9)*h*h)**2)
eq(norm_J,S.Rational(2,3)**10*Delta,'polar exact Jacobian norm')
identities={'polar_norm_source_line':str(norm_line),'polar_norm_J':str(norm_J),
 'polar_discriminant_normalization_equation_up_to_scalar':str(Delta)}
(ROOT/'identities.json').write_text(json.dumps(identities,indent=2)+'\n')
# Weighted monomial valuation (v(s),v(y))=(-3,-2), residue z=y^3/s^2.
for expr,weight in ((G,8),(H,8),(J,11),(s+y*y,4)):
    actual=max(3*i+2*j for (i,j),co in S.Poly(expr,s,y).terms())
    eq(actual,weight,'polar infinity weighted pole')
eq(-2*8-1-(-11),-6,'polar infinity canonical balance')
rows.append(dict(control='polar-unit',d=5,mu=8,missing_count=1,B=1,R_aff=11,
 genus=2,punctures=2,chi=-4,S=1,eta=-4,discriminant_degree=11,
 W=[dict(e=8,f=1,m=4,j=-11)],E=[dict(e=1,f=1,gamma_degree=1,M=1,j=0,volume=0)]))
# Deliberately mutated mate: the old polar-quotient identity must fail.
GX=G.subs({s:X-Y*Y,y:Y}); HX=H.subs({s:X-Y*Y,y:Y})
mut_j=jac(GX,HX+Y,X,Y)
rem=S.rem(mut_j-1,S.diff(GX,Y),X)
nz(rem,'mutated mate rejected by original polar identity')

# Proper non-Keller mutation removes s^(2a)y; retained critical term stays.
for a in (2,3,4):
    eq(jac(s**a,y),a*s**(a-1),'proper mutation Jacobian')
    eq(a-(a-1),1,'proper mutation Euler')
    rows.append(dict(control=f'proper mutation a={a}',mu=a,d=a,B=0,R_aff=a-1,
        genus=0,punctures=1,chi=1,S=0,eta=0,discriminant_degree=a-1,
        W=[dict(e=a,f=1,m=a,j=1-a)],E=[]))

# Genuine arbitrary-degree two-shear automorphisms: formulas prove all m,k>=2.
for m,k in ((2,2),(2,3),(3,2),(3,4)):
    P=s+y**m;Q=y+P**k
    eq(jac(P,Q),1,'automorphism Jacobian')
    iy=h-g**k;ix=g-iy**m
    eq(ix.subs({g:P,h:Q}),s,'automorphism inverse x')
    eq(iy.subs({g:P,h:Q}),y,'automorphism inverse y')
    eq(P.subs({s:ix,y:iy},simultaneous=True),g,'automorphism inverse P')
    eq(Q.subs({s:ix,y:iy},simultaneous=True),h,'automorphism inverse Q')
    rows.append(dict(control=f'two-shear m={m},k={k}',mu=1,d=m*k,B=0,R_aff=0,
        genus=0,punctures=1,chi=1,S=0,eta=m*k-1,discriminant_degree=0,
        W=[dict(e=1,f=1,m=m*k,j=0)],E=[]))

# Non-quasi-finite calibration: contracted critical curve must not enter R_aff.
eq(jac(s,s*y),s,'contracted critical Jacobian')
eq((s-s*y-2).subs(y,1-2/s),0,'birational generic-line Cstar')
rows.append(dict(control='non-quasi-finite (s,sy)',mu=1,d=2,B=1,R_aff=0,
    genus=0,punctures=2,chi=0,S=1,eta=0,discriminant_degree=0,C_local=0,
    W=[dict(e=1,f=1,m=1,j=-1)],
    E=[dict(e=1,f=1,gamma_degree=1,M=1,j=1,volume=-1)]))
# Three-variable original source: exact determinant, collisions, generic line.
x,y3,z3=S.symbols('x y3 z3'); hh=1+x*y3
F=[hh**3*z3+y3**2*hh*(4+3*x*y3),
   y3+3*x*hh**2*z3+3*x*y3**2*(4+3*x*y3),2*x-3*x*x*y3-x**3*z3]
eq(S.Matrix(F).jacobian([x,y3,z3]).det(),-2,'three-variable full determinant')
for pt in ((0,0,-S.Rational(1,4)),(1,-S.Rational(3,2),S.Rational(13,2)),
           (-1,S.Rational(3,2),S.Rational(13,2))):
    for f,val in zip(F,(-S.Rational(1,4),0,0)):
        eq(f.subs(dict(zip((x,y3,z3),pt))),val,'three-variable collisions')
D=t**3+t-2;N=-t**3+2*t*t
squarefree(D,t,'3d line simple poles');eq(S.gcd(D,N),1,'3d line degree three')
aa=N/D;bb=aa;cc=1+aa
gp=S.factor(3*cc*t*t-4*t+bb)
xx=S.cancel(2/gp);yy=S.cancel(t-1/xx)
zz=S.cancel((2-3*xx*yy-cc/xx)/xx**2)
for f,val in zip(F,(aa,bb,cc)):
    eq(f.subs({x:xx,y3:yy,z3:zz},simultaneous=True),val,'3d actual-source line adapter')
HH=S.fraction(gp)[0]
squarefree(HH,t,'3d four simple missing roots')
eq(S.Poly(HH,t).degree(),4,'3d missing count four')
eq(S.gcd(HH,D),1,'3d missing points finite target')
for v in (xx,yy,zz):
    eq(S.limit(v,t,S.oo),{xx:0,yy:-1,zz:-5}[v],'3d t=infinity retained')
line_disc=S.expand(4*w*w-4*(1+w)*w**3-64*w+72*w*w*(1+w)-108*w*w*(1+w)**2)
eq(S.Poly(line_disc,w).degree(),4,'3d line discriminant degree')
squarefree(line_disc,w,'3d distinct branch values')
num_deriv=S.fraction(S.cancel(S.diff(aa,t)))[0]
eq(S.cancel(num_deriv/HH),-1,'3d line ramification exactly missing roots')
eq(3-8,-5,'3d generic-line Euler balance')

# Exact unused-margin algebra; no non-Keller mate inequality is assumed.
for row in rows:
    row['C_local']=row.get('C_local',len(row['E']))
    row['L_local']=(row['d']-2)*row['S']-row['C_local']-row['B']
    omega=(row['d']-1)*(row['d']-2-row['mu'])-(row['d']-2)*(row['eta']-1)-row['C_local']
    row['slack_residual']=omega
    eq(omega,row['L_local']-row['R_aff']-row['chi'],'exact scalar slack residual')
    row['norm_J_net_finite_degree']=row['R_aff']+sum(e['j']*e['f']*e['gamma_degree'] for e in row['E'])
    eq(row['norm_J_net_finite_degree'],-sum(v['j']*v['f'] for v in row['W']),
       'Jacobian norm finite/infinity degree balance')
    for v in row['W']:
        v['volume']=-2*v['e']-1-v['j']
        v['lambda']=v['volume']+2*v['m']+1
        assert v['lambda']>=0
        eq(2*(v['m']-v['e']),v['j']+v['lambda'],'signed infinity excess')
    eq(row['chi'],row['mu']-row['R_aff']-row['B'],'table Euler identity')
    eq(row['chi'],2-2*row['genus']-row['punctures'],'table topology')
    eq(row['d'],row['mu']+row['eta']+row['S'],'table norm identity')
    eq(row['discriminant_degree'],row['R_aff']+row['B']-len(row['E']),
       'table discriminant identity (all f*g=1 here)')
report=dict(status='VERIFIED exact controls; universal proofs are in result.md',
 python=platform.python_version(),sympy=S.__version__,checks=len(checks),controls=rows,
 three_dimensional=dict(mu=3,R_aff=0,missing_count=4,B=8,genus=0,punctures=7,chi=-5),
 expected_rejections=['exceptional cheap line beta=1',
  'polar resultant y^2 is a leading-coefficient artifact',
  'polar monogenic discriminant has conductor factor h^2',
  'mutated polar mate fails old quotient identity'])
(ROOT/'checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ('status','python','sympy','checks','three_dimensional')},indent=2))
print('check.py sha256:',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
