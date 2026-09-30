"""Exact independently differentiated source and branch checks."""
import json
import sympy as S
u,c,x,y,z,U,V=S.symbols('u c x y z U V')
P=u+c**2;Q=u*c+S.Rational(2,3)*c**3
def jac(f,g,a,b):return S.cancel(S.diff(f,a)*S.diff(g,b)-S.diff(f,b)*S.diff(g,a))
def eq(a,b):return S.cancel(a-b)==0
checks=[]
def check(n,b):
    assert b,n
    checks.append(n)
X=u**-2+u*c;Y=u
PX=P.subs({u:y,c:(x-y**-2)/y},simultaneous=True)
QX=Q.subs({u:y,c:(x-y**-2)/y},simultaneous=True)
check('finite cubic relation',eq(c**3-3*P*c+3*Q,0))
check('normalizer determinant',eq(jac(P,Q,u,c),u))
check('source coordinate determinant',eq(jac(X,Y,u,c),-u))
check('full original Laurent determinant',eq(jac(PX,QX,x,y),-1))
check('source inverse x',eq(X.subs({u:y,c:(x-y**-2)/y},simultaneous=True),x))
check('source inverse c',eq(((x-y**-2)/y).subs({x:X,y:Y},simultaneous=True),c))
check('complete branch pullback',eq(9*Q**2-4*P**3,-u**2*(4*u+3*c**2)))
check('missing cusp parametrization',eq(P.subs(u,0),c**2) and eq(Q.subs(u,0),S.Rational(2,3)*c**3))
check('retained factor crossed',S.rem(S.diff(4*u+3*c**2,c),4*u+3*c**2,u)!=0)
check('source shear equals lifted translation',eq(y*S.diff(PX,x),S.diff(P,c).subs({u:y,c:(x-y**-2)/y},simultaneous=True)))
check('flow x coordinate',eq(X.subs(c,c+z),X+z*Y))
check('flow y coordinate',eq(Y.subs(c,c+z),Y))
check('volume preserved by flow',eq(jac(x+z*y,y,x,y),1))
G=-1/u+(2*c*u**2+3*P*Q)/5
check('exact primitive u coefficient',eq(S.diff(G,u),X+P*S.diff(Q,u)))
check('exact primitive c coefficient',eq(S.diff(G,c),P*S.diff(Q,c)))
check('P retained line pole',eq(S.limit(PX*y**6,y,0),1))
check('Q retained line pole',eq(S.limit(QX*y**9,y,0),-S.Rational(2,3)))
check('wrong full determinant rejected',not eq(jac(PX,QX,x,y),1))
print(json.dumps({'scope':'exact Laurent-source countercontrol, not a polynomial plane source','passed':len(checks),'checks':checks},indent=2))
