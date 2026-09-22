# (3,5) polynomial curves x=t^3-3t, y=t^5+a t^4+b t^2+c t built from the sigma-quartic roots
# -Q(s) = s^4 + a s^3 - 3 s^2 - (6a+b) s - (9+c) = prod (s - r_i)   (requires e2(r) = -3)
import sys
R.<x,y,t> = QQ[]
cases = {'L1':[2,0,3,-9/5],'L2':[2,-2,3,1/3],'L3':[2,2,0,-7/4],'L4':[2,2,2,-5/2],
 'L5':[2,2,-2,1/2],'L6':[2,0,0,-3/2],'L7':[2,2,-7,-7],'L8':[2,-1,-1,-2]}
name = sys.argv[1]
if name == 'L9':
    X0, Y0 = t^3, t^5+t^4
else:
    r = [QQ(v) for v in cases[name]]
    P.<s> = QQ[]; q = prod(s-v for v in r); co = q.list()   # co[k] = coeff of s^k
    assert co[2] == -3, ("e2 != -3", co)
    a = co[3]; b = -co[1]-6*a; c = -co[0]-9
    X0, Y0 = t^3-3*t, t^5+a*t^4+b*t^2+c*t
print(name, "param:", X0, ",", Y0)
f = R.ideal([x-X0, y-Y0]).elimination_ideal([t]).gens()[0]
S.<X,Y> = QQ[]; g = S(f.subs(x=X,y=Y))
J = S.ideal([g, g.derivative(X), g.derivative(Y)])
pts = J.variety(QQbar)
T.<u> = QQ[]
for p in pts:
    # branches: parameter values over the point
    ts = (T(X0.subs(t=u).change_ring(QQ)) - 0)
    print("  pt", (p[X], p[Y]))
# Milnor numbers via local algebra dimension (tjurina-free check): total mu = dim S/J (all points)
print("  total Milnor number sum (should be 2*delta - (b-1) summed):", J.vector_space_dimension())
G = Curve(g).fundamental_group()
print("  pi1:", G)
print("  abelian invariants:", G.abelian_invariants(), " ngens:", G.ngens())
