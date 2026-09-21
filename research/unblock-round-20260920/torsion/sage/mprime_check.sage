# m' > 1 example: p = xi^4 - xi, q = xi^6 + xi^5 (type (4,6), generic infinity since q has a xi^5 term and p no xi^3 term).
# Reports affine singularities (Tjurina), delta_aff + delta_inf = 10, and the u-line data for Lemma L: critical values, node u-values.
S.<xi> = QQ[]; R.<u,v> = QQ[]; T.<uu,vv,x> = QQ[]; K = QQbar
p = xi^4 - xi; q = xi^6 + xi^5
F = R((uu - p(x)).resultant(vv - q(x), x)(u, v, 0)); print("deg F", F.degree(), "squarefree", F.is_squarefree())
J = R.ideal([F, F.derivative(u), F.derivative(v)]); comps = J.primary_decomposition()
print("affine Tjurina length", J.vector_space_dimension(), "local lengths", sorted([Q.vector_space_dimension() for Q in comps]))
cv = set(p(c) for c, _ in p.derivative().roots(K)); nodes_u = [pt[u] for Q in comps if Q.vector_space_dimension() == len(Q.variety(K)) for pt in Q.variety(K)]
print("critical values", len(cv), "distinct; node u-values", len(set(nodes_u)), "of", len(nodes_u), "; all distinct:", len(cv | set(nodes_u)) == len(cv) + len(nodes_u))
# non-birational locus dimension in E(4,6): (g,P,Q) -> (P(g),Q(g)), g monic quadratic with g(0)=0: 1 + 2 + 3 = 6 vs 10
print("codim of NB_2 in E(4,6):", 10 - (1 + 2 + 3))
