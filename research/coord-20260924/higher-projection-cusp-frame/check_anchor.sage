"""Exact anchor and endpoint-pair checks for the higher-projection frame.

The symbolic part is an AA Hermite solve for r=5, a_i=1, s=19.
The endpoint check uses the exact cosine formula for T_r^{-1}(x), with
high-precision ordering only for the finite list of real roots.
"""

K = AA
R.<t> = PolynomialRing(K)
r = 5
s = 19
p = R(chebyshev_T(r, t))
cs = [K(cos(pi*i/r)) for i in [1..r-1]]

# A2 Hermite jets q(c)=beta, q'(c)=q''(c)=0, q'''(c)=6.
# These are the t-jets of beta + z^3 modulo (t-c)^4, since z=t-c+O((t-c)^2).
beta = [K(0), K(1), K(2), K(3)]
M = matrix(K, 4*(r-1), 4*(r-1), 0)
y = vector(K, [K(0)] * (4*(r-1)))
row = 0
for c,b in zip(cs, beta):
    for k,target in [(0,b), (1,K(0)), (2,K(0)), (3,K(6))]:
        for j in range(4*(r-1)):
            M[row,j] = K(0) if j < k else factorial(j)/factorial(j-k)*c**(j-k)
        y[row] = target
        row += 1
coeff = M.solve_right(y)
q0 = R(sum(coeff[j]*t**j for j in range(4*(r-1))))
Rjet = R(prod((t-c)**4 for c in cs))
q = q0 + Rjet*t^3

assert q.degree() == s
assert q.derivative().quo_rem(p.derivative())[1] == 0
assert all(q(c) == b for c,b in zip(cs,beta))
assert all(q.derivative()(c) == 0 for c in cs)
assert all(q.derivative(2)(c) == 0 for c in cs)
assert all(q.derivative(3)(c) == 6 for c in cs)
for i in range(r-1):
    for j in range(i+1,r-1):
        if (-1)**(i+1) == (-1)**(j+1):
            assert q(cs[i]) != q(cs[j])

print("anchor: r=5, s=19, A2^4, exact-AA Hermite solve: PASS")
print("anchor: q degree / p' divides q' / repeated-critical y separation: PASS")
print("critical x values:", [(-1)**(i+1) for i in range(r-1)])
print("critical y values:", [str(q(c)) for c in cs])

# At x=+/-1, the roots are given by cos((theta+2*pi*k)/r), k=0,...,r-1,
# where theta=acos(x). Pair each critical c_i with its two roots nearest to
# it. The resulting 1-based edges must be exactly the path edges 1--2--...--r.
F = RealField(100)
def roots_at(rr, x):
    theta = F(arccos(x))
    vals = [F((theta + 2*pi*k)/rr).cos() for k in range(rr)]
    return sorted(vals)

for rr in range(5, 11):
    roots_plus = roots_at(rr, F(1)-F(10)**(-30))
    roots_minus = roots_at(rr, -F(1)+F(10)**(-30))
    edges = []
    for i in range(1,rr):
        c = F((pi*i/rr).cos())
        xroots = roots_plus if ((-1)**i == 1) else roots_minus
        order = sorted(range(rr), key=lambda j: abs(xroots[j]-c))[:2]
        order.sort()
        assert order[1] == order[0]+1
        edges.append((order[0]+1, order[1]+1, i, (-1)**i))
    edge_set = {(a,b) for a,b,_,_ in edges}
    assert edge_set == {(j,j+1) for j in range(1,rr)}
    print("endpoint edges r=%d:" % rr, edges)
print("endpoint repeated-critical-value path test: PASS for r=5,...,10")
