import sympy as s
import json
U,V,x,y,t,w=s.symbols('U V x y t w')
def ell(r,a): return (1-a*V)*U**2-r*U*V**3-V**5
Cinf=(U**2-V**5)**2-U*V**11
def local_i(f,g):
    R=s.Poly(s.resultant(f,g,U),V)
    assert not R.is_zero
    return min(k[0] for k,c in R.terms())
intersections={
 'simple_same_chart':local_i(ell(0,1),ell(0,2)),
 'simple_other_chart':local_i(ell(0,1),ell(1,2)),
 'cusp_same_chart':local_i(Cinf,ell(0,1)),
 'cusp_other_chart':local_i(Cinf,ell(1,2)),
 'mutated_coincident_cusp_direction':local_i(Cinf,ell(0,0)),
}
assert intersections == dict(simple_same_chart=12,simple_other_chart=11,cusp_same_chart=24,cusp_other_chart=22,mutated_coincident_cusp_direction=27)
D=x**3*y**2
T=x*y
C=x**2*(D-1)**2-y
A0=(D-1)**2+T**4/s.Integer(8)
A1=(D-1-T)**4+s.Rational(119,56)*T**4*(D-1-T)**2+s.Rational(8,7)*T**8
F=-s.Rational(7,2)*(x**4+1)*C*A0*A1
f=s.Poly(F,x,y)
assert f.total_degree()==46
# Exact derivative gcd is an independent squarefreeness oracle.
g=s.gcd(f,s.Poly(s.diff(f.as_expr(),x),x,y))
g=s.gcd(g,s.Poly(s.diff(f.as_expr(),y),x,y))
assert g.total_degree()==0
boundary=[]
for r in (0,1):
    d=1+r*t+t**2*w
    sub={x:d/t**2,y:t**3/d}
    # Factorwise expansions avoid expanding the degree-46 polynomial.
    val=s.prod(s.cancel(a.subs(sub,simultaneous=True)) for a in (x**4+1,C,A0,A1))*(-s.Rational(7,2))
    b=s.cancel(val).subs(t,0)
    expected= -s.Rational(7,16)*w**2*(8*w**2+1) if r==0 else -(56*w**4+119*w**2+64)/16
    assert s.simplify(b-expected)==0
    boundary.append(str(s.factor(b)))
# Exact cusp chart equation; units removed.
d=1+t**2*w
c=s.cancel(C.subs({x:d/t**2,y:t**3/d},simultaneous=True))
assert s.cancel(d*c-(d**3*w**2-t**3))==0
# Full forced set: two simple M0, four simple M1, one cusp M0.
marks=[(0,1,2)]*2+[(1,1,2)]*4+[(0,2,17)]
conductors=[]
for j,(r,m,delta) in enumerate(marks):
    c=2*delta+sum((12 if r==rr else 11)*m*mm for k,(rr,mm,dd) in enumerate(marks) if k!=j)
    assert c==86*m-2
    conductors.append(c)
assert sum(conductors)//2==337
# The control's vertical-line cofactor has degree 16 on every x^4=-1 line.
cofactor=C*A0*A1
lc=s.Poly(cofactor,y).LC()
assert s.Poly(cofactor,y).degree()==16
assert s.gcd(s.Poly(lc,x),s.Poly(x**4+1,x)).degree()==0
# Positive oracle for the on-line claim (global J is deliberately not claimed).
P=x**2-y
Q=x**3+x-s.Rational(3,2)*x*y
G=Q**2-P*(P+1)**2
J=s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)
assert J.subs(y,0)==1
assert s.expand(G).subs(y,0)==0
assert s.diff(G,y).subs(y,0).expand()==x**2+1
# Mutating the normal derivative loses constant on-line J and gives cubic K.
Qmut=Q+y
Jmut=s.diff(P,x)*s.diff(Qmut,y)-s.diff(P,y)*s.diff(Qmut,x)
Gmut=Qmut**2-P*(P+1)**2
assert s.expand(Jmut.subs(y,0))==1+2*x
assert s.Poly(s.diff(Gmut,y).subs(y,0),x).degree()==3
out={'scope':'Exact local-model and scalar-source control only; no Keller pair',
     'intersection_orders':intersections,'forced_conductors':conductors,
     'forced_delta':337,'control_degree':46,'squarefree_gcd':str(g.as_expr()),
     'boundary_restrictions':boundary,'cusp_equation':'(1+t^2*w)^3*w^2-t^3',
     'control_terms':len(f.terms()),
     'vertical_line_cofactor_degree':16,
     'positive_on_line_J':'1', 'positive_on_line_cofactor':'x^2+1',
     'mutated_on_line_J':'1+2*x','mutated_cofactor_degree':3}
print(json.dumps(out,indent=2))
