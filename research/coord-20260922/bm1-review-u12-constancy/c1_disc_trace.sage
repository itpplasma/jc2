# Fresh reviewer check (bm1): id-12 discriminant by a resultant-free route.
# F = charpoly of multiplication by q in Q[s,m,x][t]/(p(t)-x); D = disc_y F via the
# Hankel matrix of power sums Tr(M_q^j) (no Res, no Sylvester, no disc() builtin).
R.<s,m,x> = PolynomialRing(QQ)
T.<t> = PolynomialRing(R)
k = 6*s*(s^2+m)                      # id-12
p = t^4 + (2*m-2*s^2)*t^2 + 4*s*m*t
q = t^6 + (4*s*m-2*s^3+k/3)*t^3 + (3*s^2*m-3*m^2-s*k/2)*t^2 + m*k*t
# check the stated derivative factorisations (bb6 s.1)
assert p.derivative() == 4*(t^2-s*t+m)*(t+s)
assert q.derivative() == (t^2-s*t+m)*(6*t^3+6*s*t^2+(6*s^2-6*m)*t+k)
# parity at m=0 and at s=0 (non-birational test)
for sub in [{m:0},{s:0}]:
    ps = T([c.subs(sub) for c in p.list()]); qs = T([c.subs(sub) for c in q.list()])
    odd = [i for i in range(7) if i % 2 == 1 and (i < len(ps.list()) and ps.list()[i] != 0 or i < len(qs.list()) and qs.list()[i] != 0)]
    print("sub", sub, "p =", ps, "| q =", qs, "| odd monomials present:", odd)
# multiplication matrix of q modulo P(t) = p(t) - x (monic in t, degree 4)
P = p - x
def mulmat(g):
    cols = []
    for j in range(4):
        r = (g * t^j) % P
        cols.append([r[i] for i in range(4)])
    return matrix(R, 4, 4, lambda i, j: cols[j][i])
M = mulmat(q)
Y = PolynomialRing(R, 'y').gen()
F = (M.change_ring(Y.parent())).charpoly() if False else None
# power sums of the y-roots = traces of M^j
pw = [R(4)]
Mj = identity_matrix(R, 4)
for j in range(1, 7):
    Mj = Mj * M
    pw.append(Mj.trace())
H = matrix(R, 4, 4, lambda i, j: pw[i+j])
D = H.det()
print("deg_x D =", D.degree(x))
fac = D.factor()
for f, e in fac:
    print("  factor exp", e, "deg_x", f.degree(x), "lc_x", f.polynomial(x).leading_coefficient().factor() if f.degree(x) > 0 else f)
print("unit", fac.unit())
save(D, 'D_trace.sobj')
