# Genericity check for the u-line of a maximal-cusp member (note 26, Lemma L): the u-line through p_0 must meet
# Bif = Delta_r cup Max_b in the generic number (r-1) + (r-1)(r+d-3)/2 of distinct finite points.
# Delta_r cap line = critical values of p_0; Max_b cap line = u-coordinates of the double points of the curve.
import sys
S.<xi> = QQ[]; R.<u,v> = QQ[]; T.<uu,vv,x> = QQ[]
name, p, q = sys.argv[1], S(sys.argv[2]), S(sys.argv[3]); r, s = p.degree(), q.degree(); d = s - r
F = R((uu - p(x)).resultant(vv - q(x), x)(u, v, 0))
crit = [c for c, m in (p.derivative()).roots(QQbar)]; cv = set(p(c) for c in crit)
J = R.ideal([F, F.derivative(u), F.derivative(v)]); comps = J.primary_decomposition()
nodes_u = []
for Q in comps:
    if Q.vector_space_dimension() == len(Q.variety(QQbar)):  # reduced points: nodes (length 1 each)
        nodes_u += [pt[u] for pt in Q.variety(QQbar)]
generic = (r - 1) + (r - 1) * (r + d - 3) // 2
pts = cv | set(nodes_u)
print(f"{name}: (r,s)=({r},{s}); critical values {len(cv)} distinct of {r-1}; node u-values {len(set(nodes_u))} distinct of {(r-1)*(r+d-3)//2}; total distinct {len(pts)} vs generic {generic}; outside Sigma: {len(pts) == generic and len(nodes_u) == (r-1)*(r+d-3)//2}")
