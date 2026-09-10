import json
import sympy as s
x,y,X,Y=s.symbols('x y X Y')
W=(y*y-1)/x
P=W*W+y
Q=W**3+s.Rational(3,2)*y*W+s.Rational(3,8)*x
assert s.cancel(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))==-s.Rational(3,8)
results=[]
for r,ss in ((1,1),(1,2),(2,1),(2,2),(2,3),(2,4),(3,4)):
    for eps in (-1,1):
        p=s.expand(P.subs({x:X**r,y:eps+X**ss*Y}))
        q=s.expand(Q.subs({x:X**r,y:eps+X**ss*Y}))
        J=s.expand(s.diff(p,X)*s.diff(q,Y)-s.diff(p,Y)*s.diff(q,X))
        assert J==-s.Rational(3*r,8)*X**(r+ss-1)
        pterms=s.Add.make_args(p)
        min_order=min(term.as_powers_dict().get(X,0) for term in pterms)
        assert (min_order>=0)==(ss>=r)
        if ss<r:
            assert s.expand(p*X**(2*(r-ss))).subs(X,0)==4*Y**2
        elif ss==r:
            assert p.subs(X,0)==4*Y**2+eps
            assert q.subs(X,0)==8*eps*Y**3+3*Y
        else:
            assert p.subs(X,0)==eps and q.subs(X,0)==0
        results.append(dict(r=r,s=ss,epsilon=eps,polynomial=ss>=r,jacobian=str(J)))
print(json.dumps(results,indent=2))
