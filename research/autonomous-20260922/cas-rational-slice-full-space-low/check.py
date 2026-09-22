import json
import sympy as s
x,y=s.symbols('x y')
rows=[]
for j in (3,5,7):
    g=(j-1)//2
    z=x**(g+1)*y-1
    u=x*z*z+x**j
    q=-z/(j*u*x**g)
    jac=lambda a,b:s.factor(s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x))
    assert jac(u,q)==-1
    assert jac(u,-q)==1
    # Deliberately changed primitive fails the same bracket certificate.
    mutated=s.factor(jac(u,x*q))
    assert mutated!=-1
    # Direct ambient derivatives, independent of the generic-curve chain rule.
    assert s.factor(s.diff(u,y)-2*x**(g+2)*z)==0
    assert s.diff(u,x).subs(x,0)==1
    assert s.factor(s.diff(u,x).subs(y,x**(-g-1))-j*x**(j-1))==0
    rows.append({'j':j,'jacobian':-1,'positive_control':1,'mutated_bracket':str(mutated)})
print(json.dumps(rows,indent=2))
