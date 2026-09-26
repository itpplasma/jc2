# Reviewer: E from f10 via Sylvester matrices over QQ[a] (own conversion), compare to ../bad.sobj.
R.<a,x> = QQ[]
f10 = load("f10.sobj")
A.<s> = QQ[]
co = [A(f10.coefficient({x:k}).subs(x=0).polynomial(a)) if f10.coefficient({x:k})!=0 else A(0) for k in range(11)]
lc = co[10]
def sylv_res(f, g):   # f,g lists of coefficients low->high over A
    m_, n_ = len(f)-1, len(g)-1
    N = m_+n_; M = matrix(A, N, N)
    for i in range(n_):
        for j,c in enumerate(reversed(f)): M[i, i+j] = c
    for i in range(m_):
        for j,c in enumerate(reversed(g)): M[n_+i, i+j] = c
    return M.det()
der = [k*co[k] for k in range(1,11)]
dsc = sylv_res(co, der)          # = +- lc * disc
r1 = sylv_res(co, [A(3),A(1)]); r2 = sylv_res(co, [A(9),A(-3),A(1)])
E = lc*dsc*r1*r2
rad = prod(f for f,e in E.factor())
print("deg rad E:", rad.degree(), " factor degs:", sorted(f.degree() for f,e in E.factor()))
print("lc factor:", lc.factor())
print("rational roots:", [r for r,_ in rad.roots(QQ)])
B = load("../bad.sobj"); Ea = B['F10'].leading_coefficient()*B['dsc']*B['r1']*B['r2']
rada = prod(f for f,e in Ea.factor()); rada = A(rada.list())
print("same radical as author (monic):", rad.monic()==rada.monic())
print("E(1),E(2),E(-3) nonzero:", [rad(v)!=0 for v in [1,2,-3]], "  E(120/23), E(28/3), E(0):", [rad(v) for v in [120/23, 28/3, 0]])
print("count irrational roots:", rad.degree()-len(rad.roots(QQ)))
