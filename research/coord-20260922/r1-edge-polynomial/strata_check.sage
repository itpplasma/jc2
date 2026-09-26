# second representative of each positive-dimensional pi_1 = Z stratum (stratum-constancy cross-check)
import sys
R.<x,y,t> = QQ[]
cases = {'C3b':(t^3, t^4+t^2), 'L1b':(t^3, t^5+t^4-t^2+t*0-2*t), 'L2b':(t^3-3*t, None), 'L3b':(t^3-3*t,None), 'L6b':(t^3, None)}
def from_roots(r):
    P.<s> = QQ[]; q = prod(s-QQ(v) for v in r); co = q.list(); assert co[2] == -3
    a = co[3]; b = -co[1]-6*a; c = -co[0]-9
    return (t^3-3*t, t^5+a*t^4+b*t^2+c*t)
name = sys.argv[1]
if name == 'L2b': X0,Y0 = from_roots([2,-2,5,1/5])
elif name == 'L3b': X0,Y0 = from_roots([2,2,1,-11/5])
elif name == 'L6b': X0,Y0 = (t^3, t^5 + 3*t^4 + 0*t^2)   # placeholder, replaced below
else: X0,Y0 = cases[name]
if name == 'L6b':
    # x=t^3: -Q = s^4 + a s^3 - b s - c, roots {0,r,r,-r/2}: e2=0; r=2 -> roots 0,2,2,-1
    P.<s> = QQ[]; q = s*(s-2)^2*(s+1); co = q.list(); assert co[2]==0
    a = co[3]; b = -co[1]; c = -co[0]; X0,Y0 = (t^3, t^5+a*t^4+b*t^2+c*t)
if name == 'L1b':
    P.<s> = QQ[]; q = s*(s-1)*(s-2)*(s+QQ(2)/3); co = q.list(); assert co[2]==0, co
    a = co[3]; b = -co[1]; c = -co[0]; X0,Y0 = (t^3, t^5+a*t^4+b*t^2+c*t)
f = R.ideal([x-X0, y-Y0]).elimination_ideal([t]).gens()[0]
S.<X,Y> = QQ[]; g = S(f.subs(x=X,y=Y))
J = S.ideal([g, g.derivative(X), g.derivative(Y)])
print(name, X0, ",", Y0, "| #sing pts", len(J.variety(QQbar)), "tau total", J.vector_space_dimension(), "| pi1", Curve(g).fundamental_group())
