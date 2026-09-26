"""Exact lift/support calibrations; the split example is support-only."""
import json
import sympy as s
x,y,t,w=s.symbols('x y t w')
def val_t(expr):
    num,den=s.fraction(s.cancel(expr))
    if num==0: return 'infinity'
    def order(q): return min(k[0] for k,_ in s.Poly(q,t).terms())
    return order(num)-order(den)
lifts=[]
for N in (1,2):
    L=3*N+2
    for i in (0,1):
        B=1+t*(i+t*w)
        eps=t**L/B**(N+1)
        tp=t*(1+eps); Bp=B*(1+eps)**3
        sp=(Bp-1)/tp; wp=(sp-i)/tp
        order=val_t(wp-w)
        assert order==3*N
        lifts.append({'N':N,'prime':i,'order_w_difference':order})
def support(T):
    poly=s.Poly(s.expand(T),x,y)
    exps=[i-j for (i,j),c in poly.terms()]+[0]
    def deg(expr,var): return 0 if not expr.has(var) else int(s.degree(expr,var))
    return {'plus':max(exps),'minus':min(exps),'W':max(exps)-min(exps),'axis_x':deg(poly.as_expr().subs(y,0),x),'axis_y':deg(poly.as_expr().subs(x,0),y)}
B=x**3*y**2
S=x*(1-B)+(x*x*y)**3*(B-1)**2
P=S*S-y; Q=S**3+S-s.Rational(3,2)*x*y
checks=[]
for name,T,N in [('split_support_P',P,15),('split_support_Q',Q,22)]:
    old=support(T)
    poly=s.Poly(s.expand(T),x)
    m=poly.degree(); dm=int(s.degree(poly.LC(),y))
    new=support(T.subs(x,x+y**N))
    assert N>s.degree(T,y)
    assert new['plus']==old['plus']
    assert new['minus']==-N*m-dm
    assert new['axis_x']==old['axis_x'] and new['axis_y']==N*m+dm
    capacity=new['W']-new['axis_x']-new['axis_y']
    assert capacity==old['plus']-old['axis_x']
    checks.append({'name':name,'N':N,'m':m,'d_m':dm,'old':old,'new':new,'new_capacity':capacity})
# A genuine complete polynomial mate calibrates J preservation independently
# of the split support examples. No split data are claimed for this pair.
A=x+y**2; C=y
Anew=A.subs(x,x+y**7); Cnew=C.subs(x,x+y**7)
assert s.det(s.Matrix([[s.diff(Anew,x),s.diff(Anew,y)],[s.diff(Cnew,x),s.diff(Cnew,y)]]))==1
assert s.expand(Anew.subs(x,x-y**7)-A)==0
print(json.dumps({'first_exceptional_lifts':lifts,'support_checks':checks,'completed_polynomial_mate_J':1},indent=2))
