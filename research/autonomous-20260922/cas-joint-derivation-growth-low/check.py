import sympy as s, json, hashlib
x,y,z,A,B,t=s.symbols('x y z A B t')
def degree(f,vs):
 return -1 if f==0 else int(s.Poly(f,*vs).total_degree())
def rank(fs):
 ps=[s.Poly(f,A,B) for f in fs if f!=0]; mons=sorted(set().union(*(set(p.monoms()) for p in ps)))
 return s.polys.matrices.DomainMatrix.from_Matrix(s.Matrix([[p.coeff_monomial(m) for m in mons] for p in ps])).rank()
out=[]
for n,m in [(2,3),(3,4),(7,5)]:
 P=x+y**n; Q=y+P**m
 X=A-(B-A**m)**n; Y=B-A**m
 # Independent explicit inverse and direct inverse-Jacobian vector fields.
 assert s.expand(X.subs({A:P,B:Q}, simultaneous=True)-x)==0
 assert s.expand(Y.subs({A:P,B:Q}, simultaneous=True)-y)==0
 da=(1+n*m*y**(n-1)*P**(m-1),-m*P**(m-1)); db=(-n*y**(n-1),s.Integer(1))
 assert s.expand(s.diff(P,x)*da[0]+s.diff(P,y)*da[1]-1)==0
 assert s.expand(s.diff(Q,x)*da[0]+s.diff(Q,y)*da[1])==0
 degs=[]; f=x
 for k in range(n*m+2):
  # Evaluate oracle in two stages to avoid expansion before its exact cancellations.
  oracle=s.expand(s.diff(X,A,k).subs(B,y+A**m)).subs(A,P).expand()
  assert s.expand(f-oracle)==0
  degs.append(degree(f,(x,y)))
  f=s.Poly(s.diff(f,x)*da[0]+s.diff(f,y)*da[1],x,y).as_expr().expand()
 mixed=[s.diff(X,A,i,B,j) for j in range(n+1) for i in range(m*(n-j)+1)]
 item={'n':n,'m':m,'forward_degrees':[n,n*m],'Da_x_degrees':degs,'mixed_x_rank':rank(mixed)}
 if n<7:
  U=s.expand(X**2+X*Y+3*Y**2+X+Y)
  item['generic_u_target_degree']=degree(U,(A,B))
  item['generic_u_Da_nilpotence_index']=s.degree(U,A)+1
 out.append(item)
h=1+x*y
a=h**3*z+y**2*h*(4+3*x*y); b=y+3*x*h**2*z+3*x*y**2*(4+3*x*y); c=2*x-3*x**2*y-x**3*z
J=s.Matrix([a,b,c]).jacobian([x,y,z]); assert s.expand(J.det())==-2
v=J.adjugate()[:,0]/(-2)
curve={x:t,y:-s.Rational(3,2)/t,z:s.Rational(13,2)/t**2}
assert [s.simplify(e.subs(curve)) for e in v]==[2*t**3,3*t,-26]
f=x; degrees=[]
for k in range(5):
 assert s.simplify(f.subs(curve)-2**k*s.factorial2(2*k-1)*t**(2*k+1))==0
 degrees.append(degree(f,(x,y,z)))
 f=s.Poly(sum(s.diff(f,q)*v[j] for j,q in enumerate([x,y,z])),x,y,z).as_expr().expand()
# Deliberately mutated sign must fail target normalization.
assert s.expand(s.diff(P,x)*da[0]-s.diff(P,y)*da[1]-1)!=0
print(json.dumps({'plane':out,'C3_Da_x_degrees':degrees,'C3_curve_rank_through_order_4':5},indent=2,default=int))
