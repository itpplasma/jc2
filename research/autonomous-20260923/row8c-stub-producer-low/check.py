import sympy as s
# The tree adjunction oracle is independent of the explicit chart differential.
a,b,c=s.symbols("a b c")
x=a**-3/b; y=a**5*b**2
jac=s.factor(s.det(s.Matrix([[s.diff(x,a),s.diff(x,b)],[s.diff(y,a),s.diff(y,b)]])))
assert jac==-a
xm=x.subs(b,1+a*c); ym=y.subs(b,1+a*c)
jm=s.factor(s.det(s.Matrix([[s.diff(xm,a),s.diff(xm,c)],[s.diff(ym,a),s.diff(ym,c)]])))
assert jm==-a**2
assert s.factor((x**2*y*(x**5*y**3-1)).subs(b,1+a*c))==c
names=["L","A","B","D0","E","C","M"]
weights=[0,-2,-3,-2,-2,-3,-1]
Q=s.diag(*weights)
for i,j in [(0,1),(1,2),(2,3),(3,4),(4,5),(4,6)]: Q[i,j]=Q[j,i]=1
assert Q.det()==1
k=Q.inv()*s.Matrix([-2-w for w in weights])
assert k[4]==1 and k[6]==2
# Exact inertia via rational symmetric congruence; all leading minors nonzero
# after using the diagonal order A,L,B,D0,C,E,M.
perm=[1,0,2,3,5,4,6]
R=Q.extract(perm,perm)
mins=[s.Integer(1)]+[R[:i,:i].det() for i in range(1,8)]
pivots=[mins[i+1]/mins[i] for i in range(7)]
assert all(p!=0 for p in pivots)
assert sum(bool(p>0) for p in pivots)==1 and sum(bool(p<0) for p in pivots)==6
print("PASS: two chart Jacobians; G=c; independent tree determinant, adjunction and exact inertia.")
print("kappa:",dict(zip(names,map(str,k))))
