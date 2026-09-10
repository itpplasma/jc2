"""Exact full-tail scaling, normalized graph, and selected-order accounting."""
import json
import sympy as s

t,b,tau,a,c,lam,mu,d,x,X=s.symbols('t b tau a c lam mu d x X')
C=s.Rational(16,3)*mu-s.Rational(8,9)*lam**2
D=a*a-4*c
tails=s.Matrix([b*(-3*D+8*lam)/16,
               3*D**2/128-3*a*b*b/16-lam*D/8+mu,
               b*(3*a*D-8*lam*a-2*b*b)/32])
branch={a:C/b**2,c:C**2/(4*b**4)-2*lam/3}
assert tails.subs(branch).applyfunc(s.factor)==s.Matrix([0,0,-b**3/16])
assert s.factor(tails.jacobian([a,b,c]).det().subs(branch))==s.Rational(27,1024)*b**5

# Reconstruct tails directly from a finite binomial expansion, all terms kept.
q=s.symbols('q')
pol=1+a*q*q+b*q**3+c*q**4
series=s.series(pol**s.Rational(3,2),q,0,10).removeO()/q**6
series+=lam*s.series(pol**s.Rational(1,2),q,0,6).removeO()/q**2
series+=mu*q*q*s.series(pol**s.Rational(-1,2),q,0,2).removeO()
assert all(s.expand(series).coeff(q,j)==s.expand(tails[j-1]) for j in (1,2,3))

# Scaled graph and all four smooth resolution charts.
assert s.expand((C*d*d)*b*b-C*tau**8).subs(b,tau**4/d)==0
u,v=s.symbols('u v')
chart_vals=[]
for i in range(4):
    bb=u**(i+1)*v**i
    dd=u**(3-i)*v**(4-i)
    assert bb*dd==(u*v)**4
    chart_vals.append(dict(i=i,b=str(bb),d=str(dd),tau='u*v'))

# Fixed original-polynomial descent control, retaining its nonconstant Jacobian.
H=x*s.Symbol('y')**2+2*tau**4*s.Symbol('y')
y=s.Symbol('y')
P=H**2+x*y+tau**4
Q=H**3+s.Rational(3,2)*(x*y+tau**4)*H+s.Rational(3,8)*x
assert s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))==-3*x/8

# The true scaled-tail determinant before and after specialization.
aa,bb,cc=s.symbols('aa bb cc')
DD=aa*aa-4*cc
ll=lam*tau**4*X**2
mm=mu*tau**8*X**4
G=s.Matrix([bb*(-3*DD+8*ll)/16,
            3*DD**2/128-3*aa*bb*bb/16-ll*DD/8+mm,
            bb*(3*aa*DD-8*ll*aa-2*bb*bb)/32+X**5/16])
scaled={aa:C*tau**8*x*x,bb:x**5,
        cc:C*C*tau**16*x**4/4-2*lam*tau**4*x**6/3,X:x**3}
assert G.subs(scaled).applyfunc(s.factor)==s.zeros(3,1)
assert s.factor(G.jacobian([aa,bb,cc]).det().subs(scaled))==s.Rational(27,1024)*x**25

orders=[]
for exponents in ([0,2,4],[0,5,10]):
    trace=lambda k: 3*X**(k//3) if k%3==0 else 0
    gram=s.Matrix(3,3,lambda i,j:trace(exponents[i]+exponents[j]))
    disc=s.Poly(s.factor(gram.det()),X).degree()
    defect=(disc-2)//2
    orders.append(dict(basis_exponents=exponents,discriminant_order=disc,
                       normalization_defect=defect,contact_length=25-disc))
assert [r['contact_length'] for r in orders]==[21,15]
print(json.dumps(dict(full_tail_cover_degree=3,
                     normalized_graph='b*d=tau^4',resolution_charts=chart_vals,
                     special_component_scalar_orders=[0,3,6,9,12],
                     selected_orders=orders,
                     original_polynomial_jacobian='-3*x/8'),indent=2))
