import itertools
import json
import sympy as s

x,X,w,a,b,c=s.symbols('x X w a b c')
D=a*a-4*c
G=s.Matrix([-3*b*D/16,3*D**2/128-3*a*b*b/16-3*X**4/8,
            b*(3*a*D-2*b*b)/32+X**5/16])
branch={a:-2*x*x,b:x**5,c:x**4,X:x**3}
assert G.subs(branch)==s.zeros(3,1)
J=G.jacobian([a,b,c]).subs(branch)

def minor_gcds(mat):
    result=[]
    for k in (1,2,3):
        minors=[s.expand(mat.extract(I,K).det())
                for I in itertools.combinations(range(3),k)
                for K in itertools.combinations(range(3),k)]
        result.append(s.Poly(s.gcd_list(minors),x).monic().as_expr())
    return result

assert minor_gcds(J)==[x**5,x**12,x**25]
assert s.factor(J.det())==s.Rational(27,1024)*x**25
W=w*w-x*x
A=W**2+x**5*w
B=W**3+s.Rational(3,2)*x**5*w*W+s.Rational(3,8)*x**10
f,g=s.diff(A,w),s.diff(B,w)
M=s.zeros(3)
for j in range(3):
    rem=s.Poly(s.rem(g*w**j,f,w),w)
    for i in range(3): M[i,j]=rem.nth(i)
assert minor_gcds(M)==[x**5,x**12,x**25]
annihilator=s.simplify(x**13*M.inv())
assert M*annihilator==x**13*s.eye(3)
assert all(s.denom(v)==1 or not s.denom(v).has(x) for v in annihilator)
assert s.simplify(x**12*M.inv())[2,0]==-s.Rational(16,3)/x
assert f.subs(x,0)==4*w**3 and g.subs(x,0)==6*w**5
print(json.dumps(dict(matrix=str(J),minor_gcds=[str(v) for v in minor_gcds(J)],
                     smith_exponents=[5,7,13],total_length=25,
                     annihilator_exponent=13,log_jacobian_bound=15,
                     derivative_matrix=str(M),annihilator_certificate=str(annihilator)),indent=2))
