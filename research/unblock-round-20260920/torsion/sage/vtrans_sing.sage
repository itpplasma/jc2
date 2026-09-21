R.<u,v> = QQ[]; S.<xi> = QQ[]; T.<uu,vv,x> = QQ[]
def impl(p, q): return R((uu - p(x)).resultant(vv - q(x), x)(u, v, 0))
p34 = xi^3 - 3*xi; q34 = xi^4 + 4*xi^3 - 2*xi^2 - 12*xi; D34 = impl(p34, q34)
for c in [3, 5, 1, 7]:
    F = D34 * impl(p34, q34 + c); J = R.ideal([F, F.derivative(u), F.derivative(v)])
    comps = J.primary_decomposition()
    mults = sorted([Q.vector_space_dimension() for Q in comps], reverse=True)
    mutual = D34.resultant(impl(p34, q34 + c), v)   # projection of the mutual intersection to u
    print(f"c={c}: total length {J.vector_space_dimension()}, local lengths {mults}; #points {len(comps)}; mutual intersection u-resultant squarefree: {mutual.is_squarefree()}, degree {mutual.degree()}")
