# Engine 1 (sympy). Verify weighted-homogeneity of p,q (bb6 s.1) under
# (s,m,k) -> (l*s, l^2*m, l^3*k), t -> l*t, and derive phi_l on (x,y).
import sympy as sp

t, s, m, k, l = sp.symbols('t s m k l')

p = t**4 + (2*m - 2*s**2)*t**2 + 4*s*m*t
q = t**6 + (4*s*m - 2*s**3 + k/3)*t**3 + (3*s**2*m - 3*m**2 - s*k/2)*t**2 + m*k*t

# sanity: derivatives match bb6 s.1
pp = sp.diff(p, t); qp = sp.diff(q, t)
pp_target = 4*(t**2 - s*t + m)*(t + s)
qp_target = (t**2 - s*t + m)*(6*t**3 + 6*s*t**2 + (6*s**2 - 6*m)*t + k)
assert sp.expand(pp - pp_target) == 0, "p' mismatch"
assert sp.expand(qp - qp_target) == 0, "q' mismatch"
print("p', q' reproduce bb6 s.1 exactly: OK")

# P_l(t) := p(t; l*s, l^2*m); claim P_l(l*t) = l^4 * p(t; s, m)
P_l = p.subs({s: l*s, m: l**2*m})
lhs1 = sp.expand(P_l.subs(t, l*t))
rhs1 = sp.expand(l**4 * p)
assert sp.expand(lhs1 - rhs1) == 0, "p weighted-homogeneity FAILED"
print("p(l*t; l*s, l^2*m) == l^4 * p(t; s, m):  VERIFIED")

Q_l = q.subs({s: l*s, m: l**2*m, k: l**3*k})
lhs2 = sp.expand(Q_l.subs(t, l*t))
rhs2 = sp.expand(l**6 * q)
assert sp.expand(lhs2 - rhs2) == 0, "q weighted-homogeneity FAILED"
print("q(l*t; l*s, l^2*m, l^3*k) == l^6 * q(t; s, m, k):  VERIFIED")

print()
print("Conclusion: with u = t/l, (P_l(u), Q_l(u)) = (l^4 p(u;s,m), l^6 q(u;s,m)).")
print("So as a SET in the (x,y)-plane, C_(l s, l^2 m, l^3 k) = phi_l( C_(s,m,k) ),")
print("phi_l(x,y) = (l^4 x, l^6 y), an invertible diagonal linear map of A^2 for l != 0.")
